# 全国性法律 ↔ 国务院行政法规 ↔ 两高司法解释三层联动级联与位阶汇总报告（阶段四）

> **基准日**：`2026-12-12` · **固定语料锚点**：`lexifina/china-law@8cfb75cfc5` · **方法论**：零大模型确定性三层聚合 + `CnLaw.Kernel.Organization` & `CnLaw.Kernel.InterpretiveAuthority` 纯内核证成（严格区分已证成事实、机械候选与官本核校边界）
> 本文件由 `scripts/cross_level_cascade_audit.py` 自动生成，严禁手改。

## 一、三层规范全景基线与数据边界

| 规范层级 | 固定镜像/目录规模 | 扫描/待核基线 | 纳入本阶段四三层联动项 | 口径与证据边界说明 |
| --- | ---: | ---: | ---: | --- |
| **第一层：全国性法律** | 310 部（现行 300 + 废止 10） | 23,257 条 / 37,866 款 / 3,503 引用 | **136** | 静态体检共 137 项；剔除 1 项纯单法内部标点失衡后全部 136 项纳入三层联动 |
| **第二层：国务院行政法规** | 716 目录（现行 584、修正 15、废止 99、待核 18） | 22,155 条 / 33,156 款 / 2,756 引用 | **569** | 含静态体检 534 项（其中 12 处制定依据第1条直指已废止上位法，已标注不重复计数）+ Z3 上位法期限下限冲突 35 项；另记司法部库独有待施行/缺镜像 3 部、上游勘误 21 项及相邻版本数值回归 585 对（27 处门槛变化、1 处历史倒挂） |
| **第三层：两高司法解释** | 727 末端目录（排除 180 个历史树） | 镜像筛选待核 **576 件**（9,016 条 / 4,310 引用） | **78** | **576 件系沿用 `#1769` 冻结覆盖表的镜像筛选待核集合，非官本全量现行有效证明**；阶段三全量 576 件经 `InterpretiveAuthority` 证成 `.pendingVerification`，`#455` 精选 36/36 精准衔接（35 件镜像缺字号）；纳入静态跨层级 76 项（剔除 4 项单件标点失衡）+ 单列已知被 `法释〔2025〕5号` 废止的冻结残留 **2 项** |
| **三层合计（去重不重计）** | — | — | **783** | `proved` **183** + `mechanical` **598** + `official_erratum` **2** |

### 六类非重叠联动项统计总览

| 类别代码 | 中文含义 | 性质（basis） | 数量 | 证明/复核边界 |
| --- | --- | --- | ---: | --- |
| `repeal_cascade_lag` | 上位法废止级联滞后（refToInactive） | `proved` | **97** | 全部 97 项经 Lean 内核证成目标规范已于基准日前废止（其中 **17 处**为行政法规第1条或司法解释序言制定依据） |
| `amendment_dangling_ref` | 上位法修订条号/款项断链（danglingRef） | `proved` | **51** | 全部 51 项经 Lean 内核证成被援引款号严格大于现行上位法该条实有款数（`actualParas < citedPara`） |
| `period_limitation_clash` | 复议/起诉期低于上位法下限（Z3/Lean） | `proved` | **35** | 全部 35 项经 Z3 与 Lean 证成行政法规 15 日期限严格短于《行政复议法》60 日（21 项）或《行政诉讼法》180 日（14 项） |
| `stale_institution_residual` | 机构改革失效名称残留（staleName） | `mechanical` | **544** | 跨三层 14 组旧机关名称映射；机构改革已撤并机关在内核中不可再作为现行授权主体，但旧法条文清理与职权承继须法学复核 |
| `cross_tier_definition_divergence` | 跨层级/跨法定义差异候选（conflictingDefinition） | `mechanical` | **54** | 严格遵循法律术语相对性原则：仅作同名异义机械候选打包，绝不直接定性为下位法抵触上位法 |
| `frozen_baseline_status_lag` | 冻结镜像基线已知官方废止残留（status erratum） | `official_erratum` | **2** | 显式隔离已知被 `法释〔2025〕5号` 第31条自 `2025-04-26` 起废止但留在冻结 576 件集合的 `eda1324300e6` 与 `a1f065e3ab64` |

## 二、上位法废止/法典化级联滞后清单（共 97 项 `proved`）

| 立法废止/法典化节点 | 施行/废止日 | 全国性法律 | 行政法规（含制定依据） | 司法解释（含制定依据） | 合计 | 主要受波及已废止法源 |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| 《中华人民共和国生态环境法典》施行（第1242条废止10部单行环保法） | `2026-08-15` | 9 | 40（制定依据 12） | 8（制定依据 2） | **57** | 《海洋环境保护法》(18)、《环境保护法》(14)、《放射性污染防治法》(8)、《固体废物污染环境防治法》(6) |
| 《中华人民共和国民法典》施行（第1260条废止9部单行民事法律） | `2021-01-01` | 14 | 3 | 8（制定依据 3） | **25** | 《民法通则》(7)、《合同法》(5)、《继承法》(5)、《物权法》(3) |
| 《中华人民共和国监察法》施行（第69条废止《行政监察法》） | `2018-03-20` | 0 | 5 | 0 | **5** | 《行政监察法》(5) |
| 国务院令第691号施行（废止《营业税暂行条例》） | `2017-11-19` | 0 | 1 | 0 | **1** | 《营业税暂行条例》(1) |
| 《女职工劳动保护特别规定》施行（废止1988年《女职工劳动保护规定》） | `2012-04-28` | 0 | 1 | 0 | **1** | 《女职工劳动保护规定》(1) |
| 《中华人民共和国治安管理处罚法》施行（第119条废止《治安管理处罚条例》） | `2006-03-01` | 0 | 7 | 1 | **8** | 《治安管理处罚条例》(8) |

### 关键口径对账：`#1729` `retired_title`（97 处）↔ `#1769` 正文 `refToInactive`（17 处）

- `#1729`（`results/judicial_links/`）在 `mirror_active`（583 目录）中共检出 **97 处** `retired_title` 引用：其中 **58 处**（覆盖 6 件司法解释）归属已被 `#1769` 7 项废止/替代覆盖表排除的旧解释；其余 **39 处**（覆盖 15 件司法解释）位于冻结 576 件镜像筛选集合内（多含时间效力/过渡衔接或历史背景条款，如《民法典时间效力规定》）。
- `#1769`（`results/ji_static_audit/`）在反假阳性过滤废止声明与过渡条款、并纳入 `2026-08-15` 生态环境法典 10 部废止旧法后，检出实证正文/制定依据失效引用 **17 处**（其中 **5 处**为序言首行制定依据直接援引已废止的《物权法》《民法通则》《环境保护法》）。

## 三、上位法修订条号/款项断链（51 项）与复议/起诉期下限冲突（35 项）

对照 `#1729` `edition_links` 全量 **762** 条跨版本条号历史回查记录（`same_number` 376、`text_changed` 169、`no_window` 114、`renumbered` 103），全部 **51 项** `danglingRef`（行政法规 1 项 + 司法解释 50 项）按目标上位法分布如下：

| 目标上位全国性法律 | 所属法律部门 | 行政法规断链 | 司法解释断链 | 断链合计 | `#1729` 历史回查（移位/异文/缺窗） |
| --- | --- | ---: | ---: | ---: | --- |
| 《民事诉讼法》 | 诉讼与非诉讼程序法 | 0 | 19 | **19** | 总 188（移位 80 / 异文 19 / 缺窗 28） |
| 《反不正当竞争法》 | 经济法 | 0 | 13 | **13** | 总 11（移位 2 / 异文 1 / 缺窗 0） |
| 《公司法》 | 民法商法 | 0 | 6 | **6** | 总 22（移位 2 / 异文 20 / 缺窗 0） |
| 《刑事诉讼法》 | 诉讼与非诉讼程序法 | 0 | 4 | **4** | 总 25（移位 14 / 异文 7 / 缺窗 4） |
| 《仲裁法》 | 诉讼与非诉讼程序法 | 0 | 2 | **2** | 总 11（移位 0 / 异文 4 / 缺窗 7） |
| 《海商法》 | 民法商法 | 0 | 2 | **2** | 总 9（移位 2 / 异文 7 / 缺窗 0） |
| 《专利法》 | 民法商法 | 0 | 1 | **1** | 总 15（移位 3 / 异文 2 / 缺窗 0） |
| 《刑法》 | 刑法 | 0 | 1 | **1** | 总 399（移位 0 / 异文 104 / 缺窗 9） |
| 《著作权法》 | 民法商法 | 1 | 0 | **1** | 未纳入 `#1729` 历史对齐子集 |
| 《行政处罚法》 | 行政法 | 0 | 1 | **1** | 总 1（移位 0 / 异文 0 / 缺窗 1） |
| 《行政诉讼法》 | 诉讼与非诉讼程序法 | 0 | 1 | **1** | 总 24（移位 0 / 异文 0 / 缺窗 24） |

### 行政法规复议/起诉期低于现行上位法下限（35 项 Z3/Lean 已证成）

| 上位法下限锚点 | 上位法施行日 | 所属部门 | 受波及条文数 | 涉及行政法规数 | 冲突窗口 |
| --- | --- | --- | ---: | ---: | --- |
| 《中华人民共和国行政复议法》第20条第1款（60日复议申请期限下限） | `2024-01-01` | 行政法 | **21** | 20 | 第 16–60 日（45 日） |
| 《中华人民共和国行政诉讼法》第46条第1款（6个月/180日起诉期限下限，除外仅限法律） | `2015-05-01` | 诉讼与非诉讼程序法 | **14** | 14 | 第 16–180 日（165 日） |

## 四、机构改革失效名称残留（544 项 `mechanical`）与跨层级定义差异（54 项 `mechanical`）

- 跨三层共汇总 **544 处** 机构改革旧称残留（全国性法律 98、行政法规 437、司法解释 9），全部收敛至 **14 组**「旧称 → 现行承继机构」映射：
  - **sc_reform_2023（`2023-05-18`）**：共 **2 处**（法律 0 / 行政法规 0 / 司法解释 2）；高频映射：`中国银行保险监督管理委员会 -> 国家金融监督管理总局` (2)。
  - **sc_reform_2018（`2018-03-17`）**：共 **542 处**（法律 98 / 行政法规 437 / 司法解释 7）；高频映射：`工商行政管理部门 -> 市场监督管理部门` (335)；`工商行政管理机关 -> 市场监督管理部门` (68)；`安全生产监督管理部门 -> 应急管理部门` (62)；`环境保护行政主管部门 -> 生态环境主管部门` (57)；`质量技术监督部门 -> 市场监督管理部门` (7)。
- **跨层级/跨法定义差异候选（54 项 `mechanical`）**：含全国性法律跨法 15 组 + 行政法规对照上位全国性法律 39 组。全部严守「法律术语相对性」原则，仅列为机械候选打包移交部门法专家复核，不自动判定为下位法抵触上位法。
- **冻结镜像基线已知官方废止残留（2 项 `official_erratum`）**：显式单列 `eda1324300e6`（法释〔2020〕10号）与 `a1f065e3ab64`（法释〔2007〕6号），均已由 `法释〔2025〕5号` 第31条自 `2025-04-26` 起废止（同镜像缺顿号异写副本 `6f102c6897de` 已标 `repealed`），避免误将冻结 576 件作为官本现行有效基数。

## 五、分部门法学专家评审包导航（零 Lean 代码）

本阶段四在隔离目录 [`reports/expert_review_packets/cross_level/`](expert_review_packets/cross_level/README.md) 下按九大部门法及「跨部门或未标唯一上位法」单列分册输出（不覆写第一期全国 310 部法律评审包；全国性法律条目保留其法定所属部门，行政法规与司法解释的引用/期限/定义项按目标上位法部门路由，机构旧称残留仅在制定依据指向唯一上位法部门时归入对应分册，其余诚实归入未指派分册）：

| 部门分册 | 废止滞后 | 条号断链 | 期限下限冲突 | 机构旧称残留 | 定义差异候选 | 基线废止残留 | 合计 | 评审包文件 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| 宪法 | 0 | 0 | 0 | 0 | 0 | 0 | **0** | [01_constitution.md](expert_review_packets/cross_level/01_constitution.md) |
| 宪法相关法 | 5 | 0 | 0 | 0 | 0 | 0 | **5** | [02_constitutional_related.md](expert_review_packets/cross_level/02_constitutional_related.md) |
| 民法商法 | 17 | 10 | 0 | 61 | 16 | 0 | **104** | [03_civil_commercial.md](expert_review_packets/cross_level/03_civil_commercial.md) |
| 行政法 | 9 | 1 | 21 | 20 | 9 | 0 | **60** | [04_administrative.md](expert_review_packets/cross_level/04_administrative.md) |
| 经济法 | 9 | 13 | 0 | 59 | 16 | 0 | **97** | [05_economic.md](expert_review_packets/cross_level/05_economic.md) |
| 社会法 | 2 | 0 | 0 | 21 | 2 | 0 | **25** | [06_social.md](expert_review_packets/cross_level/06_social.md) |
| 生态环境法 | 55 | 0 | 0 | 14 | 11 | 0 | **80** | [07_ecological_environment.md](expert_review_packets/cross_level/07_ecological_environment.md) |
| 刑法 | 0 | 1 | 0 | 0 | 0 | 2 | **3** | [08_criminal.md](expert_review_packets/cross_level/08_criminal.md) |
| 诉讼与非诉讼程序法 | 0 | 26 | 14 | 2 | 0 | 0 | **42** | [09_procedural.md](expert_review_packets/cross_level/09_procedural.md) |
| 跨部门或未标唯一上位法 | 0 | 0 | 0 | 367 | 0 | 0 | **367** | [10_cross_department_unassigned.md](expert_review_packets/cross_level/10_cross_department_unassigned.md) |

## 六、`CnLaw/Generated/CrossLevelCascadeAudit.lean` 证明边界与纯内核定理

- **离线核验（`python scripts/cross_level_cascade_audit.py --check`）**：逐一核验全部 17 份上游承诺文件的 SHA-256 锚定；拒绝 JSON 重复键与 `bool`/`int` 类型混淆；逐字节比对 `summary.json`、`anchor_timeline.json`、`cascade_items.jsonl`、本报告、全部 11 份分部门评审包及 Lean 证书文本；前向追踪全部 97+51+35 项见证 ID 并核对 `sync_registry` 公开定理清单。
- **统计守恒与全量见证定理（零 `sorry`、零自定义 `axiom`、零 `native_decide`）**：`category_partition_sound`、`three_tier_item_partition_sound`、`repeal_anchor_partition_sound`、`enacting_basis_repealed_partition_sound`、`limitation_clash_partition_sound`、`judicial_links_retired_reconciliation_sound`、`department_partition_sound`、`all_repeal_cascade_witnesses_valid`（97 项非空真 + 17 项制定依据计数 `repeal_cascade_witness_counts`）、`all_dangling_ref_witnesses_valid`（51 项非空真 `dangling_ref_witness_count`）、`all_limitation_clash_witnesses_valid`（35 项非空真 `limitation_clash_witness_count`）。
- **`CnLaw.Kernel.Organization` 机构改革失效授权定理**：通用全称定理 `ended_grantee_never_authorized` 与 2018/2023 国务院机构改革实证档案定理 `stale_reform_orgs_ended_at_as_of`、`stale_saic_grant_denied_post_2018_reform`、`stale_cbirc_grant_denied_and_nfra_tristate_post_2023`。
- **`CnLaw.Kernel.InterpretiveAuthority` 废止时间窗级联定理**：通用全称定理 `inactive_ji_never_binding` 与 `法释〔2020〕10号`（`eda1324300e6`）被 `法释〔2025〕5号` 废止边界定理 `ip_criminal_ji3_repealed_at_20250426`、`ip_criminal_ji3_active_day_before_repeal`、`ip_criminal_ji3_mirror_unverified_stays_pending`。
