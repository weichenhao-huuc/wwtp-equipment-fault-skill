# 案例：澳大利亚 Parkes 污水处理厂 Trojan UV3000 灯管失效、镇流器故障与石英套管结垢（跨品牌、低置信弱旁证）

- 标题：Central West NSW Council Ensures Reliable UV Disinfection at Wastewater Treatment Plant
- 发布/服务单位：UV Guard（澳大利亚 UV 消毒设备服务商；页面未署具体作者姓名，发布年份未标，文中服务时间为 2022 年中至 2022 年 9 月）
- 来源：UV Guard 官网案例页，https://uvguard.com/case-studies/central-west-nsw-council-ensures-reliable-uv-disinfection-at-wastewater-treatment-plant/
- 摘录日期：2026-12-30
- 来源性质：服务商官方案例文章（非期刊、非政府报告；服务商自行发布）；建议 provenance 按 `manufacturer_article` 登记。
- 对象：澳大利亚新南威尔士州中部西部议会（Central West NSW Council）辖下污水处理厂（UV Guard 页面后文又称 Parkes Shire Council 持续服务对象）；原文只写 Central West NSW Council WWTP，未写具体厂名与处理规模；UV 系统为 **Trojan UV3000**（明渠式），现场同时另有 Xylem TAK55 系统。
- 故障现象：2022 年中该厂 Trojan UV3000 出现性能下降与频繁报警：两个渠排（two banks）共有 64 支灯管中多支灯管熄灭/失效（multiple lamps were out），部分模块 UVi 读数偏低或无读数，机械擦拭系统故障报警；拆下的模块中石英套管严重结垢并局部破损，灯管引线受损，至少 1 台镇流器故障；灯管运行时间已超过建议小时数。
- 原因/检查：灯管失效/寿命超期、镇流器故障、灯管引线损伤 → 灯管不亮与 UVi 低/无读数；石英套管严重结垢/破损 + 机械擦拭系统故障 → UV 输出下降；维修商拆检模块后确认上述损坏。
- 处置：2022 年 9 月进行完整维修：更换两个渠排共 64 支 UV 灯管；更换 O 形圈、清洗石英套管并更换严重结垢或破损的石英套管；翻修并补充擦拭接触系统（wiper contact system）；重新连接/更换受损灯管引线；识别并更换故障镇流器；将移出渠的模块复位；用模拟流量与 UVT 验证系统性能；对现场操作人员进行维护培训。
- 结果：UV Guard 称恢复 Trojan UV3000 可靠运行并恢复全部 UV 消毒性能，减少非计划停机；后续持续提供年度灯管更换、石英套管维护、擦拭套件更换及镇流器等电气翻修。原文未给出修复前后 UVi、出水大肠菌群或具体停机时长。
- **挂载建议**：只作跨品牌、低置信弱旁证，建议挂：
  - `12.7-r10`（`Alarm: Fehler Strahler`，UV 灯管故障）：原文明确 `Multiple lamps were out across two banks`、`at least one ballast had failed`、`Replaced 64 UV lamps`、`Identified and replaced faulty ballasts`，直接支持“灯管损坏/熄灭 + 镇流器故障 → 更换灯管/镇流器”的机理与处置方向；对应手册原因 `Strahler defekt`、`EVG-Platine defekt`。
  - `12.7-r11`（`Alarm: UV zu gering`）：原文明确 `UVi readings were low or absent on some modules`、`quartz sleeves showed heavy fouling and breakage in places`，直接支持“灯管失效 + 石英套管结垢/破损 → UV 强度读数低/无 → 清洗/更换石英套管与灯管后恢复”的机理；对应手册原因 `Ein oder mehrere UV-Strahler sind ausgefallen`、`Die Quarzrohre sind verschmutzt`。
  - `12.7-r12`（`Warnung: UV zu gering`）：同上，低 UVi 读数可作 UV 强度低警告/报警的弱旁证，但不能证明现场控制器具体触发的是 Warnung 还是 Alarm；作弱旁证。
  - `12.7-r16`（`Warnung: Strhl.-Nutzungsdauer abgelaufen`，灯管使用寿命到期）：原文明确 `Lamp runtime had exceeded recommended hours`，直接支持“灯管运行时间超过建议寿命 → 更换灯管”的机理与处置方向。
- **不建议挂载**：
  - `12.7-r18`（`Warnung: Wischerfehler`）：原文只写 `the mechanical wiper system was faulting`、`Refurbished and refilled the wiper contact system`，未说明是擦拭器卡阻（blocked）还是擦拭系统未开启（not switched on），也未写具体擦拭故障代码；机制接近但原因不逐字对应手册两条原因，建议只作边界/旁证，不硬挂该 cause_key。
  - `12.7-r13`/`12.7-r14`（UVT 报警/警告）：原文只写用模拟 UVT 验证性能，未写现场 UVT 低报警，不挂。
  - `12.7-r7`/`12.7-r8`/`12.7-r9`（流量报警）：原文未写流量报警，不挂。
  - `12.7-r19`–`12.7-r23`（通信/信号故障）、`12.7-r2`–`12.7-r4`（过温）：原文未涉及，不挂。
- **边界**：设备为 Trojan UV3000（明渠式），与 WEDECO Spektron（闭式管道饮用水 UV）品牌不同、结构不同（明渠模块 vs 闭式管道反应器）；仅按 UV 灯管/镇流器/石英套管结垢的通用机理作低置信弱旁证，不计型号级覆盖、不套数值。原文的 64 支灯管、2 个渠排、维护周期、2022 年服务时间、修复效果描述均为该厂 Trojan 系统数据，不得写成 Spektron 的参数或保证；服务商案例存在商业宣传属性，按低置信保守处理。

## 原文摘录（UV Guard 官网案例页）

> A Central West NSW Council operates a wastewater treatment plant (WWTP) that utilises UV disinfection as a critical stage in its treatment process. In mid-2022, the Council identified performance issues with its existing UV system ‒ a Trojan UV3000 ‒ including multiple failed lamps, sensor alarms, and wiper system faults.

> By mid-2022, the Council’s Trojan UV3000 at the WWTP was experiencing declining performance and frequent alarms. Multiple lamps were out across two banks, UVi readings were low or absent on some modules, and the mechanical wiper system was faulting. Several modules had been removed from the channel for troubleshooting, quartz sleeves showed heavy fouling and breakage in places, lamp leads were damaged, and at least one ballast had failed. Lamp runtime had exceeded recommended hours.

> Replaced 64 UV lamps

> Replaced O-rings and cleaned quartz sleeves; replaced severely fouled or damaged quartz

> Refurbished and refilled the wiper contact system

> Reconnected and replaced damaged lamp leads

> Identified and replaced faulty ballasts

> Reinstated modules removed from channel

> Simulated flow and UVT to verify system performance

> Through comprehensive servicing and ongoing support, UV Guard restored the UV3000 system to reliable operating condition and improved long-term plant resilience.

> Recovery of full UV disinfection performance

## 使用边界（非原文）

- 本案例是服务商自述的维修案例，非独立第三方调查；原文未给出具体污水厂名（只到 Central West NSW Council / Parkes Shire Council 层级）、处理规模、设备年份、灯管型号、修复前后 UVi 或出水微生物指标。
- 只借“灯管失效/寿命超期、镇流器故障、石英套管结垢/破损 → UVi 低/无读数与性能下降；更换灯管/镇流器、清洗或更换石英套管后恢复”的通用机理；不把 64 支灯管、2 个渠排、服务商后续维保安排当作 Spektron 的维修方案或周期。
- 跨品牌、跨结构（明渠 vs 闭式管道）；不计型号级覆盖，不套数值，不新增原因。