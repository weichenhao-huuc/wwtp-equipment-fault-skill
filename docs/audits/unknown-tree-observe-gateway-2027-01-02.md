# 未知树入口安全观察网关复核（2027-01-02）

## 问题

全库扫描 77 棵树：无“整棵零结论树”（每棵树均有 `concluded` 终点且可达），但 **77/77 都含 `blocked_on` 终点**（共 656 个，占 1803 个终点 36.4%）。其中 75 棵树入口 `q_symptom` 的“说不清/其他现象”选项直接指向 `blocked_on` 兜底终点：用户第一问就会挂起，外观上等同于“走到头没有结论”。全库带“信息不足/观察不足/尚不明确”字样的挂起终点 77 个；仅靠 `visual-basic`/`fault-code-crosscheck` 的弱判别终点 104 个。

## 判断

- 不是 schema 违规：656 个 `blocked_on` 均有 `who/what/discriminators` 与至少 2 条结果分支，违规数 0；其中 168 个标题属“拆检/未确认/待查”，77 个属“信息不足/观察不足”，是未知型号无手册、必须现场试验/测量/拆检时的合法停顿。
- 但入口“说不清”直接挂起是可修的交互缺陷：观察类判别本来就该先做安全观察，不应把“还没观察”当终点。
- 不能通过编造结论清零 `blocked_on`；只能把入口模糊兜底改成可继续回答的观察问题节点，并保留“现场无人能观察”时的挂起合同。

## 改法（纯数据迁移，不动 schema/登记表/知识条目）

照 `long-shaft-pump.yaml` 的 `q_basic_observe` 样板，运行 `scripts/migrate_unknown_observe_gateway.py --write`：

1. 对 71 棵入口存在“说不清/其他现象”模糊兜底（`unclear`，或 `other` 且文本含“说不清/无法分类/信息不足”）的树，新增 `q_basic_observe` 节点；
2. 网关的选项复用原入口的非模糊现象分类（题述按大类区分普通设备/分析仪的安全观察提示），另加 `no_idea`：“现场没人能实际观察，或观察后仍无法确认现象”；
3. 原入口模糊兜底选项由 `result: <blocked_on>` 改为 `next: q_basic_observe`；`no_idea` 落到同一挂起终点，终点内容不动；
4. 1 棵已有网关（`long-shaft-pump`）、5 棵入口无模糊兜底（`conductivity-analyzer`、`double-suction-pump`、`ph-orp-analyzer`、`submersible-sewage-pump`、`turbidity-analyzer`）不改。

## 结果

- 71 棵树新增 71 个 `q_basic_observe` 节点；**终点总数和 kind 完全不变**：77 棵 / 1803 终点，`concluded` 1125、`safety_stop` 22、`blocked_on` 656、违规 0。不新增原因、不新增试验、不套数值、不造结论。
- 根→终点路径 5445 → **9241**（网关复用入口选项后枚举路径增加，非新知识）；跳答事实种子 41074 → **69759**。
- `tests/unknown_paths.jsonl`：60 条入口兜底种子改为 `[原选项, "no_idea"]`，仍断言原挂起终点；新增 6 条经网关进入具体现象分支的种子（`up1262`–`up1267`，覆盖格栅机、氨氮分析仪、余氯分析仪、潜没搅拌机、臭氧发生器、板框压滤机，均到 `concluded`）；总数 1272 → 1278。
- 校验：
  - `python scripts/unknown_diagnose.py --check`：77/77 通过
  - `python scripts/unknown_diagnose.py --check-paths`：77 类型 / 9241 路径 / 1803 终点通过
  - `python scripts/unknown_diagnose.py --check-facts`：9241 路径 / 69759 组事实种子通过
  - `python scripts/registry_tests.py --check`：90 条试验通过
  - `python scripts/validate.py`：1287/1287 通过（目录/来源分层/连锁层通过）
  - `python scripts/stats.py --check`：一致
  - `python scripts/eval.py`：9768/9768 通过（含后来新增的 Grundfos CR 案例路径用例）

## 边界与后续

- **没有消除 `blocked_on`**：现场确实无人观察、需要仪表测量或拆检的终点仍然挂起，这符合“不假确诊”的约束；本轮只消除了“第一问说不清就挂起”的假死胡同，让安全观察先发生。
- 104 个仅靠 `visual-basic`/`fault-code-crosscheck` 的弱判别终点不在本轮改动范围，继续等寒假现场真实记录/厂家手册校准；不改试验注册表，不扩 schema，不追加新能力。
- 复扫“入口模糊兜底直连 `blocked_on`”：71 棵已清零；剩余为 5 棵本来无此分支 + 1 棵已有网关。
