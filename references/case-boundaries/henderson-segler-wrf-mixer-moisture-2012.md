# 案例：美国 Henderson Kurt R. Segler 污水厂 23 台 12 hp 潜水搅拌器轴封/电缆入口进水→反复短路、电机绕组进水，改用 KSB Amamix（行业媒体案例，原故障机无品牌型号跨品牌弱旁证）

- 作者：Charli K. Matthews Carruth（Empowering Pumps & Equipment）
- 标题：Mixing Wastewater into Cash – Mixer Replacement Project
- 来源：Empowering Pumps & Equipment 行业媒体，页面标注 January 12, 2012
- 原文：https://empoweringpumps.com/mixing-wastewater-into-cash-mixer-replacement-project/
- 摘录日期：2026-12-29
- 来源性质：行业媒体客户改造案例（KSB Amamix 替换导向；非同行评议论文、非采购公告）
- 对象：美国内华达州 Henderson 市 Kurt R. Segler Water Reclamation Facility（WRF，原文处理能力由约 21 mgd 扩建至 32 mgd，服务 27 万居民）。2008 年扩建后在 West/East Complex 的 BNR cells 安装 23 台 **12 hp、480 V 潜水搅拌器**；**原文未写原故障搅拌器品牌/型号**。改造试用/替换机为 **KSB Amamix C4138/48 UDC（6 hp）**，不是 Amaprop。
- 故障现象：扩建完成后约第一年内（仍在质保期）开始出现问题；`The mixers continued to short out, for no apparent reason.` 之后约 2.5–3 年反复送本地维修商处理、并与制造商排查安装和维护，问题未解决；单台维修费 3,000–4,000 美元。
- 检查/原因（原文）：`As far as the team at Kurt R. Segler WRF could tell, the problem seemed to be that on some units water was somehow breaching the mixer shaft seals; while on others it was wicking its way down the electrical connection and into the motor windings.` 即部分机轴封被水突破，部分机水沿电缆连接/入口向下渗入电机绕组。**原文未写泄漏监控继电器/传感器动作，也未写电机腔泄漏探头、机械密封泄漏监控或绕组温度保护动作。**
- 处置/结果：联系姐妹厂 Clark County Water Reclamation（同样 moisture 问题、已改用 KSB Amamix）；先买 1 台 Amamix 试用，后购 16 台，最终替换全部 23 台；原文称替换后无 moisture 问题、无 mixer failure，并报告节能和药剂节省约 180,000 美元/年（该厂数据，不套用）。
- 与 Amaprop 的关系：原故障机品牌/型号/结构均未写；替换机为 KSB Amamix（同厂家不同系列，Amamix 无齿轮箱、电机直联；Amaprop 带齿轮箱），**不是 Amaprop，也不构成同型号/同系列案例**；仅作“轴封/机械密封进水、电缆入口进水至电机绕组”的跨品牌弱旁证，不计型号级覆盖。

## 对应 KSB Amaprop 手册原因（建议挂载）

- **8-r12 `Motor has been tripped by leakage monitor.`**（no-flow c4，仅 A 不出流）：原文明确部分机 `water was ... wicking its way down the electrical connection and into the motor windings`（水经电缆入口进入电机绕组，属电机进水/电机泄漏机理）；可作 8-r12 的跨品牌极弱旁证。**限定**：原文只写进水→短路/送修，未写泄漏监控动作或跳闸；挂载时只能表述为“电机进水（水进入电机绕组）”，不得写成“泄漏监控已动作”。
- **8-r13 `Mechanical seal monitor has tripped.`**（no-flow c5，仅 A 不出流）：原文明确部分机 `water was somehow breaching the mixer shaft seals`（轴封/机械密封被水突破，属机械密封泄漏/失效机理）；可作 8-r13 的跨品牌极弱旁证。**限定**：原文未写机械密封泄漏监控/传感器动作，只写轴封被水突破；不得写成“机械密封监控跳闸”。
- 不挂 8-r7 `Motor winding or power cable are defective.`：原文的 `short out` 是水经轴封/电缆入口进入电机后的后果，未写原发绕组 defect 或动力电缆 defect；不能把“绕组进水短路”改写成“绕组本身损坏”。
- 不挂 8-r1/8-r2/8-r3/8-r4/8-r5/8-r6/8-r8/8-r9/8-r10/8-r11：原文未写安装位置不利、叶轮被固体覆盖/介质密度过高、叶轮损坏、转向错误、供电电压错误、失电、轴承损坏、星三角仅星形运行、液位过低或绕组温度监控动作；亦未写振动、噪声、电流/功率实测。

## 使用边界

- **行业媒体 + 厂商替换导向**：文章以 KSB Amamix 替换效果为主线，原故障机品牌/型号/投运年限未写；只能作机理级跨品牌弱旁证，**不计型号级覆盖**。
- **不套数值**：23 台、12 hp、480 V、6 hp、21→32 mgd、27 万人口、2.5–3 年、3,000–4,000 美元/台、180,000 美元/年等均为该厂数据，不得写入 Amaprop 条目阈值/配置/判据。
- **跨系列**：改造机 KSB Amamix C4138/48 UDC 属 Amamix 系列（无齿轮箱、直联），不是 Amaprop（带齿轮箱、ECB 轴流叶轮）；不得把替换机型号或密封结构写成 Amaprop 结构。
- **不写成监控动作**：原文没有泄漏传感器、泄漏继电器、机械密封监控、热敏电阻动作的表述；8-r12/8-r13 只按“水进电机绕组/轴封被水突破”的机理弱挂。
- **不新增原因**：`mixers continued to short out`、电缆入口进水、轴封进水均只作现有 8-r12/8-r13 的旁证，不另立 cause_key。

## 原文摘录

> The moisture problem that the Kurt R. Segler Water Reclamation Facility (WRF) experienced is not unusual in submersible mixers. Water can breach the mechanical seals in the mixers. Or, it can wick through the cable-entry system — a common problem when the mixer’s sharp blade and whip-like cable come in contact and form a point of entry for moisture.

> Repair costs were the last thing that the city of Henderson needed. It was 2008, and Nevada’s second-largest city had just completed an upgrade and expansion project at the award-winning Kurt R. Segler WRF. The plant was ready to serve the city’s 270,000 plus residents — and then the new submersible mixers began to fail.

> At a repair cost of $3,000 to $4,000 per mixer, the failures soon became a major issue.

> Twenty-three of these 12-horse-power (hp), 480-Volt mixers were installed throughout the BNR cells in both complexes.

> Howard Analla, treatment process manager for Kurt R. Segler WRF, explains that the trouble started within the first year. “We were still in the warranty period when we started experiencing problems,” he says. Unfortunately, the problems only increased as time went on. The mixers continued to short out, for no apparent reason.

> Adrian Edwards, wastewater operations manager for the plant, recalls: “It was probably a good two-and-a-half or three years of sending the mixers out to a local repair company, dealing with the manufacturer to try and find out what the cause of the problem was. They made a few trips out here to look at the installation and look at our maintenance practices — but nothing much materialized.”

> As far as the team at Kurt R. Segler WRF could tell, the problem seemed to be that on some units water was somehow breaching the mixer shaft seals; while on others it was wicking its way down the electrical connection and into the motor windings.

> The answer? Yes, the county’s mixers had suffered from the same moisture problem as the one at Kurt R. Segler WRF. The solution had been to switch to a different mixer: the Amamix submersible mixer manufactured by KSB.

> In conjunction with the plant and Quadna, KSB ran the numbers — the plant’s basic dimensions and the total suspended solids (TSS) estimates — and suggested the 6-HP Amamix C4138/48 UDC mixer.

> “Once we figured out that the reliability was there, we were able to buy 16 new mixers. ...”

> When all 23 mixers were finally replaced, the costs dropped even further — to $84,630 per year.
