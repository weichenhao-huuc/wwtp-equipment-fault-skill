# 未知型号树终点 schema（schema_version 2）

> 适用范围：`references/unknown-trees/*.yaml`。v1 树保留旧 `level` 字段兼容；新改或新建树用 v2（`schema_version: 2`），长轴液下泵 `long-shaft-pump.yaml` 为样板。校验入口：`python scripts/unknown_diagnose.py --check`（含 `--check-paths`）。

## 1. 设计目标

终点必须回答“下一步做什么、谁做、结果对应什么”，不把“A 或 B”“信息不足”当结论。允许并列嫌疑，但必须带判别试验和结果映射；没有判别的终点不允许存在。

## 2. 终点 kind（三选一）

| kind | 含义 | 必填 | 禁止 |
|---|---|---|---|
| `concluded` | 单一故障族/部件已收口，带现场依据与处置 | `title`、`finding`、`action`；可选 `needs` | `discriminators`、`blocked_on` |
| `safety_stop` | 安全红线，立即停机撤离 | `title`、`finding`、`action` | `discriminators`、`blocked_on` |
| `blocked_on` | 会话挂起，等待判别试验结果 | `title`、`finding`、`action`、`blocked_on`、`discriminators` | 空判别、空结果映射 |

### 字段示例

```yaml
schema_version: 2
outcomes:
  o_trip_free:
    kind: blocked_on
    title: 盘车轻松但保护动作：电气或整定待判别
    finding: 盘车轻松、无卡阻，保护仍动作。
    action: 由合格电工按试验测绝缘、运行电流、缺相并核对保护整定。
    needs: 电气测量结果；禁止反复复位强行合闸。
    blocked_on:
      who: 持证电工
      what: 测绝缘、运行电流、三相电压并核对保护整定
      resume_map:
        绝缘低: 电机受潮或绕组故障 → 干燥或检修
        电流偏高: 机械过载或出口受阻 → 查入口/阀门/拆检
        均正常: 保护整定或接触器故障 → 核对整定并更换损坏元件
    discriminators:
      - test: insulation-resistance
        outcomes:
          绝缘低: 电机受潮或绕组故障 → 干燥或检修
          绝缘正常: 绝缘正常 → 查电流与供电
```

## 3. 共享判别试验库

`references/unknown-discriminators.yaml` 全局维护，树里只写 `test: <id>`，不重复写做法：

- 必填：`name`、`instrument`（`none | flashlight | multimeter | megger | teardown`）、`who`、`how`
- `discriminators[]` 每项：`test`（必须存在于库）、`outcomes`（至少 2 个分支，键值非空）；可选 `instrument` 覆盖库值、`note`
- 无仪表快路径：`instrument: none` 的试验只做安全观察/盘车；需要仪表时由 `blocked_on.who` 明确谁去测

## 4. 校验规则（`unknown_diagnose.py --check`）

v2 树会额外检查：

1. `kind` 只能是 `concluded | safety_stop | blocked_on`；
2. `concluded`/`safety_stop` 不得带 `discriminators` 或 `blocked_on`；
3. `blocked_on` 必须有 `blocked_on.who`、`blocked_on.what`、`blocked_on.resume_map`（至少 2 个非空映射）；
4. `blocked_on` 必须至少 1 条 `discriminators`；每条的 `test` 必须在共享试验库，`outcomes` 至少 2 个非空分支；
5. 所有终点仍须被至少一条根→终点路径走到，树无环、无品牌名、无孤立终点；
6. 不做“关键词禁‘或’”门禁：并列嫌疑可保留，靠 `blocked_on` 的结构字段要求判别动作；`concluded` 只是不允许再挂判别挂起字段。

## 5. 迁移说明

- 新树/改树直接写 v2；存量 76 张 v1 树已完成批量迁移（77/77 均为 v2），批量工具见 `scripts/migrate_unknown_trees_v2.py`。
- 改终点会影响 `tests/unknown_paths.jsonl` 的路径与期望等级（v2 `blocked_on` 沿用 `teardown` 兼容口径）；改完重跑 `python scripts/eval.py`。
- 长轴液下泵样板：24 个终点中 `concluded` 9、`safety_stop` 1、`blocked_on` 14；原 `o_need_observation` 终点已拆为问题节点 `q_basic_observe` + `o_observe_blocked` 挂起合同。
- 2027-01-02 已完成全部 77 张树迁移：`concluded` 1125 / `safety_stop` 22 / `blocked_on` 656 / 违规 0。

## 6. CI 冻结基线与统计

- `references/unknown-legacy-baseline.json` 为存量冻结基线；迁移完成后 `trees` 已清空，任何新增 v1 `suspected/teardown` 都会被拦。
- `python scripts/unknown_diagnose.py --check` 对 v1 树检查：出现基线外的新无判别挂起即失败；当前 77 张树均为 v2，新增/修改树直接按 v2 校验。
- `docs/STATUS.md` 的“未知树终点收口”一节公开四类占比：`concluded`、`safety_stop`、`blocked_on`、`违规（存量无判别）`，由 `python scripts/stats.py --write` 生成。
- 最差 10 棵树清单由 `python scripts/unknown_audit.py --write` 生成到 `docs/audits/unknown-tree-endpoints-2027-01-02.md`；违规终点才进迁移队列，`blocked_on` 带合同不计违规。
