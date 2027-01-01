# 条目 schema（v2：型号手册 + 追问树）

> 写条目之前先读 [`docs/authoring-workflow.md`](../docs/authoring-workflow.md)：完整工作流（抓手册 → 建条目 → 写 triage → 补案例 → 测试 → 提交）、自检表和已知坑位。

每条故障 = `references/faults/<id>.yaml` 一个文件，文件名即 `id`。条目必须登记在 `references/catalog.yaml` 的一条 active 系列（line）下，且 `applies_to` 与 line 的 brand/series/models 一致（validate.py 会查）。

## 字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `id` | str | 全局唯一，格式 `<设备缩写>-<品牌>-<现象>`，如 `pump-sulzer-j-no-start` |
| `equipment` | str | 设备类别，如“潜水排污泵” |
| `applies_to` | map | 适用边界：`brand`、`series`、`models`（列表）。**不同型号手册的排故表不能互套** |
| `title` | str | 一句话描述这条故障现象 |
| `phenomenon` | list[str] | 现场大白话关键词，供 `lookup.py` 子串打分；越贴近工人说法越好 |
| `triage` | list | 追问树，见下 |
| `causes` | list | 可能原因，见下 |
| `safety` | list | 安全门：每条 `clause`（CJJ 60 条文号）+ `quote`（逐字原文）+ `note` |

### triage：追问树节点

```yaml
- id: q1                       # 节点 id，全条目唯一
  ask: 向用户提的问题（一次只问一个）
  why: 为什么先问这个（把哪些原因分开）
  options:
    - key: a                   # 选项编号，同节点内唯一
      text: 选项描述（照现场回答对）
      then: q2                 # ①跳到下一问
      # conclude: [c1]         # ②落到原因（causes 的 id，可多个）
      # see: pump-xxx-yyy      # ③转去另一条故障条目
      # other: 说明文字         # ④表里列的原因都排除了
```

每个选项**只能**落到 `then` / `conclude` / `see` / `other` 四种之一；从第一问出发沿 `then` 必须能走到所有节点；每个 `cause` 至少被一个 `conclude` 引用。

### causes：原因

| 字段 | 说明 |
|---|---|
| `id` | 条目内唯一，如 `c1` |
| `cause` | 原因（来自手册原文的“原因”列，尽量不重写） |
| `prior` | high / medium / low（编排判断：先查哪个） |
| `confirm` | 怎么确认是这个原因（现场可做的判据） |
| `fix` | 处置（来自手册原文的“解决方法”列） |
| `sources` | 引文列表，见下 |

### sources：按来源类型分别校验

```yaml
- type: manual        # 厂家型号手册
  doc: sulzer-j-series  # 对应 references/manuals/sulzer-j-series.md
  section: "12 表6"
  quote: "叶轮受阻。"   # 必须逐字出自该摘录文件
- type: regulation    # CJJ 60 条文（只做安全红线 / 阈值）
  clause: "3.2.5"
  quote: "..."
- type: case          # 期刊/案例库维修案例（L2，补充现场实例）
  case_id: huang-jie-2001   # 对应 references/cases/huang-jie-2001.md
  title: 篇名
  author: 作者
  year: 2001
  venue: 期刊名
  note: 跨品牌/跨机型旁证时说明（可选）
  quote: 摘要或正文原句   # 必须逐字出自该案例摘录文件
- type: experience    # 行业经验（L3）
  url: https://...
  quote: 原话
```

## 来源分层（`references/provenance.yaml`）

来源的**出处类型与盘点日期**集中登记在 `references/provenance.yaml`，不重复写进每条 fault 的 `sources`：

- 手册摘录以文件名 stem 为 key 挂在 `manuals.<doc>`（对应 `sources[].type: manual` 的 `doc`）；
- 案例以文件名 stem 为 key 挂在 `cases.<case_id>`（对应 `sources[].type: case` 的 `case_id`）；
- `type: regulation` 的法规/标准条文固定属 `standard`，不逐条登记；`experience` 属临时经验，仍按来源处 `url` 与 `quote` 校验。

```yaml
schema_version: 1
verified_at: '2026-12-29'       # 本次来源盘点日期（YYYY-MM-DD）
manuals:
  sulzer-j-series:
    source_tier: official_pdf   # 见下表
    verified_at: '2026-12-29'
    source_url: https://...     # 原文链接；无链接时改填 no_url_reason
    note: 原厂官网公开 PDF（摘录自...）
    excerpt_date: '2026-12-24'  # 可选，文件头摘录日期
    extra_urls: [https://...]   # 可选，对照页/副本页（最多列 3 条）
cases:
  huang-jie-2001:
    source_tier: journal_article
    verified_at: '2026-12-29'
    source_url: https://...
    note: 期刊论文（原刊名/年期照录）
```

| `source_tier` | 含义 | 典型来源 |
|---|---|---|
| `official_pdf` | 原厂/官方公开 PDF | 厂家官网 PDF、政府许可档案托管的原厂 O&M |
| `official_web` | 厂商/官方公开网页 | 厂家官网技术文章网页（非 PDF） |
| `journal_article` | 期刊/会议论文 | 有明确刊名/年期/ISSN/DOI 的论文 |
| `official_public` | 政府/水务/国企/协会等官方公开材料 | 水务局/环保局/水司/议会/协会官网、事故调查报告 |
| `manufacturer_article` | 厂商/服务商技术文章或案例 | 厂家案例页、维修企业案例、经销商技术文 |
| `industry_media` | 行业媒体/门户/自媒体 | 行业报纸、门户网站、公众号、地方媒体 |
| `community_ugc` | 论坛/社区 UGC | 行业论坛帖、社区发帖 |
| `third_party_copy` | 第三方文库/文档站副本或来源不明转载 | 豆丁/人人文库/道客巴巴/手册镜像站、原刊未标注的期刊网页面 |
| `book_excerpt` | 专业书/案例集摘录 | 预留枚举 |
| `standard` | 法规/标准原文 | CJJ 60 等（`type: regulation`） |

登记口径：

1. 来源性质以文件头的「来源性质 / 来源 / 收录方」为准；**否定句不算分类依据**（如“非厂商 / 非期刊 / 不是独立第三方政府报告”）；
2. 期刊网页面只有“收录”但原刊未标注/待核时，归 `third_party_copy`，不冒充 `journal_article`；
3. 手册层级只允许 `official_pdf` / `official_web` / `third_party_copy` 三档；
4. `source_url` 写文件头中的原始 URL（含括号、查询串原样保留），不要从正文里截断；确实没有可访问链接时写 `no_url_reason`（如原文链接已失效/未保留）；
5. 链接巡检用 `python scripts/link_check.py --write` 生成 `docs/audits/link-check-<date>.md`；巡检结果只反映执行时网络环境（403/419/412 等受限、超时、5xx 不等同于内容失效），不作为直接删源的单一依据。

## 多设备连锁模式（`references/cascade.yaml`，v2.1.0）

- 顶层 `schema_version: 1` + `patterns` 列表；每条模式字段：`id`（`cascade-001` 形）、`name`、`trigger`、`effect`、`mechanism`、`direction`（downstream / upstream / parallel）、`severity_hint`（high / medium / low）、`observable`、`source_tier`、`status`、`sources`、`cues`。
- `status` 只允许 `active`：draft / 未挂源模式不得随仓库发布；挂不到 CJJ 60-2011 条文或仓库案例逐字原文的链宁可删除。
- `sources` 每项为 `regulation`（standard / clause / quote，quote 必须在 CJJ 60 摘录对应条文中逐字出现）或 `case`（case_id / quote / note，quote 必须在 `references/cases/<case_id>.md` 中逐字出现，note 写明借用边界，case 需已在 `provenance.yaml` 登记）。
- `mechanism` 只写机理，不得含数字或品牌/系列名；`cues` 至少 2 组，每组 `{any: [关键词, ...]}`，全部组都命中才算匹配，避免单关键词误报。
- `scripts/cascade.py --match` 输出候选顺序（按描述中最早出现位置排）、来源条数与 `out_of_scope` / `need_user_choice` 提示；`validate.py` 逐条校验上述规则，`tests/cascade_cases.jsonl` 为回归用例。详见 [`../docs/cascade.md`](../docs/cascade.md)。

## 校验规则（`scripts/validate.py`）

1. 必填字段齐全，`id` = 文件名；`applies_to` 要写全 brand / series / models；`prior` ∈ high/medium/low；
2. 追问树结构合法：节点 id 唯一、选项四选一、`then` / `conclude` / `see` 都能落到存在的东西、节点全部可达、每个 cause 都被引用；
3. `manual` 的 quote 必须是 `references/manuals/<doc>.md` 的逐字子串（去空白后比对）；
4. `regulation` / `safety` 的 clause 必须在 `references/standards/cjj60-excerpts.txt` 中，quote 逐字出自该条；
5. `case` 的 `case_id` 必须对应 `references/cases/<case_id>.md`，`quote` 逐字出自该摘录；同时写题录 title / author / year / venue（题录不完整的如实标注）；`experience` 必须有 url；
6. 来源分层：`references/provenance.yaml` 必须与 `references/manuals/*.md`、`references/cases/*.md` 一一对应（无缺无多），每条写明 `source_tier`（合法枚举，手册限三档）、`verified_at`（YYYY-MM-DD）、`source_url` 或 `no_url_reason`、`note`；fault 中的 `manual`/`case` 来源必须能在 provenance 查到对应条目；
7. 目录校验：每个条目必须且只能登记在 `references/catalog.yaml` 的一条 active 系列下，`applies_to` 的 brand/series/models 与该系列一致；active 系列必须有条目、planned 系列不得挂条目；别称不能跨子类重复。

## 新增一条怎么做

0. **先定目录位置**：在 `references/catalog.yaml` 里确认/新建大类→子类→系列（只建目录不写条目用 planned）；
1. **再放手册**：把用到的说明书段落/故障表逐字抄进 `references/manuals/<doc>.md`（写清文档名、原文链接、摘录日期），并在 `references/provenance.yaml` 的 `manuals.<doc>` 登记 `source_tier / verified_at / source_url / note`；
2. **再写条目**：`references/faults/<id>.yaml`，`applies_to` 写清型号范围，`triage` 按“先便宜后拆机”排问题，`causes` 的 confirm/fix 照手册原文来；把 id 登记到 catalog 系列的 `entries` 并把系列标 active；
3. **补案例**（可选，L2）：找到公开可查的期刊/案例库文章，把题录+原句抄进 `references/cases/<case_id>.md`（写清作者/标题/期刊/年份/链接/摘录日期），并在 `references/provenance.yaml` 的 `cases.<case_id>` 登记来源层级；条目里用 `type: case` 引用；跨品牌/跨机型的要写 `note` 说明；案例里出现手册没列的现场原因，也可以加一条 cause 并写明“表 6 未列，案例补充”；
4. **补测试**：`tests/identify.jsonl` 加定位用例，`tests/cases.jsonl` 加检索用例，`tests/triage_paths.jsonl` 加路径用例；
5. 跑 `python scripts/validate.py` 和 `python scripts/eval.py`，全过才提交；顺便核对 README 里的数字。

## v1 条目说明

`docs/archive/v1/` 是早期的 CJJ 60 条文版（3 条），只作对照，不参与校验。现在的定位：CJJ 60 只当安全门和阈值，不当排故知识主体。