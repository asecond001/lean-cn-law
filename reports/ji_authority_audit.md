# 两高司法解释形式授权三值核验与 `authority_evidence` 镜像衔接报告（阶段三）

> **基准日**：`2026-12-12` · **固定语料锚点**：`lexifina/china-law@8cfb75cfc5` · **方法论**：Python 确定性抽取/比对 + `CnLaw.InterpretiveAuthority` 逐件内核证成（严格区分抽取层与证明层边界）
> 本文件由 `scripts/ji_authority_audit.py` 自动生成，严禁手改。

## 一、全局对账、日期覆盖与形式要素总览

| 核验维度 | 实测数值 | 口径与分母说明 |
| --- | ---: | --- |
| 镜像 `司法解释/` 末端目录 | **727 件** | 最高法 **681** + 最高检 **46**（已复用 `#1729` 排除 **180** 个历史树） |
| 对账四态分类（对齐 `#1769`） | 现行 **576 件** | 已废止 137 件、修正替代 7 件、待核 7 件 |
| 现行有效正式体裁分布 | **512 / 576 件** | 解释 192、规定 182、规则 7、批复 128、决定 3；其余通知/意见/解答/函/其他共 64 件 |
| 镜像显式提取发文字号 | **77 / 576 件** | `法释` 6、`高检发释字` 33、`法发` 8、`法复` 10、历史/其他司法字号 20、跨部门联合 0（镜像缺字号 **499 件**） |
| 审委会/检委会通过条款与通过日 | **20 / 576 件** | 头注保留通过日 **20 件**（含 **4 件**两高联合制定均独立保留双机关通过日；其余 556 件上游未保留头注） |
| 镜像显式提取公布 / 发布日 | **68 / 576 件** | 来自头注日期行或公布/印发落款；缺失 **508 件**单独记入 `unverified` |
| 镜像显式提取施行日（含独立末条） | **208 / 576 件** | 末条附则 **187** + 公告句 **15** + 委员会括号 **2** + 全文末尾 **4**；缺失 **368 件**单独记入 `unverified` |
| Python 可比较样本量与异常检出 | **0 处** | 非联合字号机关可比 **72** 件；通过日↔施行日可比 **17** 件（含 **4** 件联合司法解释分机关逐一比对）；公布日↔施行日可比 **18** 件 |
| Lean 内核逐件三值授权证成 | **576 / 576 件** `.pendingVerification` | 全部现行记录映射为 `MirrorEvidenceInput` 并经 `authorize` 证成 `.pendingVerification` 与 `.none` 拘束力 |

## 二、`authority_evidence.py`（`#455`）36 件精选库与镜像全量衔接

- `#455` 精选入库司法解释总计 **36 件**，在固定镜像 727 个末端目录中实现 **`36 / 36`（100.0%）** 标题精确匹配。
- 其中有 **35 件** 在库内 `corpus/manifest.json` 已登记官方发文字号（如《企业破产法解释（二）》《民法典合同编通则解释》等），但上游 `lexifina/china-law` 镜像文本缺失该字号，直接证明必须保持精选官本核验与镜像待核隔离。

### 现行 576 件制定依据语境抽取 ↔ `#1729` 独立正文全国法引用分布（排除制定依据所在文件/行自我匹配）

| 关系类别 | 数量 |
| --- | ---: |
| `explicit_parent_and_body_cited`（制定依据外，正文条款仍独立引用同部上位法） | **209** |
| `explicit_parent_other_body_cited`（显式列出制定依据，正文仅独立引用其他全国法） | **10** |
| `explicit_parent_enacting_only`（全国法仅在制定依据行提及，正文未再独立引用，如《人民法院在线诉讼规则》） | **68** |
| `body_cited_no_explicit_parent`（未抽出首段/第一条制定依据，正文存在普通全国法引用） | **196** |
| `no_national_law_citation`（全篇未见 `#1729` 独立正文全国法引用） | **93** |

> 抽取范围说明：制定依据识别限定于序言/`第001条.md`制定句中的显式书名号《……》及同句内已明确声明的`（以下简称……）`回指（如《最高人民法院关于审理票据纠纷案件若干问题的规定》）；不作跨句或全局简称推断。

## 三、结构化形式异常线索明细

（在可比样本内——机关/字号可比 72 件、通过日↔施行日可比 17 件（其中 4 件联合司法解释已将最高法与最高检两个通过日分别与施行日比对）、公布日↔施行日可比 18 件、有效施行日 208 件——未检出结构化异常；缺失上述成对字段的条目不计入无异常样本。）

## 四、`CnLaw/Generated/JudicialInterpAuthority.lean` 证明边界与纯内核定理

- **Python 初筛、离线校验与固定镜像核验边界**：
  - **离线校验（`--check`）**：核验 `#1729` 上游索引 SHA-256 锚定；逐条检验日期、证据引文、来源文件与行号的内部一致性；全量重算所有派生字段、`summary.json`（含 `records_sha256`）、`authority_crosswalk.json`、本报告及 Lean 证书文本；前向追踪全部见证/576 件输入与精确谓词并核对 `sync_registry` 公开定理清单。
  - **固定镜像重算（`--mirror <CHECKOUT> --check`）**：除离线校验全部项目外，另从只读固定镜像 `lexifina/china-law@8cfb75cfc5` 逐字节重提原始文本字段与引文证据，防止源数据层篡改。
  - **Lean 内核证成边界**：Lean 4 内核从 `MirrorEvidenceInput` 出发完成统计守恒、`authorize` 逐件求值与三值状态机证明，**不对未提取到的镜像缺失元数据作“无异常”完备性证明**（`all_formal_anomalies_well_formed` 在 0 异常时为空列表守卫）。
- **目录与要素统计守恒**：`court_partition_sound`、`reconciled_status_partition_sound`、`live_carrier_partition_sound`、`live_doc_series_partition_sound`、`live_committee_partition_sound`。
- **全量 576 件逐件内核求值与通用定理**：`mirror_unverified_always_pending`（全称定理）、`live_mirror_count_matches`（`576` 条 1-to-1 对齐）、`all_live_mirror_jis_kernel_pending`（18 个分块通过 `list_all_append` 对 576 件逐件运行 `authorize ... asOfDay = .pendingVerification`、`effectOf = .none`、`bindingForConclusion = false`）。
- **《人民法院在线诉讼规则》（`法释〔2021〕12号`，2021-05-18 通过，2021-06-16 公布，2021-08-01 施行）四态验收与边界**：`online_litigation_before_effective`、`online_litigation_authorized_with_filing`（含受控按期备案夹具日期）、`online_litigation_authorized_pending_filing`、`online_litigation_pending_verification`、`spp_valid_authorization`、`carrier_mismatch_rejected`、`doc_number_issuer_mismatch_rejected`、`repealed_ji_rejected`。
