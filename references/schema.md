# 条目 schema（v2：型号手册 + 追问树）

每条故障 = `references/faults/<id>.yaml` 一个文件，文件名即 `id`。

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
- type: case          # 期刊维修案例（L2，待补）
  title: 篇名
  author: 作者
  year: 2020
  venue: 期刊名
  quote: 摘要原句
- type: experience    # 行业经验（L3）
  url: https://...
  quote: 原话
```

## 校验规则（`scripts/validate.py`）

1. 必填字段齐全，`id` = 文件名；`applies_to` 要写全 brand / series / models；`prior` ∈ high/medium/low；
2. 追问树结构合法：节点 id 唯一、选项四选一、`then` / `conclude` / `see` 都能落到存在的东西、节点全部可达、每个 cause 都被引用；
3. `manual` 的 quote 必须是 `references/manuals/<doc>.md` 的逐字子串（去空白后比对）；
4. `regulation` / `safety` 的 clause 必须在 `references/standards/cjj60-excerpts.txt` 中，quote 逐字出自该条；
5. `case` 必须有题录四要素；`experience` 必须有 url。

## 新增一条怎么做

1. **先放手册**：把用到的说明书段落/故障表逐字抄进 `references/manuals/<doc>.md`（写清文档名、原文链接、摘录日期）；
2. **再写条目**：`references/faults/<id>.yaml`，`applies_to` 写清型号范围，`triage` 按“先便宜后拆机”排问题，`causes` 的 confirm/fix 照手册原文来；
3. **补测试**：`tests/cases.jsonl` 加检索用例，`tests/triage_paths.jsonl` 加路径用例；
4. 跑 `python scripts/validate.py` 和 `python scripts/eval.py`，全过才提交。

## v1 条目说明

`references/_archive_v1/` 是早期的 CJJ 60 条文版（3 条），只作对照，不参与校验。现在的定位：CJJ 60 只当安全门和阈值，不当排故知识主体。