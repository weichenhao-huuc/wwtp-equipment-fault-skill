# 未知型号树终点收口审计（2027-01-02）

> 口径：v2 终点 `concluded / safety_stop / blocked_on`；v1 的 `confirmed` 计已收口、`safety` 计安全停机、`suspected/teardown` 计违规（存量无判别合同）。违规终点才是迁移队列；`blocked_on` 已带判别合同，不计违规。

## 总览

- 树总数：77（v2 已迁移 77，存量 v1 0）
- 终点总数：1803
- concluded：1125；safety_stop：22；blocked_on：656；违规（存量无判别）：0
- 违规占比：0.0%（违规为存量 v1 无判别终点；全部迁移 v2 后应为 0）

## 最差 10 棵树（按违规终点数量，其次按有判别挂起数量）

| # | 树 id | 名称 | 版本 | 终点 | 已收口 | 安全 | 有判别挂起 | 违规 | 违规占比 |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | `dry-powder-dosing` | 干粉投加/制备装置（未确认系列/型号） | v2 | 30 | 7 | 0 | 23 | 0 | 0.0% |
| 2 | `dry-scrubber` | 干式化学除臭装置（干式化学洗涤塔，未确认系列/型号） | v2 | 48 | 25 | 0 | 23 | 0 | 0.0% |
| 3 | `air-operated-diaphragm-pump` | 气动隔膜泵（气动双隔膜泵，未确认系列/型号） | v2 | 38 | 19 | 0 | 19 | 0 | 0.0% |
| 4 | `bar-screen` | 格栅机（回转式/阶梯式/链条式） | v2 | 29 | 10 | 0 | 19 | 0 | 0.0% |
| 5 | `dissolved-air-flotation` | 溶气气浮设备（DAF，未确认系列/型号） | v2 | 35 | 17 | 0 | 18 | 0 | 0.0% |
| 6 | `sodium-hypochlorite-generator` | 次氯酸钠发生器（未确认系列/型号） | v2 | 32 | 14 | 0 | 18 | 0 | 0.0% |
| 7 | `bio-odor-control` | 生物除臭设备（未确认系列/型号） | v2 | 30 | 15 | 0 | 15 | 0 | 0.0% |
| 8 | `roots-blower` | 罗茨鼓风机 | v2 | 28 | 13 | 0 | 15 | 0 | 0.0% |
| 9 | `centrifugal-blower` | 离心鼓风机/空气悬浮鼓风机 | v2 | 24 | 10 | 0 | 14 | 0 | 0.0% |
| 10 | `fiber-disc-filter` | 纤维转盘滤池/纤维转盘过滤装置（未确认系列/型号） | v2 | 29 | 15 | 0 | 14 | 0 | 0.0% |

## 迁移后复核建议

1. 违规终点已清零，77 张树全部 v2；上表按 `blocked_on` 数量排序，是合同最多、最值得人工复核的树；
2. 批量迁移时 `blocked_on` 的判别试验按关键词从共享试验注册表选取，结果分支使用注册表默认分支；高频或现场复杂树建议人工细化判别试验与结果分支；
3. 新增/修改树必须直接写 v2：`blocked_on` 带 `who/what` 与 `discriminators`（结果映射只写在 `discriminators[].outcomes`，挂起结果由脚本自动汇总，不再手写 `resume_map`），共享试验 id 见 `references/tests.yaml`；
4. 改终点后同步更新 `tests/unknown_paths.jsonl` 期望并跑全量 eval；CI 用 `references/unknown-legacy-baseline.json` 拦截新增 v1 无判别挂起。

## v2 样板

- `long-shaft-pump`：24 个终点，concluded 9 / safety_stop 1 / blocked_on 14 / 违规 0；共享试验注册表见 `references/tests.yaml`。
