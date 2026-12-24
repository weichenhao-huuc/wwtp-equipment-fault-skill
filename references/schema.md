# 条目 schema

每条故障 = `references/faults/<id>.yaml` 一个文件，文件名即 `id`。

| 字段 | 类型 | 说明 |
|---|---|---|
| `id` | str | 全局唯一，格式 `<设备>-<序号>`，如 `pump-01` |
| `equipment` | str | 设备类别，如“水泵（干式离心泵 / 潜水泵）” |
| `unit` | str | 所属单元，对应 CJJ 60 章节，如“进水泵房” |
| `title` | str | 一句话描述这条故障 |
| `phenomenon` | list[str] | 现场大白话关键词，供检索匹配；越贴近工人说法越好 |
| `triage` | list | 追问项：`ask`（问什么）、`why`（为什么问）、`basis`（条文号） |
| `causes` | list | 可能原因：`cause`、`prior`（high/medium/low）、`test`（怎么区分）、`basis` |
| `checklist` | list | 排查顺序：`step`、`basis` |
| `safety` | str | 安全提示，条文原文照录，不得弱化 |
| `prevention` | str | 预防/维护保养 |
| `sources` | list | `standard`、`clause`（条文号）、`quote`（逐字摘录） |

## 校验规则（`scripts/validate.py`）

1. 必填字段齐全，`id` 与文件名一致；
2. `prior` 只能是 high / medium / low；
3. 每个 `basis` 必须能在 `references/standards/*.txt` 找到对应条文；
4. 每条 `quote` 必须逐字出自同一 `clause` 的摘录（去空白后比对）。

## 新增条文怎么加

1. 从正式文本抄一段到 `references/standards/cjj60-excerpts.txt`，写成 `[条文号]` + 原文，并更新文件头的核对日期；
2. 在条目里引用该条文号，`quote` 从摘录里复制；
3. 跑 `python scripts/validate.py`，通过才算完成。