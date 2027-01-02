# 未知型号树终点 schema（schema_version 2）

> 适用范围：`references/unknown-trees/*.yaml`。v1 树保留旧 `level` 字段兼容；新改或新建树用 v2（`schema_version: 2`），长轴液下泵 `long-shaft-pump.yaml` 为样板。校验入口：`python scripts/unknown_diagnose.py --check`（含 `--check-paths`）。

## 1. 设计目标

终点必须回答“下一步做什么、谁做、结果对应什么”，不把“A 或 B”“信息不足”当结论。允许并列嫌疑，但必须带判别试验和结果映射；没有判别的终点不允许存在。

## 2. 终点 kind（三选一）

| kind | 含义 | 必填 | 禁止 |
|---|---|---|---|
| `concluded` | 单一故障族/部件已收口，带现场依据与处置 | `title`、`finding`、`action`；可选 `needs` | `discriminators`、`blocked_on` |
| `safety_stop` | 安全红线，立即停机撤离 | `title`、`finding`、`action` | `discriminators`、`blocked_on` |
| `blocked_on` | 会话挂起，等待判别试验结果 | `title`、`finding`、`action`、`blocked_on`（who/what）、`discriminators` | 空判别、空结果映射 |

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
    discriminators:
      - test: insulation-resistance
        outcomes:
          绝缘低: 电机受潮或绕组故障 → 干燥或检修
          绝缘正常: 绝缘正常 → 查电流与供电
```

## 3. 共享判别试验库

`references/tests.yaml` 是共享判别试验**注册表**（唯一真源），树里只写 `test: <id>`，不重复写做法；每条试验登记 `name`、`instrument`、`applies_to_categories`、`requires_power_off`、`who`、`safety_note`、`how`、`default_outcomes` 与 `used_by`（引用它的树清单）：

- 必填：`name`、`instrument`（`none | flashlight | multimeter | megger | teardown`）、`applies_to_categories`、`requires_power_off`、`who`、`safety_note`、`how`、`default_outcomes`、`used_by`
- `applies_to_categories`：该试验可适用的设备大类 id 列表（取自 `references/catalog.yaml` 的 15 个大类，非空、不重复）；树挂的每条 `test` 必须包含该树 `category`，否则 `registry_tests.py --check` 与 `unknown_diagnose.py --check` 均报错（CI 已接入）
- 维护：`python scripts/registry_tests.py --write` 重算 `used_by`，`--check` 校验字段齐全、无未注册引用、`applies_to_categories` 合法且匹配树大类、引用清单与树一致（CI 已接入）
- `discriminators[]` 每项：`test`（必须存在于库）、`outcomes`（至少 2 个分支，键值非空）；可选 `instrument` 覆盖库值、`note`
- 无仪表快路径：`instrument: none` 的试验只做安全观察/盘车；需要仪表时由 `blocked_on.who` 明确谁去测

## 4. 校验规则（`unknown_diagnose.py --check`）

v2 树会额外检查：

1. `kind` 只能是 `concluded | safety_stop | blocked_on`；
2. `concluded`/`safety_stop` 不得带 `discriminators` 或 `blocked_on`；
3. `blocked_on` 必须有 `blocked_on.who`、`blocked_on.what`；结果映射只写在 `discriminators[].outcomes`，由校验器/渲染器自动汇总，**不再手写 `resume_map`**（旧字段若残留须等于汇总结果，否则报错）；
4. `blocked_on` 必须至少 1 条 `discriminators`；每条的 `test` 必须在共享试验注册表，且该试验的 `applies_to_categories` 必须包含树的大类 `category`；`outcomes` 至少 2 个非空分支；汇总后至少 2 个结果分支，跨试验不得出现同键冲突；
5. 所有终点仍须被至少一条根→终点路径走到，树无环、无品牌名、无孤立终点；
6. 不做“关键词禁‘或’”门禁：并列嫌疑可保留，靠 `blocked_on` 的结构字段要求判别动作；`concluded` 只是不允许再挂判别挂起字段。

## 5. 迁移说明

- 新树/改树直接写 v2；存量 76 张 v1 树已完成批量迁移（77/77 均为 v2），批量工具见 `scripts/migrate_unknown_trees_v2.py`。
- 改终点会影响 `tests/unknown_paths.jsonl` 的路径与期望等级（v2 `blocked_on` 沿用 `teardown` 兼容口径）；改完重跑 `python scripts/eval.py`。
- 长轴液下泵样板：24 个终点中 `concluded` 9、`safety_stop` 1、`blocked_on` 14；原 `o_need_observation` 终点已拆为问题节点 `q_basic_observe` + `o_observe_blocked` 挂起合同。
- 2027-01-02 入口兜底统一：其余 71 棵树照长轴液下泵样板新增 `q_basic_observe` 安全观察网关（`scripts/migrate_unknown_observe_gateway.py`）。入口“说不清/其他现象”不再直连 `blocked_on`，而是复用原入口现象分类作为安全观察选项；只有“现场没人能实际观察”选 `no_idea` 才落原挂起终点。1 棵已有网关、5 棵入口无模糊兜底不动；终点集合与 kind 不变（1803 个，`blocked_on` 仍 656），路径 5445→9241；60 条兜底种子改为走网关，新增 6 条经网关分支种子；报告见 `docs/audits/unknown-tree-observe-gateway-2027-01-02.md`。
- 分析仪类树：14 棵原依赖 `fault-code-crosscheck` 的树补齐标液校准前后对比、取样流量/浸没、电极与参比检查、清洗后复查、供电/显示/接线检查等物理判别；其余短分析仪树也至少挂 2 条上述物理试验，不再只做信息不足观察。
- 2027-01-02 已完成全部 77 张树迁移：`concluded` 1125 / `safety_stop` 22 / `blocked_on` 656 / 违规 0。

## 6. CI 冻结基线与统计

- `references/unknown-legacy-baseline.json` 为存量冻结基线；迁移完成后 `trees` 已清空，任何新增 v1 `suspected/teardown` 都会被拦。
- `python scripts/unknown_diagnose.py --check` 对 v1 树检查：出现基线外的新无判别挂起即失败；当前 77 张树均为 v2，新增/修改树直接按 v2 校验。
- `docs/STATUS.md` 的“未知树终点收口”一节公开四类占比：`concluded`、`safety_stop`、`blocked_on`、`违规（存量无判别）`，由 `python scripts/stats.py --write` 生成。
- 最差 10 棵树清单由 `python scripts/unknown_audit.py --write` 生成到 `docs/audits/unknown-tree-endpoints-2027-01-02.md`；违规终点才进迁移队列，`blocked_on` 带合同不计违规。
- 2027-01-02 机械收口：给 90 条共享试验登记 `applies_to_categories` 并接入两条校验；全库扫描出的 14 棵树 / 23 个错配终点已按规则改挂适用试验（`sample-path-check` 误挂非分析仪、`manual-barring` 误挂拍门/闸门/分析仪擦拭器等）。至此未知型号树子系统封版：schema、试验注册表（含适用大类门禁）、现场可行性复核、安全修正四层齐备；后续只接受现场真实记录回来后的数据校准，不再新增 schema/注册表/cascade 能力。
