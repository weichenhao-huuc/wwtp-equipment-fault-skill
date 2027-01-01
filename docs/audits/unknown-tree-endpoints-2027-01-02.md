# 未知型号树终点收口审计（2027-01-02）

> 口径：v2 终点 `concluded / safety_stop / blocked_on`；v1 的 `confirmed` 计已收口、`safety` 计安全停机、`suspected/teardown` 计违规（存量无判别合同）。违规终点才是迁移队列；`blocked_on` 已带判别合同，不计违规。

## 总览

- 树总数：77（v2 已迁移 1，存量 v1 76）
- 终点总数：1803
- concluded：1125；safety_stop：22；blocked_on：14；违规（存量无判别）：642
- 违规占比：35.6%（目标不是压到 0，而是迁移为带判别合同的 `blocked_on`）

## 最差 10 棵树（按违规终点数量，其次按违规占比）

| # | 树 id | 名称 | 版本 | 终点 | 已收口 | 安全 | 有判别挂起 | 违规 | 违规占比 |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | `dry-powder-dosing` | 干粉投加/制备装置（未确认系列/型号） | v1 | 30 | 7 | 0 | 0 | 23 | 76.7% |
| 2 | `dry-scrubber` | 干式化学除臭装置（干式化学洗涤塔，未确认系列/型号） | v1 | 48 | 25 | 0 | 0 | 23 | 47.9% |
| 3 | `bar-screen` | 格栅机（回转式/阶梯式/链条式） | v1 | 29 | 10 | 0 | 0 | 19 | 65.5% |
| 4 | `air-operated-diaphragm-pump` | 气动隔膜泵（气动双隔膜泵，未确认系列/型号） | v1 | 38 | 19 | 0 | 0 | 19 | 50.0% |
| 5 | `sodium-hypochlorite-generator` | 次氯酸钠发生器（未确认系列/型号） | v1 | 32 | 14 | 0 | 0 | 18 | 56.2% |
| 6 | `dissolved-air-flotation` | 溶气气浮设备（DAF，未确认系列/型号） | v1 | 35 | 17 | 0 | 0 | 18 | 51.4% |
| 7 | `roots-blower` | 罗茨鼓风机 | v1 | 28 | 13 | 0 | 0 | 15 | 53.6% |
| 8 | `bio-odor-control` | 生物除臭设备（未确认系列/型号） | v1 | 30 | 15 | 0 | 0 | 15 | 50.0% |
| 9 | `centrifugal-blower` | 离心鼓风机/空气悬浮鼓风机 | v1 | 24 | 10 | 0 | 0 | 14 | 58.3% |
| 10 | `gate-valve` | 闸阀/蝶阀/止回阀等通用阀门 | v1 | 24 | 10 | 0 | 0 | 14 | 58.3% |

## 迁移建议

1. 先迁上表中违规数量最多、现场高频的设备树，一次只迁一棵，保留 v1 基线不新增；
2. 迁移时按 `docs/unknown-tree-endpoints.md`：confirmed→`concluded`、safety→`safety_stop`、suspected/teardown→`blocked_on` + 共享试验库 + who/what/resume_map；
3. 迁移后同步更新 `tests/unknown_paths.jsonl` 的路径/期望等级并跑全量 eval；
4. 未迁移的 v1 树继续受 `references/unknown-legacy-baseline.json` 冻结基线约束，CI 只拦新增无判别挂起。

## v2 样板

- `long-shaft-pump`：24 个终点，concluded 9 / safety_stop 1 / blocked_on 14 / 违规 0；共享试验库见 `references/unknown-discriminators.yaml`。
