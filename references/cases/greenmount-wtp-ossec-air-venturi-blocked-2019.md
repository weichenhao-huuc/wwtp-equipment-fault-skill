# 案例：爱尔兰 Greenmount WTP 现场电解次氯酸钠（OSEC）空气文丘里管堵塞、进气受限导致消毒中断（跨品牌、跨结构、低置信弱旁证）

- 编制/发布：爱尔兰环境保护署（Environmental Protection Agency, EPA Ireland），Office of Environmental Enforcement；审核人 Ruth Barrington、Daryl Gunning。
- 标题：`Drinking Water Audit Report`（Greenmount Water Treatment Plant，County Louth）
- 文件信息：审核日期 `11/07/2019`；报告签发 `25/07/2019`；文件号 `DW2019/122`；Scheme Code `2100PUB1002`；共 5 页（审计报告）。
- 来源性质：**regulator_audit_report**（饮用水监管机构公开审计报告，非厂商宣传、非同行评议；含现场访谈与记录核查）。
- 原文：https://www.epa.ie/publications/compliance--enforcement/drinking-water/audit-reports/louth/Audit-report-Greenmount-11.07.19.pdf
- 摘录日期：2026-12-30
- 对象：爱尔兰 Co. Louth 的 Greenmount Water Treatment Plant（Greenmount WTP，服务约 4,800 人）；消毒为**现场电解次氯酸钠（OSEC）**主用 + 成品次氯酸钠投加备用；主/备切换需人工操作，无自动切换或基于消毒不足的自动停厂。原报告未写 OSEC 品牌/型号/系列。
- 故障/现象：2019 年 6 月发生 3 次独立消毒失败（6 月 1 日、24 日、27 日；7 月 2 日上报）。每次 OSEC 停机后，出厂水余氯不足，未充分消毒的水进入管网；事件由 SCADA 数据复核发现。2019 年 6 月 27 日这次为空气文丘里管堵塞、气流受限，导致 OSEC 单元失效。
- 原因/检查：报告在审计时已确定 3 次事件的原因：6 月 1 日为 OSEC 盐水泵供水管线压降；6 月 24 日为氢气排放气流问题（hydrogen vent gas flow）；6 月 27 日为 OSEC 单元空气文丘里管（air venturi pipe）堵塞且流量降低。本案例只纳入 6 月 27 日这次（有明确原因、处置和结果）；另两次无对应完整处置结果，见“不建议挂载”。
- 处置：2019 年 6 月 28 日 OSEC 承包商到现场处理文丘里管内的空气受限（air restriction）；审计时查阅的服务报告显示，本次处理后**气流恢复**；空气文丘里管随后改为**每月维护**（此前为每 6 个月维护一次），以保持所需流量。报告另建议继续对 OSEC 单元做月度维护，保持空气和水流无堵塞并在要求范围内；并评估氢气排放口布置，减少风向对排放的影响。
- 结果：6 月 28 日维修后气流恢复（依据服务报告）；空气文丘里管维护频次由 6 个月提高到 1 个月。报告未给维修前后文丘里管流量数值、OSEC 产氯量或余氯恢复时间；不得把“气流恢复”写成产氯量/余氯已量化恢复。
- **挂载建议**（仅跨品牌、跨结构、低置信弱旁证）：
  - `13-r40`（`通风管道内堵塞` → `检查并移除堵塞物`）：原文明确“blockage and reduced flow in the air venturi pipe in the OSEC unit”，6 月 28 日承包商“fix the air restriction in the venturi pipe”，服务报告表明“air flow was restored”，并将文丘里管维护由 6 个月改为每月。低置信支持“空气通路堵塞/受限 → 气流降低 → 电解次氯酸钠系统失效 → 清除堵塞/恢复气流并缩短维护周期”的定性机理与处置方向。**不借**其 OSEC 空气文丘里管结构当作 EASYCHLORGEN 的离心通风机+通风管道；不把“空气文丘里管”改写成“氢气排放管”或“鼓风机”；不套其每月维护周期、未给流量阈值；不能证明 EASYCHLORGEN `13-r40` 的“检查并移除堵塞物”已在该厂逐字复现（实际处置为承包商清理空气受限，原文未写具体清理工具/方法）。
- **不建议挂载**：
  - `13-r24`（`通风设备堵塞`）：报告 6 月 24 日只写“problems with hydrogen vent gas flow”，没有明确为堵塞，也没有该次的根因核查与处置结果；报告反而建议评估排放口风向影响，不能当作“通风设备堵塞→清洁”的案例，不挂。
  - `13-r35`（`水压低`）：6 月 1 日写“pressure drop in the water line to the brine pump”，但未写处置措施和恢复结果，四要素不完整，不挂。
  - `13-r41`（`鼓风机故障`）：原文故障在空气文丘里管堵塞，不是鼓风机本体故障，也无鼓风机检查/更换记录，不挂。
  - `13-r42`（`空气流量传感器故障`）/`13-r43`（`导线断线/接头松动`）：原文未写空气流量传感器或线路检查/更换，不挂。
  - `13-r23`（`管道破裂或损坏`）：原文为堵塞/受限，不是管道破裂或损坏，不挂。
  - 其余 `13-r1`–`13-r22`、`13-r25`–`13-r39`：原文未涉及，不挂。
- **边界**：Greenmount 的 OSEC 为现场电解次氯酸钠成套系统，但原文未写品牌/型号，且“空气文丘里管”结构不等同于 Lutz-Jesco EASYCHLORGEN 的离心通风机+通风管道+空气流量传感器；只作跨品牌、跨结构 L2 低置信弱旁证，不计型号级覆盖，不套数值/维护周期，不新增原因。报告同时暴露的是“人工切换备用、无自动切换/停厂”的管理系统问题，不能写进 EASYCHLORGEN 的 `13-r40` 原因或处置。

## 原文摘录（EPA Ireland, Drinking Water Audit Report, 25/07/2019）

### 第 1–2 页：三次消毒失败与根因

> There were three separate disinfection failures at Greenmount Water Treatment Plant in June 2019.

> By the time of the audit, the dates and root cause of each of the failures had been defined as 1st June, failure caused by pressure drop in the water line to the brine pump at the OSEC system, 24th June, caused by problems with hydrogen vent gas flow and 27th June, caused by blockage and reduced flow in the air venturi pipe in the OSEC unit. In each of these cases, undisinfected water left the plant following the failure of the OSEC unit.

### 第 4 页：6 月 27 日事件处置与结果

> The OSEC unit contractor visited the site on 28/06/2019 to fix the air restriction in the venturi pipe. The service report examined during the audit indicated that air flow was restored following this visit. The air venturi will now be serviced monthly (previously a six month service programme was in place) to maintain the required flow rates.

### 第 4 页：建议

> Irish Water should continue the planned monthly maintenance checks on the OSEC unit to maintain the air and water flows free of blockages and within the required ranges. The hydrogen gas vent alignment should also be assessed for the feasibility of installing a vent which is not impacted by wind direction, to minimise OSEC outages.

## 使用边界（非原文）

- 本案例只借“空气通路堵塞/受限 → 气流降低 → OSEC 失效 → 清理空气受限、恢复气流并提高维护频次”的定性方向，挂 `13-r40` 低置信；不把 OSEC 空气文丘里管等同于 EASYCHLORGEN 通风管道/鼓风机，不把“air flow restored”写成产氯量或余氯恢复，不把每月维护写成 EASYCHLORGEN 的要求。
- 6 月 24 日氢气排放气流问题、6 月 1 日盐水泵供水管线压降均无完整处置结果，只在 C3 边界提及，不挂 `13-r24`/`13-r35`。
- 原文未写 OSEC 品牌/型号、空气流量数值、文丘里管型号或清理方法；只作跨品牌、跨结构 L2 低置信旁证，不计型号级覆盖，不套数值，不新增原因。