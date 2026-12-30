# 案例：爱尔兰 Boolavogue 水厂 VISADES T130 UV 系统受铁锰污染结垢导致停运（跨品牌、低置信弱旁证）

- 报告名称：Site Visit Report — Boolavogue Housing — Irish Water（Site Visit Reference No. SV20490；File/Action Reference DW2020/70）
- 发布机构/作者：Environmental Protection Agency（EPA，爱尔兰环境保护署）；报告撰写人 Daryl Gunning（EPA Inspector）；批准人 Aoife Loughnane（Drinking Water Team Leader）
- 日期：现场检查 2020-08-27；报告签发 2020-09-09
- 来源：爱尔兰 EPA 官网公开 PDF，https://www.epa.ie/publications/compliance--enforcement/drinking-water/audit-reports/wexford/Boolavogue-water-treatment-plant-audit-27.08.20.pdf
- 摘录日期：2026-12-30
- 来源性质：政府饮用水监管机构公开现场审核报告（官方公开档案）；建议 provenance 按 `official_public` 登记。
- 对象：爱尔兰韦克斯福德郡 Boolavogue Housing 公共供水厂（Boolavogue WTP；原水来自泉水井，处理量约 14–20 m³/d，服务人口 42 人）；UV 消毒系统为 `VISADES T130`（2 台反应器），2019 年 5 月安装调试；原水含铁、锰。
- 故障现象：2019 年 8 月至 2020 年 1 月 UV 系统未运行；2020 年 8 月又两次（05/08/20 约 18:30、25/08/20 18:00）自动停机；现场审核时 UV 系统以 UVI 报警运行，报警设置为 low alarm 34.6 W/m²、shutdown low 29.6 W/m²（审核时 UV 剂量 819 J/m²、UVI 60.6 W/m²，验证范围 34.7–150 W/m²）。
- 原因/检查：原水中铁、锰颗粒未被 5 µm 滤芯完全截留，包覆在 UV 石英套管和 UV 传感器表面（iron and manganese fouling/coating the UV sleeves and sensors），导致 UV 强度下降并触发 UV 系统自动停机；2019 年 8 月至 2020 年 1 月期间因未及时上报，4 户（约 10 人）饮用水未充分消毒。
- 处置：2020-01-16 承包商维修保养 UV 系统并加装 5 µm 滤芯（原文日期 16/01/20）；2020-08-11 维修后 UV1 于 18:00 恢复；2020-08-18 恢复 UV1/UV2 自动切换；2020-08-26 维修并更换 5 µm 滤芯，14:30 恢复运行；EPA 建议 Irish Water 制定永久方案防止 UV 套管和传感器过度结垢。
- 结果：修复后恢复运行，但加装 5 µm 滤芯并每月更换后仍反复因铁锰结垢停机；报告未给出最终永久解决方案，仅要求制定永久方案并确保在验证范围内运行。
- **挂载建议**：只作跨品牌、低置信弱旁证，建议挂：
  - `12.7-r11`（`Alarm: UV zu gering`，UV 强度/剂量过低）：原文明确“fouling of the UV sleeves and sensors with iron and manganese resulted in the UV system shutting down”“Iron and manganese particles that are not captured by the 5 micron cartridge filter are coating the UV sleeves and sensors, causing the UV system to automatically shutdown periodically”，直接支持“石英套管/UV 传感器表面结垢污染 → UV 强度下降 → UV 系统自动停机（UV 强度低报警/停机）”的因果与清洗方向；对应手册原因 `Die Quarzrohre sind verschmutzt` 与处置 `UV-Sensor reinigen`、`Quarzrohre reinigen`。
- **不建议挂载**：
  - `12.7-r13`/`12.7-r14`（UVT 过低/警告）：原文是石英套管和传感器外表面被铁锰包覆，不是水体 UV 透光率 UVT 低于设计值，不能把套管结垢写成 UVT 低报警，不硬挂。
  - `12.7-r18`（擦拭系统故障）：报告未写该系统带擦拭机构、擦拭器卡阻或未开启；只说定期维修清洗，不硬挂。
  - `12.7-r10`（灯管故障）：报告未写灯管损坏/熄灭，不挂。
  - `12.7-r7`/`12.7-r9`（流量过低/过高）、`12.7-r4`（反应器过温）等：报告未涉及，不挂。
- **边界**：设备品牌为 `VISADES T130`，与 WEDECO Spektron 不同品牌、不同型号；仅按“UV 石英套管/传感器结垢 → 强度下降 → 停机”通用机理作低置信弱旁证，不计型号级覆盖、不套数值。原文的 UVI 设定值（34.6/29.6 W/m²）、剂量 819 J/m²、验证范围 34.7–150 W/m²、5 µm 滤芯、14–20 m³/d 等均为该厂该型号专属数据，不得写成 Spektron 的阈值或选型参数；原文也未写具体 UV 强度报警/停机延时，不补写。

## 原文摘录（EPA 官网 PDF）

> Ultraviolet (UV) disinfection was installed at the Boolavogue water treatment plant (WTP) in May 2019. From August 2019 to January 2020, the UV system was not in operation because fouling of the UV sleeves and sensors with iron and manganese resulted in the UV system shutting down.

> The UV system also shut down on two occasions in August 2020, as a result of iron and manganese fouling.

> Investigations determined that iron and manganese present in the raw water were fouling the UV sleeves and sensors, resulting in UV system shutdown. Contractors repaired and serviced the UV system on 16/01/20. A 5 micron cartridge filter was also installed on this date to remove iron and manganese from the raw water prior to UV disinfection.

> Despite the cartridge filter being replaced once a month since installation, the UV system shut down again at approximately 18:30 on 05/08/20 due to iron and manganese fouling the UV sleeves and sensors.

> At 18:00 on 25/08/20, the UV system shut down for a third time, as a result of iron and manganese fouling of the UV sleeves and sensors. Contractors repaired the UV system on the 26/08/20 and Wexford County Council replaced the 5 micron cartridge filter. The UV system was operational again by 14:30 on 26/08/20.

> A "VISADES T130" (2 reactors) UV disinfection system was installed and commissioned at the Boolavogue WTP in May 2019.

> 5. The UV system is alarmed for UVI as follows: (1) alarm low: 34.6 W/m2 and (2) shutdown low: 29.6 W/m2. The WTP will shut down when the "shutdown low" alarm is triggered.

> 7. Iron and manganese particles that are not captured by the 5 micron cartridge filter are coating the UV sleeves and sensors, causing the UV system to automatically shutdown periodically.

> Irish Water should identify and implement a permanent solution to prevent excessive fouling of the UV sleeves and sensors, in order to ensure the Boolavogue Housing Public Water Supply is adequately disinfected at all times.

## 使用边界（非原文）

- 本案例是饮用水监管审核报告，核心是铁锰结垢导致 UV 停机的重复事件与整改建议，不是 UV 设备厂家维修手册；原文没有写设备内部报警名称、故障代码、灯管数量或清洗操作步骤。
- 只借“原水铁锰在石英套管与传感器表面结垢 → UV 强度下降 → 停机；检修/清洗并加装过滤后恢复”的机理方向，对应手册的 `UV zu gering` 原因与清洗处置；不把 5 µm 滤芯、UVI 报警值、消毒剂量或停机时长当作 Spektron 的参数/阈值。
- 跨品牌、无型号级对应；不计型号级覆盖，不套数值，不新增原因。