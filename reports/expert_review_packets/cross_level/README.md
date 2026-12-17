# 跨层级「法律 ↔ 行政法规 ↔ 司法解释」分部门法学专家评审包（阶段四）

> **基准日**：`2026-12-12` · **总计**：**783 项**跨层级联动记录（`proved` 183 · `mechanical` 598 · `official_erratum` 2）。
> 本目录完全屏蔽 Lean 代码，严格按「已证成事实 vs 机械候选 vs 基线勘误」分层列出法条原文出处与复核勾选栏，供法学教授与实务专家直接批注；不改动上级目录既有的全国 310 部法律一期评审包。
> 本目录全部文件由 `scripts/cross_level_cascade_audit.py` 自动生成，严禁手改。

## 复核定性标准（对齐 `AGENTS.md` 第一条第 2 款）

- `legislativeDefect`：立法技术瑕疵、上位法废止/修订后未同步清理造成的实质断链或期限下限倒挂；
- `interpretiveGap`：有待司法解释、行政解释或实施细则进一步明确口径的规范衔接空白；
- `constructiveLeave`：立法有意留白、按机构改革方案自动承继或遵循法律术语相对性的合理作用域差异；
- `falsePositive`：经核查官方最新文本、过渡条款或配套解释后确认不存在问题的初筛误报。

## 部门分册导航

| 部门分册 | 废止滞后 | 条号断链 | 期限下限冲突 | 机构旧称残留 | 定义差异候选 | 基线废止残留 | 合计 | 文件 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| 宪法 | 0 | 0 | 0 | 0 | 0 | 0 | **0** | [01_constitution.md](01_constitution.md) |
| 宪法相关法 | 5 | 0 | 0 | 0 | 0 | 0 | **5** | [02_constitutional_related.md](02_constitutional_related.md) |
| 民法商法 | 17 | 10 | 0 | 61 | 16 | 0 | **104** | [03_civil_commercial.md](03_civil_commercial.md) |
| 行政法 | 9 | 1 | 21 | 20 | 9 | 0 | **60** | [04_administrative.md](04_administrative.md) |
| 经济法 | 9 | 13 | 0 | 59 | 16 | 0 | **97** | [05_economic.md](05_economic.md) |
| 社会法 | 2 | 0 | 0 | 21 | 2 | 0 | **25** | [06_social.md](06_social.md) |
| 生态环境法 | 55 | 0 | 0 | 14 | 11 | 0 | **80** | [07_ecological_environment.md](07_ecological_environment.md) |
| 刑法 | 0 | 1 | 0 | 0 | 0 | 2 | **3** | [08_criminal.md](08_criminal.md) |
| 诉讼与非诉讼程序法 | 0 | 26 | 14 | 2 | 0 | 0 | **42** | [09_procedural.md](09_procedural.md) |
| 跨部门或未标唯一上位法 | 0 | 0 | 0 | 367 | 0 | 0 | **367** | [10_cross_department_unassigned.md](10_cross_department_unassigned.md) |
