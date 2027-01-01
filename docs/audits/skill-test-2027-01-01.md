# Skill 现场实测与整改记录（2027-01-01）

> 来源：用户上传的《污水厂设备排故 Skill 全面评估与整改报告》（评估人：韦陈浩 × WorkBuddy AI 助手）。
> 本文件归档测试结论与本次整改落地情况；详细测试对话原文见评估报告。

## 实测结论摘要

- 诊断内核（1287 条条目 + 追问树 + 出处纪律）质量过硬，4# ABS 进水潜污泵场景可一问收敛到真实根因（油室机械密封磨损→泄漏探头报警停机，与曲靖案例一致）。
- 问题集中在入口与外围：查库跨设备错配（A1）、品牌别称无法锁定（A2）、事实类选项无核实确认（A3）、多设备连锁只拆不联（A4，另见 cascade 设计方案）、结案叙述无识别（A5）、仓库 description/topics 为空（C1）、无 tag/Release/快速入口（C2）、回归未沉淀（C3）、CHANGELOG 过大（C4）。

## 本次已落地（v2.0.1 hotfix）

| 问题 | 落地内容 |
|---|---|
| A1 查库跨设备错配 | `scripts/catalog.py` 增加 ASCII 词边界匹配；`scripts/resolve.py` / `lookup.py` 多个系列命中时按设备子类/大类收窄、按最长命中词判主系列；未给型号时用设备定位结果做跨设备防错配。实测“进水泵房…4 号 ABS 进水潜污泵又跳了”不再命中浊度分析仪，改为返回 Sulzer J / ABS XFP 候选。 |
| A2 品牌别称 | `references/catalog.yaml` 为 `sulzer-j`、`abs-xfp-pe1-pe3`、`abs-rw400-650-ng` 补 `ABS` 别名；`ABS` / `ABS 泵坏了` 返回歧义清单。 |
| A3 事实类选项 | `SKILL.md` 硬规则新增事实判断类选项需现场核实、含糊回答追问依据。 |
| A5 结案叙述 | `SKILL.md` 工作流程前新增已结案复盘识别提示；测试规范要求测收敛时剥离结论。 |
| C3 回归沉淀 | `tests/cases.jsonl` 增加 c1725–c1728，`tests/identify.jsonl` 增加 i665–i667。 |
| C1/C2 | GitHub description/topics 已更新；README 顶部补 30 秒快速开始与输入→输出示例；发布 `v2.0.1` tag 与 Release。 |

## 验证结果

- `python scripts/eval.py`：9713 项种子测试全过，新增回归用例通过。
- `python scripts/validate.py`、`python scripts/stats.py --check`：通过。
- 对抗复核：`absolute pressure sensor fault` 不命中 ABS 泵；原有 `Sulzer J7` 检索与追问树路径不变。

## 后续待办（未在本轮改动）

- A4 cascade 层：按《多设备并发/连锁故障层（cascade）设计方案》先为种子模式补 provenance，挂不到源的删除，不把 draft 随仓库发布。
- B1 长轴液下泵类型（planned + 通用 unknown 树）；B2 仪表零案例回补；B3 来源质量复核。
- C4 CHANGELOG 瘦身（v2.1 前）。
