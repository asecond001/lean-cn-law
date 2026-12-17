#!/usr/bin/env python3
"""Unit and tamper-resistance regression tests for scripts/cross_level_cascade_audit.py."""

from __future__ import annotations

import json
from pathlib import Path
import re
import shutil
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT / "scripts") not in sys.path:
    sys.path.insert(0, str(ROOT / "scripts"))

import cross_level_cascade_audit as clca  # noqa: E402


def _make_isolated_workspace(tmp_dir: Path) -> Path:
    """Create a lightweight temp repo with pinned upstream inputs + committed Phase 4 outputs."""
    for rel in clca.UPSTREAM_INPUT_PATHS.values():
        src = ROOT / rel
        dst = tmp_dir / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(src, dst)

    payload = clca.build_exports_payload(ROOT)
    for rel in payload:
        src = ROOT / rel
        dst = tmp_dir / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(src, dst)
    return tmp_dir


class CrossLevelCascadeAuditTests(unittest.TestCase):
    def test_committed_artifacts_offline_check_passes(self) -> None:
        clca.verify_committed_artifacts(ROOT)

    def test_deterministic_regeneration_byte_identical_and_clean_encoding(self) -> None:
        first = clca.build_exports_payload(ROOT)
        second = clca.build_exports_payload(ROOT)
        self.assertEqual(first, second)
        self.assertEqual(len(first), 16)
        for rel, exp_bytes in first.items():
            actual = (ROOT / rel).read_bytes()
            self.assertFalse(actual.startswith(b"\xef\xbb\xbf"), f"BOM found in {rel}")
            self.assertNotIn(b"\r\n", actual, f"CRLF found in {rel}")
            self.assertEqual(actual, exp_bytes, f"Mismatch in {rel}")

    def test_exact_enacting_basis_no_double_counting(self) -> None:
        items, timeline, summary = clca.synthesize_cross_level_cascade(ROOT)
        repeal_items = [it for it in items if it["category"] == "repeal_cascade_lag"]
        self.assertEqual(len(repeal_items), 97)
        adm_enacting = [
            it for it in repeal_items if it["tier"] == "admin_regulation" and it["enacting_basis_repealed"]
        ]
        ji_enacting = [
            it for it in repeal_items if it["tier"] == "judicial_interpretation" and it["enacting_basis_repealed"]
        ]
        self.assertEqual(len(adm_enacting), 12)
        self.assertEqual(len(ji_enacting), 5)
        self.assertEqual(summary["enacting_basis_repealed_totals"]["total"], 17)
        # Ensure anchor totals sum strictly to 97
        self.assertEqual(sum(summary["repeal_anchor_totals"].values()), 97)
        self.assertEqual(sum(e["total_hits"] for e in timeline["repeal_anchors"]), 97)

    def test_judicial_links_97_retired_reconciliation(self) -> None:
        _, timeline, _ = clca.synthesize_cross_level_cascade(ROOT)
        jl_sum = json.loads((ROOT / "results/judicial_links/summary.json").read_text(encoding="utf-8"))
        rec = timeline["reconciliations"]["judicial_links_retired_title_vs_ji_static_ref_to_inactive"]
        self.assertEqual(rec["judicial_links_mirror_active_retired_title_total"], jl_sum["retired_title_in_active"])
        self.assertEqual(rec["judicial_links_mirror_active_retired_title_total"], 97)
        self.assertEqual(rec["in_1769_override_repealed_or_superseded"], 58)
        self.assertEqual(rec["in_frozen_576_live_active"], 39)
        self.assertEqual(
            rec["in_1769_override_repealed_or_superseded"] + rec["in_frozen_576_live_active"],
            rec["judicial_links_mirror_active_retired_title_total"],
        )
        self.assertEqual(rec["ji_static_proved_ref_to_inactive_total"], 17)

    def test_frozen_baseline_known_repealed_jis_isolated_and_disclosed(self) -> None:
        items, _, summary = clca.synthesize_cross_level_cascade(ROOT)
        frozen = [it for it in items if it["category"] == "frozen_baseline_status_lag"]
        self.assertEqual({it["source_id"] for it in frozen}, {"eda1324300e6", "a1f065e3ab64"})
        self.assertEqual(summary["counts_by_category"]["frozen_baseline_status_lag"], 2)
        eda = next(it for it in frozen if it["source_id"] == "eda1324300e6")
        self.assertEqual(eda["sibling_repealed_record_id"], "6f102c6897de")
        report_text = (ROOT / "reports/cross_level_cascade_audit.md").read_text(encoding="utf-8")
        self.assertIn("非官本全量现行有效证明", report_text)
        self.assertIn("eda1324300e6", report_text)
        self.assertIn("a1f065e3ab64", report_text)
        self.assertIn("法释〔2025〕5号", report_text)

    def test_department_routing_has_zero_guesswork(self) -> None:
        items, _, summary = clca.synthesize_cross_level_cascade(ROOT)
        self.assertEqual(sum(summary["counts_by_department"].values()), summary["total_cascade_items"])
        for it in items:
            if it["department"] == clca.UNASSIGNED_DEPT:
                self.assertEqual(it["category"], "stale_institution_residual")
                self.assertIn(
                    it["department_routing_basis"],
                    {"unassigned_no_national_parent_law", "unassigned_multi_dept_parent_laws"},
                )
            else:
                self.assertNotEqual(it["category"], "unknown")

    def test_expert_packets_zero_lean_code_and_valid_relative_links(self) -> None:
        md_paths = [ROOT / "reports/cross_level_cascade_audit.md"] + sorted(
            (ROOT / "reports/expert_review_packets/cross_level").glob("*.md")
        )
        link_re = re.compile(r"\[[^\]]+\]\(([^)#]+)\)")
        for md_path in md_paths:
            text = md_path.read_text(encoding="utf-8")
            if md_path.parent.name == "cross_level":
                self.assertNotIn("import CnLaw", text, f"Lean import leaked into {md_path}")
                self.assertNotIn("theorem ", text, f"Lean theorem leaked into {md_path}")
            for match in link_re.finditer(text):
                target = match.group(1)
                if target.startswith(("http://", "https://", "mailto:")):
                    continue
                resolved = (md_path.parent / target).resolve()
                self.assertTrue(
                    resolved.exists(),
                    f"Broken relative link {target!r} in {md_path.relative_to(ROOT)}",
                )

    def test_tampered_upstream_sha256_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            ws = _make_isolated_workspace(Path(td))
            sum_path = ws / "results/cross_level_cascade/summary.json"
            data = json.loads(sum_path.read_text(encoding="utf-8"))
            data["upstream_input_sha256"]["results/national_310/summary.json"] = "0" * 64
            sum_path.write_bytes(clca._encode_json_bytes(data))
            with self.assertRaisesRegex(ValueError, "upstream SHA-256 mismatch"):
                clca.verify_committed_artifacts(ws)

    def test_missing_upstream_pin_key_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            ws = _make_isolated_workspace(Path(td))
            sum_path = ws / "results/cross_level_cascade/summary.json"
            data = json.loads(sum_path.read_text(encoding="utf-8"))
            del data["upstream_input_sha256"]["results/edition_links/alignments.jsonl"]
            sum_path.write_bytes(clca._encode_json_bytes(data))
            with self.assertRaisesRegex(ValueError, "upstream_input_sha256 key mismatch"):
                clca.verify_committed_artifacts(ws)

    def test_duplicate_json_key_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            ws = _make_isolated_workspace(Path(td))
            sum_path = ws / "results/cross_level_cascade/summary.json"
            raw = sum_path.read_text(encoding="utf-8")
            tampered = raw.replace(
                '"total_cascade_items": 783,',
                '"total_cascade_items": 1,\n  "total_cascade_items": 783,',
                1,
            )
            self.assertNotEqual(raw, tampered)
            sum_path.write_text(tampered, encoding="utf-8", newline="\n")
            with self.assertRaisesRegex(ValueError, "Duplicate JSON object key"):
                clca.verify_committed_artifacts(ws)

    def test_bool_for_int_type_confusion_rejected(self) -> None:
        items = clca._load_strict_jsonl(ROOT / "results/cross_level_cascade/cascade_items.jsonl")
        for it in items:
            if it["category"] == "amendment_dangling_ref":
                it["cited_paragraph"] = True  # bool is subclass of int in Python!
                break
        with self.assertRaisesRegex(ValueError, "expected exact type int, got bool"):
            clca.validate_item_schema_and_types(items)

    def test_non_canonical_json_formatting_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            ws = _make_isolated_workspace(Path(td))
            tl_path = ws / "results/cross_level_cascade/anchor_timeline.json"
            tl_path.write_bytes(tl_path.read_bytes() + b"\n")
            with self.assertRaisesRegex(ValueError, "out of sync"):
                clca.verify_committed_artifacts(ws)

    def test_tampered_cascade_item_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            ws = _make_isolated_workspace(Path(td))
            items_path = ws / "results/cross_level_cascade/cascade_items.jsonl"
            rows = clca._load_strict_jsonl(items_path)
            rows[0]["department"] = "刑法" if rows[0]["department"] != "刑法" else "宪法"
            items_path.write_bytes(clca._encode_jsonl_bytes(rows))
            with self.assertRaisesRegex(ValueError, "out of sync"):
                clca.verify_committed_artifacts(ws)

    def test_tampered_report_markdown_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            ws = _make_isolated_workspace(Path(td))
            rep_path = ws / "reports/cross_level_cascade_audit.md"
            rep_path.write_text(
                rep_path.read_text(encoding="utf-8").replace("**783**", "**784**", 1),
                encoding="utf-8",
                newline="\n",
            )
            with self.assertRaisesRegex(ValueError, "out of sync"):
                clca.verify_committed_artifacts(ws)

    def test_extra_stray_expert_packet_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            ws = _make_isolated_workspace(Path(td))
            stray = ws / "reports/expert_review_packets/cross_level/99_stray.md"
            stray.write_text("# stray\n", encoding="utf-8", newline="\n")
            with self.assertRaisesRegex(ValueError, "Unexpected file set"):
                clca.verify_committed_artifacts(ws)

    def test_extra_stray_result_file_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            ws = _make_isolated_workspace(Path(td))
            stray = ws / "results/cross_level_cascade/stray.json"
            stray.write_text("{}\n", encoding="utf-8", newline="\n")
            with self.assertRaisesRegex(ValueError, "Unexpected file set"):
                clca.verify_committed_artifacts(ws)

    def test_tampered_lean_certificate_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            ws = _make_isolated_workspace(Path(td))
            lean_path = ws / "CnLaw/Generated/CrossLevelCascadeAudit.lean"
            lean_text = lean_path.read_text(encoding="utf-8")
            tampered = lean_text.replace("theorem inactive_ji_never_binding", "theorem inactive_ji_renamed", 1)
            self.assertNotEqual(lean_text, tampered)
            lean_path.write_text(tampered, encoding="utf-8", newline="\n")
            with self.assertRaisesRegex(ValueError, "out of sync"):
                clca.verify_committed_artifacts(ws)

    def test_extract_lean_witness_ids_matches_counts(self) -> None:
        lean_text = (ROOT / "CnLaw/Generated/CrossLevelCascadeAudit.lean").read_text(encoding="utf-8")
        witnesses = clca.extract_lean_witness_ids(lean_text)
        self.assertEqual(len(witnesses["repealCascadeWitnesses"]), 97)
        self.assertEqual(len(witnesses["danglingRefWitnesses"]), 51)
        self.assertEqual(len(witnesses["limitationClashWitnesses"]), 35)


if __name__ == "__main__":
    unittest.main()
