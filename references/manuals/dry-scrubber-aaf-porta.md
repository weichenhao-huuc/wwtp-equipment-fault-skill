# AAF SAAF PORTA-Scrubber PS-200/PS-200NP/PS-500/PS-500NP 干式化学除臭装置安装、操作与维护手册摘录（英文原版）

- 文档：`SAAF PORTA-Scrubber PS-200/PS-200NP/PS-500/PS-500NP INSTALLATION, OPERATION, AND MAINTENANCE INSTRUCTIONS`
- 原厂/品牌：AAF International（AAF）；产品系列 SAAF PORTA-Scrubber
- 文档信息：文档号 `GPF-3-1208`；版次 `02/24`；英文；PDF 共 12 页（本摘录引用 PDF p1–p12，其中故障表在 PDF p11 的 6.0 节）
- 官方页面：https://www.aafintl.com/en/commercial/browse-products/commercial/gas-phase-standard-equipment/saaf-porta-scrubber
- 官方 PDF 直链（官网产品页所列）：`SAAF_Porta_Scrubber_IOM_GFP-3-120B.pdf`（AAF 官方产品页标注 IOM 文件 `GPF 3 120B`；本次网络未能取回该 120B 版 PDF 字节，实际核对的是 2024-02 的 `GPF-3-1208` 公开副本，来源见下）
- 公开副本：https://manuals.plus/aaf/porta-dry-gas-scrubber-manual ；故障表另经 https://www.manualslib.com/manual/1640933/Aaf-Saaf-Porta-Scrubber-Ps-200.html?page=11 第 11 页文本交叉核对
- 摘录日期：2026-12-30
- 来源性质：**third_party_copy**（AAF 官网产品页公开列出 `GPF-3-120B` 官方 PDF；本次实际读到的是 `GPF-3-1208 02/24` 的公开手册副本，不是原厂域名直连下载；版次差异列入 A3 疑点，待主审裁定是否接受或需用官网 120B 版复核）。
- 说明：本文件摘录项目引用的手册内容与第 6 章逐行故障表，非全文；quote 一律取公开副本英文原文，项目译文另列。第 6 章原文只有 `Problem` 与 `Cause` 两列，没有独立 `Checks/Remedy` 列；本文件保留原表结构，B 阶段处置只能按原因所指的检查/纠正动作和手册维护章节归纳，不编造原文没有的数值、部件号或专用工具。
- 覆盖边界：只收 **AAF SAAF PORTA-Scrubber PS-200、PS-200NP、PS-500、PS-500NP** 干式化学除臭装置本体及手册实际所列整机组成（HDPE 罐体/壳体、底部进气口与底座、化学介质床/介质装填、顶部出气口、内部滤网/支撑、滤材及固定件、检修盖/密封、选配压差表组件、带电型号 PS-200/PS-500 的集成风机/电机/叶轮/护罩和电气接线）；PS-200NP、PS-500NP 为无风机型号（manual 型号表标 `No blower`），其无风机相关条目不得套用。不并入生物除臭滤池/生物滴滤塔（现有 `bio-odor-control`）、湿式化学洗涤塔/循环水泵/加药系统、活性炭吸附箱、光催化/离子/UV/植物液/臭氧除臭设备、独立风管/烟囱/排气筒、独立控制柜/PLC、加药撬或现场基础；手册中的风管设计/弯头/基础/支撑条目属于安装与系统边界，B 阶段须裁定是否并入条目或仅保留为边界检查。
- 主源选择理由：AAF SAAF PORTA-Scrubber 具有具名厂家完整安装/操作/维护手册与 7 类故障现象、47 条逐条原因；覆盖干式化学介质床、滤材、罐体、带电型号集成风机/电机。Purafil ESD Vessel Scrubber Service Guide 与 Purafil DBS Service Guide 虽为原厂公开 PDF，但故障表仅 1–2 个症状、且需要与独立的 Gage Unit/Blower Assembly 服务指南联用，完整度不如本手册，故不选。需要注意：本手册第 6 章无独立处置列，这是本轮最大门槛疑点（见 A3）。

## 1. 用途、原理与成套组成（PDF p1、p3–p5）

- 封面型号原文（p1）：`PS-200`、`PS-200NP`、`PS-500`、`PS-500NP`
- 用途原文（p3）：`The AAF SAAF PORTA-Scrubber is a self-contained dry chemical scrubber designed to remove odors from the air stream.`
- 原理原文（p3，按公开副本）：`Contaminated air enters the scrubber through the openings at the bottom of the base assembly. It then passes through the chemical media bed where the odors are removed. The clean air exits through the top of the unit.`
- 结构组成（p3–p5，按手册）：HDPE 罐体/壳体；底部进气口；内部化学介质床；顶部出气口；可选压差表组件；带电型号配集成风机/电机/叶轮及护罩；NP 型号无风机。
- 过滤段（p5）：`The SAAF PORTA-Scrubber is available with optional particulate filters.` 可选 PolyKlean Blue 4 oz、PolyKlean 16 oz、PolyPleat 2 英寸、LPD 7 英寸等滤材；滤材与介质按现场空气条件选配，不能把某一选配当所有型号标配。
- 化学介质（p4、p5）：手册列 `SAAFCarb MA`、`SAAFOxidant`、`SAAFCarb M`、`SAAFBlend GP` 等；`1.3.1 Air Density` 说明介质选择需与现场空气密度/工况匹配。不把不同介质的寿命、去除率或装填量互相套用。

## 2. 主要参数与安全提示（PDF p1–p12，按手册实际所列）

- 风量：PS-200 / PS-200NP 为 200 CFM；PS-500 / PS-500NP 为 500 CFM（p1 型号表）。
- 进/出风口：`The inlet is 6" PVC and the outlet is 8" PVC.`（p3）；可选 8 英寸进气口按手册安装说明，不擅自改写。
- 最大压降：`The maximum pressure drop through the system is 3.0" w.g. or as specified.`（p3）。
- 滤材压差表（选配）：量程 0–5" w.g.；手册说明滤材脏堵时读数向 3.0" w.g. 升高；若有水不断从入口滤材滴下，压差表会持续读在约 2.5" w.g.，此时先排冷凝水，不把 2.5" 当正常滤材阻力（p4、p5）。
- 电机：PS-200 为 1/2 hp；PS-500 为 3.0 hp（p1 型号表）；NP 型号无风机/电机。
- 重量（p12）：PS-200 约 130 lb；PS-200NP 约 94 lb；PS-500 约 220 lb；PS-500NP 约 150 lb。
- 安全提示：手册使用 `CAUTION` 符号，并标明 `Do not operate without reading this manual`、`Read manual before operating`（p1–p3）。手册没有给出受限空间、介质 SDS/化学品防护、气体检测、LOTO 的具体条文或浓度/温度阈值；A 区不得自行编造，B 阶段应按项目规则补适用安全条文并把手册原文警示单列。涉及介质更换、风机/电机检修前必须按现场 LOTO 与受限空间规定执行。

## 3. 第 6 章故障表原文与逐行清单（PDF p11，6.0 Troubleshooting）

原文开头（p11）：

> `6.0 Troubleshooting`
> `Potential problems and causes listed are in no order of importance or priority. The causes are only a list of the most common items to check to correct a problem. If you find the cause of a problem, DO NOT assume it is the only cause of that problem. Different problems can have the same cause.`

原表为 `Problem` / `Cause` 两列，下方按 7 个故障现象分组逐条列出原因，共 47 条。原文没有独立的 `Checks/Remedy` 列；下表的“处置提示”是依据原因词义及手册安装/维护章节（3.x、4.0、5.x、7.x）归纳，供 B 阶段参考，不是原文逐字处置。

### 6.1 Odors and Smells（3 条）

| cause_key | 现象 | 原文 cause（逐字） | 处置提示（按手册对应章节归纳） |
|---|---|---|---|
| 6.1-r1 | Odors and Smells | `Chemical media is spent.` | 按 5.2–5.4 更换化学介质并处置废介质；换料后按 4.0 重新启动。 |
| 6.1-r2 | Odors and Smells | `Missing or damaged filters.` | 按 5.6.1 检查滤材，按 3.4–3.6 补装/更换并保证压紧、方向正确。 |
| 6.1-r3 | Odors and Smells | `Incorrect media installed.` | 按 1.3.1/3.7 核对介质选型并更换为设计所选介质；不混用不同厂家/介质。 |

### 6.2 Airflow (CFM) Too Low（11 条）

| cause_key | 现象 | 原文 cause（逐字） | 处置提示（按手册对应章节归纳） |
|---|---|---|---|
| 6.2-r1 | Airflow (CFM) Too Low | `Blower wheel turning in wrong direction.` | 仅带电型号：断电后检查并纠正风机叶轮转向（3.10/5.6.1）；NP 型号无风机，不适用。 |
| 6.2-r2 | Airflow (CFM) Too Low | `Actual system static pressure is higher than expected.` | 检查滤材、介质床、风管/阀件等系统阻力，排除异常堵塞或旁通；不把现场静压当通用阈值。 |
| 6.2-r3 | Airflow (CFM) Too Low | `Motor speed (RPM) too low.` | 仅带电型号：按 3.10 检查供电电压/接线与电机转速，必要时维修/更换电机；不套具体 RPM。 |
| 6.2-r4 | Airflow (CFM) Too Low | `Dampers or valves not adjusted properly.` | 按 3.8/4.0 检查并调整风阀/阀门开度；NP 型号无风机，仍应检查系统风阀。 |
| 6.2-r5 | Airflow (CFM) Too Low | `Leaks or obstructions in duct work.` | 检查并消除风管漏风、堵塞、塌陷或异物；按 2.1/3.3 处理负压侧与风管连接。 |
| 6.2-r6 | Airflow (CFM) Too Low | `Filters dirty.` | 按 5.1/5.6.1 更换或清洁滤材；注意先排除冷凝水导致的压差表假偏高（约 2.5" w.g.）。 |
| 6.2-r7 | Airflow (CFM) Too Low | `Inlet and/or discharge guards are clogged.` | 按 5.6.1 清理进/出风口防护网及异物。 |
| 6.2-r8 | Airflow (CFM) Too Low | `Duct elbow too close to blower discharge.` | 属风管安装边界：按 3.3 调整弯头距离/风管走向；B 阶段裁定是否并入或仅作边界提示。 |
| 6.2-r9 | Airflow (CFM) Too Low | `Improperly designed duct work.` | 属系统设计边界：复核风管设计与阻力并整改；不计设备本体故障，B 阶段裁定去留。 |
| 6.2-r10 | Airflow (CFM) Too Low | `Condensation of moisture blinding the particulate and/or chemical media.` | 按 5.6.2 排除冷凝水、干燥系统、检查排水；介质受潮板结/失效时按 5.2–5.4 更换。 |
| 6.2-r11 | Airflow (CFM) Too Low | `Presence of moisture in the filters combined with freezing temperatures can cause the filters to become impassible.` | 按 5.6.2 停机化冰、排除水分并更换冻结/破损滤材；手册未给防冻温度阈值，不编造。 |

### 6.3 Airflow (CFM) Too High（4 条）

| cause_key | 现象 | 原文 cause（逐字） | 处置提示（按手册对应章节归纳） |
|---|---|---|---|
| 6.3-r1 | Airflow (CFM) Too High | `Actual system static pressure is lower than expected.` | 检查系统阻力偏低、旁通或滤材缺失；按 3.3/5.6 核对系统阻力与安装完整性。 |
| 6.3-r2 | Airflow (CFM) Too High | `Motor speed (RPM) too high.` | 仅带电型号：按 3.10 检查供电电压/接线与电机转速，必要时维修/更换电机。 |
| 6.3-r3 | Airflow (CFM) Too High | `Filters not in place.` | 按 3.4–3.6/5.6.1 安装全部滤材并压紧固定，检查是否漏装/旁通。 |
| 6.3-r4 | Airflow (CFM) Too High | `Dampers or valves not adjusted properly.` | 按 3.8/4.0 调整风阀/阀门开度。 |

### 6.4 Excessive Vibration（10 条）

| cause_key | 现象 | 原文 cause（逐字） | 处置提示（按手册对应章节归纳） |
|---|---|---|---|
| 6.4-r1 | Excessive Vibration | `Loose mounting bolts, wheel set screws, taper-lock hubs.` | 仅带电型号：断电后按 5.6.1 检查并紧固/更换螺栓、叶轮顶丝、锥套。 |
| 6.4-r2 | Excessive Vibration | `Worn or corroded blower wheel.` | 仅带电型号：按 5.6/7.1 更换磨损/腐蚀叶轮。 |
| 6.4-r3 | Excessive Vibration | `Accumulation of foreign material on blower wheel.` | 仅带电型号：断电后清理叶轮积垢/异物并检查是否损伤。 |
| 6.4-r4 | Excessive Vibration | `Bent motor shaft.` | 仅带电型号：按 5.6 检查并修复/更换电机或轴。 |
| 6.4-r5 | Excessive Vibration | `Worn motor bearings.` | 仅带电型号：按 5.6 更换电机或轴承。 |
| 6.4-r6 | Excessive Vibration | `Motor out of balance.` | 仅带电型号：按 5.6 做平衡检查/更换电机。 |
| 6.4-r7 | Excessive Vibration | `Inadequate structural support.` | 属安装边界：按 3.2/3.3 加固支架/基础；B 阶段裁定是否并入或仅作边界提示。 |
| 6.4-r8 | Excessive Vibration | `Support structure not sufficiently cross braced.` | 属安装边界：按 3.2/3.3 增设交叉支撑；B 阶段裁定去留。 |
| 6.4-r9 | Excessive Vibration | `Weak or resonant foundation.` | 属安装边界：按 3.2 加固基础/隔振并排查共振；B 阶段裁定去留。 |
| 6.4-r10 | Excessive Vibration | `Foundation not flat and level.` | 属安装边界：按 3.2 找平基础；B 阶段裁定去留。 |

### 6.5 Motor Overheating（5 条）

| cause_key | 现象 | 原文 cause（逐字） | 处置提示（按手册对应章节归纳） |
|---|---|---|---|
| 6.5-r1 | Motor Overheating | `Actual system static pressure is lower than expected.` | 仅带电型号：检查系统阻力偏低导致风量偏大，按 3.3/3.8 核对系统与风阀；不套具体静压值。 |
| 6.5-r2 | Motor Overheating | `Voltage supplied to motor is too high or too low.` | 仅带电型号：按 3.10 测量供电电压与铭牌要求，纠正供电。 |
| 6.5-r3 | Motor Overheating | `Motor speed (RPM) too high or defective motor.` | 仅带电型号：检查转速/电机状态，按 5.6 维修或更换。 |
| 6.5-r4 | Motor Overheating | `Air density higher than expected.` | 按 1.3.1 核对现场空气密度/介质选型；属工况边界，必要时联系厂家复核，不自行改参数。 |
| 6.5-r5 | Motor Overheating | `Motor wired correctly or loose wiring connections.` | 原文如此（疑为 incorrectly or loose）；仅带电型号：断电后按 3.10 查接线并紧固，必要时纠正接线。原文注：`A normal motor will operate at 174ºF.` |

### 6.6 Excessive Noise（9 条）

| cause_key | 现象 | 原文 cause（逐字） | 处置提示（按手册对应章节归纳） |
|---|---|---|---|
| 6.6-r1 | Excessive Noise | `Wheel rubbing inside of housing.` | 仅带电型号：断电后检查叶轮与壳体间隙/变形，调整或更换。 |
| 6.6-r2 | Excessive Noise | `Worn or corroded blower wheel.` | 仅带电型号：按 5.6/7.1 更换叶轮。 |
| 6.6-r3 | Excessive Noise | `Accumulation of foreign material on blower wheel.` | 仅带电型号：清理叶轮积垢/异物。 |
| 6.6-r4 | Excessive Noise | `Loose mounting bolts, wheel set screws, or taper-lock hubs.` | 仅带电型号：断电后紧固/更换螺栓、顶丝、锥套。 |
| 6.6-r5 | Excessive Noise | `Bent motor shaft.` | 仅带电型号：按 5.6 修复/更换电机或轴。 |
| 6.6-r6 | Excessive Noise | `Worn motor bearings.` | 仅带电型号：按 5.6 更换电机/轴承。 |
| 6.6-r7 | Excessive Noise | `Motor out of balance.` | 仅带电型号：按 5.6 平衡检查/更换电机。 |
| 6.6-r8 | Excessive Noise | `Motor bearings need lubrication.` | 仅带电型号：按电机说明对轴承润滑或更换。 |
| 6.6-r9 | Excessive Noise | `System resonance or pulsation.` | 属系统边界：检查风管/支架共振并隔振、加固或调整风管；B 阶段裁定是否并入。 |

### 6.7 Fan Doesn't Operate（5 条）

| cause_key | 现象 | 原文 cause（逐字） | 处置提示（按手册对应章节归纳） |
|---|---|---|---|
| 6.7-r1 | Fan Doesn't Operate | `Motor wired incorrectly or loose wiring connections.` | 仅带电型号：断电后按 3.10 检查并纠正接线、紧固端子。 |
| 6.7-r2 | Fan Doesn't Operate | `Incorrect voltage supply.` | 仅带电型号：测量供电并核对铭牌要求，纠正电压。 |
| 6.7-r3 | Fan Doesn't Operate | `Defective fuses or circuit breakers.` | 仅带电型号：断电排查短路/过载后更换熔断器或断路器。 |
| 6.7-r4 | Fan Doesn't Operate | `Power turned off elsewhere.` | 仅带电型号：检查上游电源开关、急停/联锁及供电回路。 |
| 6.7-r5 | Fan Doesn't Operate | `Defective motor.` | 仅带电型号：按 5.6 检查并维修/更换电机。 |

## 4. 维护章节对应关系（B 阶段处置依据，按手册 5.x）

- 5.1 滤材更换：按压差表读数（接近 3.0" w.g.）或按检查结果更换；换化学介质时同步更换滤材。
- 5.2–5.4 化学介质更换与废弃：介质有有限寿命，不能以颜色变化判断剩余寿命；按手册更换并用该节所述方式处置废介质。
- 5.5 检漏/密封：检查垫片、密封、检修盖；更换老化垫片。
- 5.6 日常检查：滤材、风机（带电型号）、冷凝水、排放口、电气接线与接地；5.6.1 是多数机械/滤材故障的检查入口，5.6.2 是冷凝水/排水检查入口。
- 6.0 故障表：只有 Problem/Cause 两列，无独立 remedy；本文件 A2 最后一列已按原因与 5.x 归纳，B 阶段不得把归纳文字冒充原文 quote。
- 7.0 备件：叶轮、电机、滤材、介质、压差表等备件按型号与序列号向厂家订购；不编造部件号。

## 5. 与原手册的边界和未解决疑点

1. **故障表无独立处置列**：原文 6.0 仅列 `Problem` 与 `Cause`，没有 `Checks/Remedy` 列；B 阶段每条 action 只能由原因与 5.x 维护章节归纳。是否满足项目“逐行原因/处置”门槛，请主审裁定。
2. **版次差异**：AAF 官网产品页列 `GPF-3-120B`；本次实际核对 `GPF-3-1208 02/24` 公开副本，二者未逐页比对，来源性质只能记 `third_party_copy`。是否接受该版或需主审用官网 120B 复核，请主审裁定。
3. **带电/无风机型号**：PS-200/PS-500 带集成风机，PS-200NP/PS-500NP 无风机；6.2-r1/r3、6.4-r1–r6、6.5 全部、6.6-r1–r8、6.7 全部仅适用于带电型号。B 阶段逐条标注适用型号，不能把风机故障套到 NP。
4. **系统/安装边界**：6.2-r8/r9、6.4-r7–r10、6.6-r9 涉及风管设计/弯头/基础/支架/系统共振，不属于装置本体；6.5-r4 属空气密度工况。B 阶段裁定是纳入条目还是只作边界提示。
5. **原文疑似笔误**：6.5-r5 原文为 `Motor wired correctly or loose wiring connections.`，按上下文疑为 `incorrectly`；保留原文并在 A3 标注，不擅改 quote。
6. **无量化阈值**：手册未给出口 H2S/NH3 浓度、介质寿命、介质装填量、滤材更换周期、振动烈度、轴承温度（仅电机 174ºF 注）、噪声 dB 等通用阈值；B 阶段不得套用其他干式除臭/活性炭手册数值。
7. **安全条文不足**：手册没有受限空间、介质化学品防护、气体检测、废介质分类等详细规定；B 阶段按项目规则补适用安全条文，不把外部标准文字冒充手册原文。
