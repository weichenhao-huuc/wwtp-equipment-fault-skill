# Hach CL17 Chlorine Analyzer 用户手册摘录（英文原版）

- 文档：`CL17 Chlorine Analyzer USER MANUAL`（封面 Catalog Number `5440018`）
- 原厂/品牌：Hach Company（哈希）
- 文档信息：`10/2019, Edition 14`；英文；PDF 共 56 页（印刷页 1–51，另有封面/目录/空白页）；第 7 章 Troubleshooting 位于印刷页 45–47（PDF p47–49）
- 官方 URL：https://cdn.hach.com/7FYZVWYB/at/qxk4cr7cbwh9ssbqptqqg9rb/5440018_CL17_Chlorine_Analyzer_User_Manual.pdf
- 摘录日期：2026-12-31
- 来源性质：Hach 官方域名 `cdn.hach.com` 直接托管的原厂完整英文 User Manual PDF，建议主审按 `official_pdf` 登记（2026-12-31 下载核对：GET 200，application/pdf）。
- 说明：本文件只摘录本线用途、原理、参数、安全/维护要点与第 7 章故障/报警/警告表，并整页照录相关英文原文页，非全文。原文为英文，quote 一律取本文件英文原文；项目译文仅用于 A 区/A2 对照，不改写 quote。
- 覆盖边界：只收 **Hach CL17 Chlorine Analyzer（Cat. No. 5440018）分析仪本体及随机分析仪侧组成**（微处理器控制、DPD 比色法、游离氯或总氯测量、泵/阀模块、比色池/搅拌棒、试剂瓶/试剂管路、LED 光源与光电检测、主电路板/电源/显示键盘、报警继电器与 4–20/0–20 mA 记录输出、机箱）。游离氯或总氯由所装缓冲液/指示剂试剂决定，硬件同一系列；不把游离氯/总氯拆成两条系列。不并入 CL17sc 新一代分析仪、其他品牌/型号、SC 系列控制器主机（SC200/SC1000/SC4500）、外置采样泵/过滤器/Y 型过滤器/独立采样系统、独立清洗/恒温/冷却/脱气/流通池系统、PLC/控制柜、加药/投氯控制装置、便携式/实验室余氯计、DPD 比色盒/试纸、ORP/pH/浊度/COD/氨氮/二氧化氯/臭氧分析仪；样气/水样预处理分包、外部采样管线和排液管按手册安装/维护背景处理，不另建独立设备条目。
- 主源选择理由：本手册为 Hach 官方完整 User Manual（56 页），第 7 章含 Table 9 Troubleshooting guide（13 条原因/处置行）、Table 10 System alarms（5 行）、Table 11 Sensor warnings（5 行），共 23 条可逐行核对的原因/处置记录，满足“完整 IOM + 逐行故障/原因/处置表”门槛；一轮只选这一条主源，不与其他手册拼版。任务线索中的 CL17sc 新一代在 cdn.hach.com 本轮实际下载到的 04/2026 10ed 文件为 Installation Manual（安装手册，正文明确另供 expanded user manual，未含完整第 7 章），故不选 CL17sc，也不拼接其阈值；CL17 与 CL17sc 不混用。

## 1. 用途、原理与结构

- 用途（p6）：`The Hach CL17 Chlorine Analyzer (Figure 1) is a microprocessor-controlled, process analyzer designed to monitor a sample stream continuously for chlorine content. Either free or total chlorine, in the range of 0 to 5 mg/L, can be monitored. The buffer and indicator solutions used determine the choice for free or total chlorine analysis.`
- 方法（p6）：`The instrument uses a DPD Colorimetric Method which includes a N,N-Diethyl-p-phenylenediamine (DPD) indicator and a buffer.` `The indicator and buffer are introduced into the sample, causing a red color to form with an intensity proportional to the chlorine concentration. Chlorine concentration, measured photometrically, is displayed on the front panel, three-digit, LCD readout in mg/L Cl2.`
- 游离氯/总氯（p7）：游离氯为次氯酸和次氯酸根，在 pH 6.3–6.6 氧化 DPD；总氯为游离氯加氯胺，加碘化钾后氯胺氧化碘生成碘，在 pH 5.1 与 DPD 显色；显色后在 510 nm 测吸光度并与加试剂前样品空白比较。
- 工作循环（p8）：`The analyzer is designed to capture and analyze a portion of the sample every 2.5 minutes.` 样品进入比色池先测空白，再由线性蠕动泵/阀模块按 2.5 分钟周期注入定体积缓冲液和指示剂，显色后测量并与参比比较。
- 组成（p6、p8、p10–12、p22）：微处理器控制分析仪、DPD 比色计/比色池与磁力搅拌棒、泵/阀模块（电机凸轮挤压厚壁泵管、样品/试剂夹块）、试剂瓶与试剂管路、LED 光源（Class 1，峰值 520 nm）和光电检测、主电路板/电源/键盘显示、两路无源 SPDT 报警继电器、隔离 4–20 mA（可调 0–20 mA）记录输出；机箱 IP62 室内壁挂。样品预处理套件（sample conditioning kit）、Y 型过滤器/过滤网、外部采样管线与排液管按手册安装/维护要求作为分析仪上游/排液背景，不是独立覆盖设备。
- 控制器边界：本手册是 CL17 自带显示/键盘和报警继电器/记录输出的一体式分析仪，不含 SC 系列控制器主机；如现场通过外部控制器/SCADA 查看报警或保持输出，只作报警显示与输出背景，不把控制器主机/通信/继电器柜条目并入本线。

## 2. 主要参数（p3–4）

以下为手册原文口径，仅 CL17（Cat. No. 5440018）适用，不当作其他型号/品牌通用值：

- 测量范围：`0–5 mg/L free or residual chlorine`（p4 Performance）；p6 另表述 `free or total chlorine, in the range of 0 to 5 mg/L`；两处均照录，不自行统一。
- 准确度：`±5% or ±0.04 ppm whichever is greater`；精密度：`±5% or ±0.01 ppm whichever is greater`；定量限：`0.09 ppm`；检出限：`0.03 ppm`；循环时间：`2.5 minutes`。
- 光源：`Class 1 LED (light emitting diode) with a peak wavelength of 520 nm; 50,000 hours estimated minimum life`；比色方法段（p7）写 `optical absorbance at 510 nm`，两处波长口径并存，不自行改写。
- 样品要求（p3）：`Sample flow rate to sample conditioning 200 to 500 mL/min`；`Inlet pressure to instrument 1 to 5 psig; 1.5 psig is optimum. Exceeding 5 psig can cause sample tubing failure unless sample conditioning is used.`；进入 sample conditioning 的压力 `1.5 to 75 psig`（与仪器底部齐平的样品管，见 Figure 7）；样品温度 `5 to 40 °C (41 to 104 °F)`；进样接口 `¼-inch OD polyethylene tubing with quick-disconnect fitting`；排液接口 `½-inch hose barb`；样品预处理 `Use provided sample conditioning`。
- 试剂/标准（p3、p27）：每月每种试剂约 `One-half liter per month`（缓冲液与指示剂各一瓶 500 mL；缓冲液为即用型，指示剂需使用前与 DPD High Range Powder 混合）；试剂瓶位于仪器机箱内并外通风。
- 电气（p3–4）：`100–115/230 VAC (selection switch inside instrument); 90 VA, 50/60 Hz, 2.5 Amp fuse`；两路无源 SPDT 报警继电器 `5 A resistive, 240 V ac maximum`；记录输出 `One isolated recorder output, 4–20 mA (can be adjusted to 0–20 mA)`，推荐负载 `3.6 to 500 ohms`。
- 环境/防护：机箱 `IP62-rated with the gasketed door latched`（p3）；工作温度 `5 to 40 °C`；储存 `-40 to 60 °C`；湿度 `90% at 40 °C`；室内安装，不能户外/阳光直射/滴水；尺寸 `34.3 cm (W) x 41.9 cm (H) x 19.1 (D)`；运输重 `7.3 kg`；可选空气吹扫 `0.1 CFM instrument quality air at 20 psig maximum, ¼-inch OD tubing`。
- 校准（p4、p36）：出厂默认校准曲线；`This instrument does not require recalibration unless specified by your regulatory agency for compliance reporting purposes.` 需要两点校准或水样余氯常低于 0.5 mg/L 时按 5.3.1；常高于 0.5 mg/L 可按 5.3.2 比对校准；CAL ZERO 调整超过 0.2 mg/L 出现 MARGINAL ZERO，CAL STD 调整超过 10% 出现 MARGINAL GAIN。
- 维护周期（p39–44）：缓冲液/指示剂约每月更换；泵管环境温度低于 27 °C 每 6 个月更换、高于 27 °C 每 3 个月更换；比色池建议每月用 19.2 N 硫酸标准溶液清洗（每次静置 15 分钟，按污染情况可更频繁）；比色池/分析仪外壳清洁、样品预处理过滤器更换按第 6 章。

## 3. 安全与人员要求（原文要点）

- 仅合格人员从事安装/电气/维护：`Electrocution and fire hazard. Only qualified personnel should conduct the tasks described in this section of the manual.`（p9）；维护章：`Multiple hazards. Only qualified personnel should conduct the tasks described in this section of the manual.`（p39）。
- 主电源：`Install a 10 A circuit breaker for mains power. Identify the circuit breaker with a label, as a local disconnect for this equipment.`（p9）；继电器触点电流限 `5 amps resistive`，需有本地切断电源手段（p22）。
- 火灾/样品：`Fire hazard. This analyzer is intended to be used for aqueous samples only.`（p6）；`Fire hazard. This analyzer is intended to be used for water samples only.`（p12）；机箱只能室内使用，IP62 防尘防滴但非户外，避免阳光直射和滴水（p6、p9）。
- 化学/生物：`Chemical or biological hazards.` 用于受法规监管的处理过程/加药系统监测时，用户须了解并遵守适用法规，并具备仪表故障时的合规机制（p6）。`Chemical exposure hazard. To familiarize yourself with handling precautions, dangers and emergency procedures, always review the Material Safety Data Sheets prior to handling containers, reservoirs, and delivery systems that contain chemical reagents and standards. Protective eye wear is always recommended when contact with chemicals is possible.`（p27、p36、p39）。
- 废液/泄漏：样品排液含样品和化学试剂；虽然浓度低，仍应按当地要求确认废液处置（p12）；试剂泄漏用清洁一次性擦拭布擦除并按联邦/州/当地法规处置（p44）。比色池清洗使用 `19.2 N Sulfuric Acid Standard Solution (203832)`，原文要求静置 15 分钟；`Do not use a plastic swab when cleaning the colorimeter with sulfuric acid. The the acid will dissolve the plastic.`（p42，原文如此）。
- 保险丝：`Electrocution hazard. Remove power from the instrument when removing or installing a fuse.`；`Fire hazard. For continued protection against fire, replace the fuse only with a fuse of the same type and rating.`；`the instrument power switch does not remove power from the fuses, Power must be disconnected remotely to remove power from the fuses.`（p41）；保险丝规格 `T, 2.5A, 250V`（p41）。
- 其他：机箱排水口/外壳排水管不得堵塞（p12）；样品压力超过 5 psig 且未用 sample conditioning 会导致样品管损坏（p3）；泵管更换前关闭样品流并置 POWER 开关 OFF（p39）；光电检测/LED 检查须按手册步骤，不自行拆解光路（p46–47）。

## 4. 章节结构（p1–2 目录）

1. Specifications（p3–4）
2. General information（p5–8：2.1 Safety information；2.1.1 Use of hazard information；2.1.2 Precautionary labels；2.2 General product information；2.2.1 Instrument description；2.2.2 Method of analysis；2.2.3 Theory of operation）
3. Installation（p9–26：3.1 Unpack；3.2 Environmental；3.3 Mount；3.4 Plumbing；3.5 Sample line；3.6 Sample conditioning；3.7 Optional air purge；3.8 Electrical connections；3.9 Pump/valve pinch plate）
4. System Startup（p27–30：4.1 Install reagents；4.2 Install stir bar；4.3 Supply sample；4.4 Supply power）
5. Operation（p31–38：5.1 Keypad/display；5.2 Instrument menu；5.2.1 Setup；5.2.2 Alarm setup；5.2.3 Recorder output span；5.2.4 Maintenance menus；5.3 Calibration；5.3.1 Known standards；5.3.2 Comparison）
6. Maintenance（p39–44：6.1 Scheduled maintenance；6.1.1 Replenish reagents；6.1.2 Replace pump tubing；6.1.3 Replace analyzer tubing；6.2 Unscheduled maintenance；6.2.1 Fuse replacement；6.2.2 Clean enclosure；6.2.3 Clean colorimeter；6.2.4 Replace sample conditioning filter；6.2.5 Reagent spill clean up）
7. Troubleshooting（p45–47：7.1 Troubleshooting guide Table 9；7.2 System alarms Table 10；7.3 Sensor warnings Table 11）
8. Parts and accessories（p49–51）
9. Certification（p51）

## 5. 第 7 章故障/报警/警告表逐行清单（A2）

编号规则：`<章节号>-r<行号>`，按原表从上到下逐条原因/报警行编号；合并症状单元格在 cause_key 中重复其症状，不把同一行拆成多条。项目译文仅作理解，B 阶段 quote 必须取本文件英文原文。

### 5.1 Table 9 Troubleshooting guide（p45；PDF p47；共 13 条原因行）

| cause_key | 原文 Symptom（引文） | 原文 Probable Cause（引文） | 原文 Corrective Action（引文） | 页码/表位 |
|---|---|---|---|---|
| `7.1-r1` | `Display does not light and the pump motor is not operating` | `No operating power` | `Check power switch position, fuses, and power cord connections.` | p45 Table 9 |
| `7.1-r2` | `Display does not light and the pump motor operates.` | `Problem with power supply` | `Replace the main circuit board.` | p45 Table 9 |
| `7.1-r3` | `Display lights and the pump motor does not operate.` | `Low operating power` | `Verify the line voltage is within specifications.` | p45 Table 9 |
| `7.1-r4` | `Display lights and the pump motor does not operate.` | `Incorrect line voltage selector switch setting` | `Check the line voltage selector switch position.` | p45 Table 9 |
| `7.1-r5` | `Display lights and the pump motor does not operate.` | `Motor cable not connected to the circuit board` | `Check the motor cable connection.` | p45 Table 9 |
| `7.1-r6` | `Display lights and the pump motor does not operate.` | `Defective motor` | `Replace motor.` | p45 Table 9 |
| `7.1-r7` | `Zero reading` | `No Stir Bar` | `Place Stir Bar into Colorimeter` | p45 Table 9 |
| `7.1-r8` | `Zero reading` | `Pinch Plate thumb screws are not fully tightened.` | `Tighten the thumb screws.` | p45 Table 9 |
| `7.1-r9` | `Zero reading` | `Sample is not flowing to the instrument.` | `Check the sample conditioning and other sample supply lines.` | p45 Table 9 |
| `7.1-r10` | `Zero reading` | `More than one stir bar` | `Remove the plug from the top of the colorimeter and use a flashlight to illuminate the inside of the cell. Look into the colorimeter to determine if more than one stir bar is inside. Remove excess stir bars.` | p45 Table 9 |
| `7.1-r11` | `Sample is overflowing from the colorimeter` | `Drain line clogged or air lock in drain line` | `Clean drain line and/or eliminate air lock from drain plumbing.` | p45 Table 9 |
| `7.1-r12` | `Excessive moisture is condensing on the colorimeter` | `Temperature differential between sample and analyzer environment is too large.` | `When practical, allow the sample temperature to warm to room temperature before it enters the analyzer.` | p45 Table 9 |
| `7.1-r13` | `Low reading` | `Clogged tubing` | `Replace the tubing` | p45 Table 9 |

### 5.2 Table 10 System alarms（p46；PDF p48；共 5 行）

| cause_key | 原文 Alarm（引文） | 原文 What the Alarm Indicates（引文） | 原文 Alarm Display and Instrument Indication（引文） | 原文 Resolution（引文） | 页码/表位 |
|---|---|---|---|---|---|
| `7.2-r1` | `EE Error` | `Inability to write to the EE ROM` | `EE ERROR` | `Press the EXIT key to restart the instrument. If the problem recurs, the main circuit board may need to be replaced. Call Hach Service.` | p46 Table 10 |
| `7.2-r2` | `A2D Error` | `Reference measurement = 0 A/D counts`；`Indicates that the colorimeter is reading zero light throughput. So it is likely the photo detector/analog to digital converter is faulty.` | `A/D ERROR - EXIT TO RESTART` | `Press the EXIT key to restart the instrument. If the problem recurs, there is a problem with the colorimeter. The connector between the instrument and the colorimeter may not be making a proper connection. Remove the colorimeter, inspect the connector pins and straighten the pins if necessary. Reinstall the colorimeter. If the problem remains, replace the colorimeter.` | p46 Table 10 |
| `7.2-r3` | `LED Failure` | `The colorimeter’s photo detector is reading an extremely low level of light for the reference reading (less than 100 A/D counts).` | `LED ERROR - EXIT TO RESTART` | `Press the EXIT key to restart the instrument. If the problem recurs clean the sample cell. If the problem is not yet resolved, remove the plug from the colorimeter’s sample viewing port. You should be able to observe a white light. (You must wait several minutes from instrument turn on for the light to come on.) It will remain on continuously thereafter. If the light does not come on and the colorimeter has just been removed and re-inserted, the colorimeter connector is not making a proper connection. Remove the colorimeter and inspect the connector pins. If the pins are bent, straighten them and reinsert the colorimeter. If the problem still remains, replace the colorimeter. Contact Hach Service.` | p46 Table 10 |
| `7.2-r4` | `Motor Failure` | `Indicates that the pump motor’s home position flag was not detected.` | `MOTOR ERROR - EXIT TO RESTART` | `Press the EXIT key to restart the instrument. If the problem recurs, check the following. If the motor does not turn when the instrument is turned on, try the following: 1 Check that the motor is plugged into the main circuit board. 2 Replace the motor. 3 Replace the main circuit board. If the motor does run and the motor coupler is turning, try the following: 1 Check that the optical switch is properly plugged into the main circuit board and the switch is properly located in the chassis. 2 Replace the optical switch. 3 Replace the main circuit board.` | p46 Table 10 |
| `7.2-r5` | `SCR Error` | `The Cycle Motor does not turn off at the appropriate time, resulting in a short total cycle time.` | `SCR ERROR - EXIT TO RESTART` | `Press the EXIT key to restart the instrument. If the problem recurs, replace the main circuit board.` | p46 Table 10 |

### 5.3 Table 11 Sensor warnings（p47；PDF p49；共 5 行）

| cause_key | 原文 Warning（引文） | 原文 What the Alarm Indicates（引文） | 原文 Alarm Display and Instrument Indication（引文） | 原文 Resolution（引文） | 页码/表位 |
|---|---|---|---|---|---|
| `7.3-r1` | `POWER` | `Power failed. In default condition, this warning is disabled.` | `POWER` | `Inspect wiring and circuit breakers that deliver power to the CL17.` | p47 Table 11 |
| `7.3-r2` | `Low Signal` | `Reference measurement is less than 2000 A/D counts.` | `LOWSIG` | `Clean sample cell`；`Replace sample cell` | p47 Table 11 |
| `7.3-r3` | `Marginal Gain` | `A calibration resulted in a gain correction factor greater than 1.1 or less than 0.9. The calibration standard and the value that the operator is attempting to input do not match.` | `MARG G` | `Re-test the calibration standard and perform a new calibration on the CL17.`；`Set CAL Defaults.`；`Verify standard value.`；`Recalibrate the instrument.` | p47 Table 11 |
| `7.3-r4` | `Marginal Zero` | `A calibration resulted in an offset correction factor greater than 0.2 and less than 0.5.` | `MARG Z` | `Set CAL Defaults.`；`Verify zero value.`；`Recalibrate the instrument.` | p47 Table 11 |
| `7.3-r5` | `Marginal Offset` | `A high offset count was measured with the LED off. Usually caused by light leaks.` | `MARG 0` | `Verify the colorimeter end caps are firmly screwed in place.`；`Check for light leaks.` | p47 Table 11 |

说明：Table 11 标题为 `Sensor warnings`，但 CL17 为 DPD 比色分析仪，不是电化学电极传感器；B 阶段不得把 MARG G/MARG Z/MARG 0/LOWSIG 写成 pH/ORP 电极斜率/零点或电极阻抗故障；也不得把 Table 9 的症状/原因擅自扩展到 Table 10/11 未列的行。

## 6. 英文原文整页照录（供 quote 核对）

以下按 PDF 页整页照录（含印刷页码），仅用于逐字 quote 校验；页面顺序为 PDF p5–6、p7–8、p11、p14、p21、p24、p29、p35–36、p38、p41、p43–44、p47–49。

### PDF p5

```text
3
Section 1 Specifications
Specifications are subject to change without notice.
General
Display LCD, 3½-digit measurement readout and six-character alphanumeric scrolling text line.
Enclosure IP62-rated with the gasketed door latched
Instrument description 34.3 cm (W) x 41.9 cm (H) x 19.1 (D) (13.5 x 16.5 x 7.5 in.)
Mounting Wall mount
Instrument shipping weight 7.3 kg (16 lb)
Warranty
Hach Company warrants its products to the original purchaser against any 
defects that are due to faulty material or workmanship for a period of one year 
from the date of shipment unless otherwise noted in the product manual.
Certification CE approved. Listed to UL and CSA safety standards by ETL. 
Sample Requirements
Sample flow rate to sample conditioning 200 to 500 mL/min
Inlet pressure to instrument 1 to 5 psig; 1.5 psig is optimum. Exceeding 5 psig can cause sample tubing failure unless sample conditioning is used. 
Inlet pressure to sampling conditioning 1.5 to 75 psig (with sample tube level with the bottom of the instrument—see Figure 7 on page 16.)
Sample temperature range 5 to 40 °C (41 to 104 °F)
Inlet fitting at instrument ¼-inch OD polyethylene tubing with quick-disconnect fitting
Drain fitting ½-inch hose barb
Sample conditioning Use provided sample conditioning
Regent/Standard Requirements
Maximum reagent usage One-half liter per month (each of the two reagents)
Reagent containers High-density polyethylene (2) ½-liter bottles
Reagent containment Reagent bottles are contained inside the analyzer enclosure and are vented externally.
Electrical
Power requirements 100–115/230 VAC (selection switch inside instrument); 90 VA, 50/60 Hz, 2.5 Amp fuse
Power connection Connection made by three wire barrier terminal block through a ½-inch conduit hole in the case. Wire range: 18 AWG.
Installation category II
Polution degree 2
Protection class I
Alarm relay outputs
Two unpowered SPDT relays each rated at 5 A resistive, 240 V ac maximum. 
Can function as sample set point alarms (high or low) or as a system warning 
indicator or a system alarm indicator. Use either high voltage (greater than 30 V 
RMS and 42.2 V PEAK or 60 V dc) or low voltage (less than 30 V RMS and 42.2 
V PEAK or 60 V dc). Do not use a combination of high and low voltage.
Alarm connection Connection made by a removable three wire plug through a ½-inch conduit hole in the case. Wire range: 12–18 AWG. 
Recorder output One isolated recorder output, 4–20 mA (can be adjusted to 0–20 mA). Recommended load impedance 3.6 to 500 ohms
Recorder output connections Connection made by a removable three wire plug through a ½-inch conduit hole in the case. Wire range: 12–22 AWG.
```

### PDF p6

```text
4
Specifications
Optical
Light source Class 1 LED (light emitting diode) with a peak wavelength of 520 nm; 50,000 hours estimated minimum life
Performance
Operating range 0–5 mg/L free or residual chlorine
Accuracy ±5% or ±0.04 ppm whichever is greater
Precision ±5% or ±0.01 ppm whichever is greater
Quantitation limit 0.09 ppm
Cycle time 2.5 minutes
Detection limit 0.03 ppm
Calibration Uses default calibration curve
Power switch User accessible power switch is required
Recorder One 4-20 mA/0–20 mA
Alarm relay outputs
Two SPDT relays, 5A resistive load at 240 V ac. Can function as sample set 
point alarms (high or low) or as a system warning indicator or a system alarm 
indicator.
Environmental
Storage temperature range -40 to 60 °C (-40 to 140 °F)
Operating temperature range 5 to 40 °C (41 to 104 °F)
Humidity 90% at 40 °C (90% at 104 °F)
Air purge (optional) 0.1 CFM instrument quality air at 20 psig maximum, ¼-inch OD tubing
Altitude 2000 m (6561 ft)
```

### PDF p7

```text
5
Section 2 General information
In no event will the manufacturer be liable for direct, indirect, special, incidental or 
consequential damages resulting from any defect or omission in this manual. The 
manufacturer reserves the right to make changes in this manual and the products it 
describes at any time, without notice or obligation. Revised editions are found on the 
manufacturer’s website. 
2.1 Safety information
Notice: The manufacturer is not responsible for any damages due to misapplication or 
misuse of this product including, without limitation, direct, incidental and consequential 
damages, and disclaims such damages to the full extent permitted under applicable law. 
The user is solely responsible to identify critical application risks and install appropriate 
mechanisms to protect processes during a possible equipment malfunction. 
Please read this entire manual before unpacking, setting up or operating this equipment. 
Pay attention to all danger and caution statements. Failure to do so could result in serious 
injury to the operator or damage to the equipment. 
Make sure that the protection provided by this equipment is not impaired. Do not use or 
install this equipment in any manner other than that specified in this manual. 
2.1.1 Use of hazard information
DANGER
Indicates a potentially or imminently hazardous situation which, if not avoided, will 
result in death or serious injury.
WARNING
Indicates a potentially or imminently hazardous situation which, if not avoided, 
could result in death or serious injury.
CAUTION
Indicates a potentially hazardous situation that may result in minor or moderate 
injury.
Notice: Indicates a situation which, if not avoided, may cause damage to the instrument. 
Information that requires special emphasis.
2.1.2 Precautionary labels
Read all labels and tags attached to the instrument. Personal injury or damage to the 
instrument could occur if not observed.
Electrical equipment marked with this symbol may not be disposed of in European public disposal systems after 
12 August of 2005. In conformity with European local and national regulations (EU Directive 2002/96/EC), 
European electrical equipment users must now return old or end-of life equipment to the Producer for disposal at no 
charge to the user. 
Note: For return for recycling, please contact the equipment producer or supplier for instructions on how to return 
end-of-life equipment, producer-supplied electrical accessories, and all auxiliary items for proper disposal.
This is the safety alert symbol. Obey all safety messages that follow this symbol to avoid potential injury. If on the 
instrument, refer to the instruction manual for operation or safety information.
This symbol indicates the need for protective eye wear.
```

### PDF p8

```text
6
General information
2.2 General product information
2.2.1 Instrument description
DANGER
Chemical or biological hazards. If this instrument is used to monitor a treatment 
process and/or chemical feed system for which there are regulatory limits and 
monitoring requirements related to public health, public safety, food or beverage 
manufacture or processing, it is the responsibility of the user of this instrument to 
know and abide by any applicable regulation and to have sufficient and appropriate 
mechanisms in place for compliance with applicable regulations in the event of 
malfunction of the instrument.
The Hach CL17 Chlorine Analyzer (Figure 1) is a microprocessor-controlled, process 
analyzer designed to monitor a sample stream continuously for chlorine content. Either 
free or total chlorine, in the range of 0 to 5 mg/L, can be monitored. The buffer and 
indicator solutions used determine the choice for free or total chlorine analysis. 
CAUTION 
Fire hazard. This analyzer is intended to be used for aqueous samples only.
The CL17 Chlorine Analyzer enclosure is environmentally rated for IP62 per IEC 529. 
The enclosure is dust-tight, and drip-resistant but is not designed for outdoor use. 
The instrument uses a DPD Colorimetric Method which includes a 
N,N-Diethyl-p-phenylenediamine (DPD) indicator and a buffer. The indicator and buffer 
are introduced into the sample, causing a red color to form with an intensity proportional 
to the chlorine concentration. Chlorine concentration, measured photometrically, is 
displayed on the front panel, three-digit, LCD readout in mg/L Cl2.
A recorder output (4-20 mA) is available. Recorder span minimum and maximum values 
in mg/L Cl2 are programmed by the operator at the analyzer keyboard. 
Programmable alarm circuits provide relay closures, both normally open and normally 
closed, for two selectable chlorine level set points. Set points can be programmed by the 
operator anywhere within the overall range. System warning and system alarm features 
provide automatic, self-testing diagnostics that detect a number of possible malfunctions, 
and provide alarm relay closures indicating a need for operator attention.
Indicator and buffer reagents (473 mL of each) are placed in the instrument case in the 
original factory-filled bottles. Reagents are replenished once a month.
The instrument is designed so electronic components are isolated from the hydraulic 
components. Windows allow the operator to observe the display indicators and reagent 
supply without opening the instrument enclosure.
```

### PDF p11

```text
9
Section 3 Installation
DANGER
Electrocution and fire hazard. Only qualified personnel should conduct the tasks 
described in this section of the manual.
WARNING
Electrocution hazard. Install a 10 A circuit breaker for mains power. Identify the 
circuit breaker with a label, as a local disconnect for this equipment.
3.1 Unpack the instrument
Remove the analyzer from its shipping carton and inspect it for any damage. Verify that 
the Installation Kit, Cat. No. 5516402, and Maintenance Kit, Cat. No. 5444300, are 
included aloing with the reagents. 
If any items are missing or damaged, contact the manufacturer or distrubutor (outside the 
US). 
3.2 Instrument environmental considerations
The instrument enclosure is designed for general-duty, indoor installation with a nearly 
constant ambient temperature between 5° and 40 °C (18° to 104 °F). The enclosure 
environmental rating is IP62 with the door closed and latched. Do not mount the 
instrument in direct sunlight; shield from dripping water.
3.3 Mount the instrument on the wall
The instrument case is designed for wall mounting. Refer to Figure 2, Figure 3, and 
Figure 4 for dimensions and other installation information. Use ¼-inch screws for 
mounting. Mount the instrument as close to the sampling point as practical to ensure 
complete purging of the sample line during each cycle. Leave adequate clearance at the 
sides and bottom of the instrument case for plumbing and wiring connections.
```

### PDF p14

```text
12
Installation
3.4 Plumbing connections
Note: The sample drain contains analysis wastes, which include both sample and chemical 
reagents. The enclosure drain produces no waste under normal use. However, in the event of spills 
or leaks, some waste may be produced. Although the chemicals used are of low concentration, it is 
best to check with local authorities concerning proper disposal of waste from this product.
Sample inlet and drain connections are made on the bottom of the instrument using a 
quick connect fitting for ¼-inch OD tubing. Refer to Figure 5. Connect the ¼-inch O.D. 
poly tubing by pushing it into the fitting. Two distinct “stops” will be felt as the tubing is 
correctly attached. If the tubing is not properly seated, it will come loose when water 
pressure is applied. The sample drain fitting is sized for ½-inch ID flexible tubing (not 
supplied). 
CAUTION 
Fire hazard. This analyzer is intended to be used for water samples only.
Note: The ½-inch enclosure drain must have at least 3 feet of tubing installed to ensure the analyzer 
remains dust-tight. Never plug the drain. The drain must remain open to remove sample water in the 
event of a leak. 
Figure 4  CL17 instrument dimensions (3 of 3)
1 Overflow drain, recommended .50 I.D. tubing 3 Sample inlet quick connect .25 O.D. Polyethylene tubing 
(4743800)2 .50 I.D. drain tube sample

```

### PDF p21

```text
19
Installation
3.8.1 Power connections
DANGER
Electrocution hazard. Only qualified personnel should conduct the tasks described 
in this section of the manual. Connect equipment in accordance with national, 
state and local electrical codes. 
Power connections are made at the terminal strip located in the left side of the electrical 
compartment and are accessible when the customer access cover is opened. Refer to 
Figure 9 and Figure 12. 
For process or industrial applications, the national electrical codes of most countries 
require that AC service feeds be hard-wired and contained in conduit systems. The CL17 
Chlorine Analyzer has been designed to conform to this requirement.
Conduit is recommended for two reasons: 
1. It is generally required by most local electrical codes. 
2. Use of metal conduit can improve immunity to lightning surges and 
AC power transients.
Figure 9  Locating and removing customer access cover
1 Customer access cover 2 Use a torx-driver to remove the two screws that hold the 
Customer Access Cover in place. Set cover aside.

```

### PDF p24

```text
22
Installation
3.8.4 Alarm connections
CAUTION
Fire hazard. Current to the relay contacts must be limited to 5 amps resistive. A 
method to remove power from the relays locally must be available in case of an 
emergency or for servicing the product. Power removal can be accomplished with 
an external switch and a 5-amp fuse or with a switched 5-amp circuit breaker.
The analyzer contains two alarm relays designed for use with either high voltage (greater 
than 30V-RMS and 42.2V-PEAK or 60 VDC) or low voltage (less than 30V-RMS and 
42.2V-PEAK, or less than 60 VDC), but not a combination of both high and low voltage. 
Refer to 3.8.5, Figure 11, and Figure 15 along with the instructions below for connection 
information. 
The Normally Open and Common relay contacts will be connected when an alarm 
condition is active. 
The relay connector accepts 18-12 AWG wire. Wire gauge should be determined by load 
application. Wire gauge less than 18 AWG is not recommended.
1. Make sure no power is supplied to the instrument.
2. Strip the insulation on each wire back ¼-inch. Refer to Figure 14. 
3. Remove the connector from the instrument if desired. 
4. Insert the wire ends into the connector until the insulation seats against 
the connector. Refer to Figure 14. (Do not seat the insulation under the terminal pinch 
plates.)
5. Replace the connector if necessary and supply power to the instrument. 
Figure 13  Voltage selector switch and fuse replacement
1 Voltage selection switch (SW1). Factory set at 115V. 4 Hot / Black Ø1
2 GND 5 Fuses (F1, F2) (T, 2.5A, 250V)
3 Neutral / White Ø2

```

### PDF p29

```text
27
Section 4 System Startup
CAUTION
Chemical exposure hazard. To familiarize yourself with handling precautions, 
dangers and emergency procedures, always review the Material Safety Data Sheets 
prior to handling containers, reservoirs, and delivery systems that contain 
chemical reagents and standards. Protective eye wear is always recommended 
when contact with chemicals is possible.
Preliminary tasks necessary for placing the instrument in operation are defined below in 
their recommended sequence. Once these preliminary steps are performed, the 
instrument will be operational.
4.1 Install the reagents
The analyzer requires two reagents, a buffer solution and an indicator (Table 4). Space is 
provided in the instrument enclosure for a 500-mL bottle of each of the reagents. Two 
reagents used in the chlorine analysis are installed in the analyzer hydraulic section and 
replenished at monthly intervals. One is the buffer solution, Free Chlorine Buffer, Cat. No. 
8867711, used to determine free available chlorine, or Total Chlorine Buffer, Cat. No. 
2263511, used for total chlorine analysis. The buffer solutions are completely formulated 
at the factory and are ready to install. Remove the cap and seal from the buffer solution 
bottle and install the cap and tubing labeled BUFFER to the buffer solution bottle.
Note: It is normal for the reagent tubing to become discolored over time. 
The second reagent, the indicator solution, must be prepared. 
The indicator solution and indicator powder must be mixed just before use to ensure the 
best instrument performance. Using the powder funnel provided in the maintenance kit, 
add the contents of one bottle of DPD High Range Powder, Cat. No. 2297255, to a bottle 
of Total Chlorine Indicator Solution, Cat. No. 2263411, or a bottle of Free Chlorine 
Indicator Solution, Cat. No. 2314011. Stir or shake until the powder is dissolved 
completely. Remove the cap from the reagent bottle and install the cap and tubing 
labeled INDICATOR to the reagent bottle. Tubing should be inserted to the bottoms of the 
bottles to prevent air from being drawn in when the level in the bottle drops. 
Remove each reagent bottle cap and replace it with the special two-part bottle cap that is 
connected to the delivery tube inside the instrument. 
Table 4  Buffer and indicator solutions
Test Type Required Reagent  Item No.  Reagent Set Item No.
Free Chlorine
Free Chlorine Buffer Solution 2314111
2556900Free Chlorine Indicator Solution 2314011
DPD Indicator Powder 2297255
Total Chlorine
Total Chlorine Buffer Solution 2263511
2557000Total Chlorine Indicator Solution 2263411
DPD Indicator Powder  2297255
```

### PDF p35

```text
33
Operation
5.2.2 Alarm setup
This menu accesses two unpowered alarm relays (AL1 and AL2), RECALL WARNINGS, 
and CLEAR WARNINGS. The alarm relays may be assigned to one of the alarm functions 
listed below. Only one function can be assigned to each relay.
•LO—Alarm is triggered if concentration is less than or equal to the trip point. (0.0 mg/L 
to 5.0 mg/L limits)
•HI— Alarm is triggered if concentration is greater than or equal to the trip point. (0.0 
mg/L to 5.0 mg/L limits)
• SYSTEM ALARM (SA)—Activates an alarm when a system alarm occurs. 
• SYSTEM WARNING (SW)—Activates an alarm when a system warning occurs.
In addition, alarm status can be obtained and alarms can be cleared using this menu. 
The relay is activated when an alarm condition occurs. Either relay may be activated on a 
high chlorine alarm, a low chlorine alarm or when a System Warning or System Alarm 
occurs. Alarm relays can be used to control chemical feeds as an on/off control, by using 
them as a high or low alarm set point. 
The two alarm relays can also be used to bracket a specific control range by adding a 
double-pole double-throw auxiliary relay and wiring it to electrically latch. This allows the 
pump to be turned on at a low level and off at a higher level—with the concentration 
dropping down in between. 
RELAY TEST Press ENTER to momentarily turn the relays off, then sequentially turn on ALARM1 and ALARM 2. Automatically clears both alarms to complete the test. 
REF1 Momentarily displays the last Reference A/D counts. 
SAMPLE1 Momentarily displays the last Sample A/D counts.
ZERO1 Momentarily displays the last Zero A/D counts.
CYCLE TIME1 Momentarily displays the Motor On time (in seconds).
POWER FAIL 
WARNING
Sets the power fail warning to ON or OFF. Press ENTER then use the ARROW keys to toggle 
between ON and OFF. Press ENTER to select. Press EXIT to accept changes and return to SETUP. 
If the power fail warning is turned on and the power is interrupted, a system warning will be 
generated when power is restored. The factory default is off.
DIAG OUTPUT Pressing ENTER will momentarily indicate ON at the display and any optional LonWorks® interfaces present will receive diagnostic data. 
KEYBOARD 
LOCKOUT
Press ENTER then use the ARROW keys to toggle between ON and OFF. Press ENTER to select the 
displayed option. Press EXIT to return to the SETUP menu. If the keyboard is locked out, no editing 
functions are allowed and all diagnostics are disabled except this one. The factory default is OFF. 
LANGUAGE
English language is the factory default. Spanish, French, and German can be enabled. 
Press ENTER then use the ARROW keys to move between the available options. Press the ENTER 
key when the language of choice is displayed. Press the EXIT key to accept changes and return to 
SETUP.
DEFAULT SETUP
Cold Start—Press ENTER to reset the instrument to factory defaults. All user-specified settings will 
be lost. The display will show the software version number (V 1.2 for example) until the next 
analysis is complete.
1 These functions are used by service technicians to troubleshoot the instrument.
Table 6  Setup menu options
Menu option Description
```

### PDF p36

```text
34
Operation
Perform the procedure below to assign functions to AL1 or AL2:
1. Press the MENU key. ALARMS will be displayed. 
2. Press ENTER to select ALARMS. The screen will display AL1 (or AL2), and either the 
alarm set point (HI or LO), SA (System Alarm), or SW (System Warning).
3. To change the AL1 (or AL2) assignment, press ENTER again. The item to be changed 
will flash. The arrow icons indicate active arrow keys. Scroll through the available 
assignments. Press the RIGHT ARROW key to change the value of the high or low 
alarm. 
4. Press ENTER to select the displayed assignment.
5. Repeat the procedure to customize the other alarm relay. 
In addition, a selection to recall or clear warnings is available. Access as follows:
1. Press the MENU key. ALARMS will be displayed. 
a. Press ENTER to select ALARMS. The resulting screen will display AL1 (or AL2) 
along with the alarm set point (HI or LO), SA (System Alarm), or SW (System 
Warning).
2. Scroll through the options. When the appropriate option is displayed, press ENTER. 
• RECALL WARNINGS—Momentarily shows all active warnings then displays 
DONE.
• CLEAR WARNINGS—Clears all resolved warnings then momentarily displays 
OK. 
3. Press EXIT twice when done. 
5.2.3 Set the recorder output span
This menu allows the Recorder Output High and Low limits to be set and also offers the 
capability to use the ON SYSTEM ALARM option to communicate an alarm condition. 
Use ON SYSTEM ALARM to send a signal to the control room using the recorder output, 
to drive any device being controlled to full off, or to maintain the present level if the 
analyzer goes into System Alarm status and shuts off. 
The CL17 is supplied with the recorder output set at maximum range. At maximum range, 
a chlorine concentration of 0 mg/L provides an output of 4 mA and a concentration of 5 
mg/L gives an output of 20 mA. The output span can be adjusted to bracket any portion 
of the 0–5 mg/L range with the 
4–20mA signal. For instance, this function can be used to bracket a lower range for 
increased recorder resolution. 
For example: if chlorine concentration of your sample is normally 0.5–0.7 mg/L, the 
recorder output span can be set for 0–1 mg/L (where 4 mA equals 0 mg/L and 20 mA 
equals 1 mg/L). 
Alternatively, the output can be bracketed between 2–4 mg/L to control chemical feeds, or 
the signal can be inverted by assigning a higher mg/L reading for REC LO and a lower 
mg/L reading to REC HI. 
Initially, select an output span that will cover the expected range of chlorine concentration 
in the sample. Determine the correct minimum and maximum values by monitoring 
chlorine values in your sample over time. Adjust the minimum and maximum values if 
necessary, to obtain the best span for your specific application.
```

### PDF p38

```text
36
Operation
5.3 Calibration 
The CL17 Chlorine Analyzer is factory calibrated. A built-in electronic curve is 
preprogrammed into the instrument. This instrument does not require recalibration 
unless specified by your regulatory agency for compliance reporting purposes.
If you are required to do a two-point calibration or if your sample stream chlorine 
concentration is typically less than 0.5 mg/L, follow the instructions in section 5.3.1. If 
your sample stream chlorine concentration is typically greater than 0.5 mg/L, you can 
perform a Calibration by Comparison as detailed in section 5.3.2. 
If the calibration you perform requires you to adjust the CAL ZERO by more than 0.2 
mg/L, a SYSTEM WARNING caused by a MARGINAL ZERO error will appear. Similarly, 
adjusting the CAL STD by more than 10% (up or down) will produce a MARGINAL GAIN 
ERROR. 
If either of these errors occur, reset the instrument to the default calibration (refer to 
section 5.2), check the standards, and repeat the calibration. If the error messages 
persist, contact the Customer Service department. 
5.3.1 Calibration on known standards
CAUTION
Chemical exposure hazard. To familiarize yourself with handling precautions, 
dangers and emergency procedures, always review the Material Safety Data Sheets 
prior to handling containers, reservoirs, and delivery systems that contain 
chemical reagents and standards. Protective eye wear is always recommended 
when contact with chemicals is possible.
This procedure provides the best over all accuracy by establishing the zero mg/L 
reference and the span setting. Perform the calibration as follows:
1. Prepare a zero chlorine reference solution by adding approximately 4 mL of Ferrous 
Ammonium Sulfate, Cat. No. 181133NC, to approximately 2 liters of the normal 
sample or chlorine-free demineralized water.
Note: Enter the zero value before the chlorine standard value.
2. Place a container of zero reference water above the analyzer with at least two feet of 
head. Plumb the system to enable the sample flow to be shut off so the zero 
reference water can enter the analyzer in its place. Allow the analyzer to run on zero 
reference water for approximately 10 minutes.
3. When the readings are stable, set the zero reference.
a. Enter the SETUP menu.
b. Press the DOWN ARROW key until CAL ZERO is displayed.
c. Press ENTER to display the current measured value. 
d. Press ENTER to force the value to zero.
4. Prepare a chlorine standard solution with a value between 3 and 5 mg/L. Determine 
the value of the standard to the nearest 0.01 mg/L.
5. Remove the container of zero reference water and substitute the chlorine standard 
solution. Allow the analyzer to run on the standard solution for approximately 10 
minutes.
6. When the readings are stable, enter the SETUP menu. 
7. Press ENTER when CAL STD is displayed. The current measured value is displayed. 
```

### PDF p41

```text
39
Section 6 Maintenance
DANGER
Multiple hazards. Only qualified personnel should conduct the tasks described in 
this section of the manual.
CAUTION
Chemical exposure hazard. To familiarize yourself with handling precautions, 
dangers and emergency procedures, always review the Material Safety Data Sheets 
prior to handling containers, reservoirs, and delivery systems that contain 
chemical reagents and standards. Protective eye wear is always recommended 
when contact with chemicals is possible.
6.1 Scheduled maintenance 
6.1.1 Replenish the reagents 
One 500-mL bottle each of buffer and indicator solution lasts approximately one month. 
Discard the old containers with any unused contents and install the new bottles as 
described in section 4.1 on page 27. 
6.1.2 Replace the pump tubing
Over a period of time, the clamping action of the pump/valve module will soften the tubing 
and cause it to collapse and obstruct liquid flow. This breakdown is accelerated at high 
temperatures. The following replacement schedules, based on ambient operating 
temperature, are recommended: 
• Below 27 °C (80 °F), replace at six-month intervals.
• Above 27 °C, replace at three-month intervals.
Pump tube replacement procedure:
1. Shut off sample flow to the instrument and set the POWER (I/O) switch to OFF (O).
2. Remove the screws securing the pinch plate to the pump/valve module. Refer to 
section 3.9 on page 24. Loosen in small increments, moving from one screw to the 
other to allow tension to be relieved evenly. Remove the plate.
3. Disconnect the pump tubes from the inlet and outlet fittings and discard the tube 
assemblies.
4. Cut four 2-inch lengths of 1/16-inch ID tubing (white). Install one 1/16-to 1/8-barb 
elbow fittings in one of the 1/16-inch ID tubes (white) and 1/16-inch barb union fittings 
in the three remaining tubes. Although one of the pump tubes is not used for fluid 
flow, it must be included to provide even compression on all four tubes.
5. Install the two screws through the pinch plate and into the pump/valve module. When 
securing the pinch plate, advance the screws in small increments moving from one 
screw to the other so that the plate is drawn down evenly. Tighten until snug, do not 
overtighten.
6. Set the POWER (I/O) switch to ON (I) and restore sample flow through the 
instrument. Allow the instrument to run for approximately one hour to fill the reagent 
lines.
```

### PDF p43

```text
41
Maintenance
6.2 Unscheduled maintenance 
6.2.1 Fuse replacement 
The T, 2.5A, 250V fuse used in this instrument is used for both 115V and 230V operation.
DANGER
Electrocution hazard. Remove power from the instrument when removing or 
installing a fuse.
DANGER
Fire hazard. For continued protection against fire, replace the fuse only with a fuse 
of the same type and rating.
Fuse replacement procedure: 
1. Make sure there is no power supplied to the instrument. the instrument power switch 
does not remove power from the fuses, Power must be disconnected remotely to 
remove power from the fuses. 
2. Remove the customer access cover.
3. Locate the fuse holders (near the terminal strip in the customer wiring compartment). 
Refer to Figure 13 on page 22. 
4. Remove the two fuses (F1 and F2) and replace them with two new fuses with the 
same specifications (T, 2.5A, 250V). Refer to Parts and accessories on page 49. 
5. Reinstall the customer access cover and resupply power.
Table 7  Replacement Tubing Lengths for Figure 21  
Item Description Length (Qty) From... To... Item Number
1 1/8" ID, 1/4" OD 4.5 inches (1) Pump Body Out Colorimeter 4329300
2 0.031" ID, 0.193" OD 7.0 inches (2) Pump Body Out Y-Fitting 4425300
3 1/16" ID, 3/32" OD 2.0 inches (4) Pump Body In Pump Body Out 4271700
4 0.062 ID, 0.125" OD 6.0 inches (2) Reagent Bottle Cap Pump Body In 4207600
5 0.062" ID, 0.125" OD 6.0 inches (2) Reagent Bottle Cap Reagent Vent Fitting 4207600
6  0.062" ID, 0.125" OD 7.0 inches (2) Reagent Bottle Bottom Reagent Bottle Cap 4552400
7 1/8" ID, 1/4" OD 7.0 inches (1) Sample Bypass Tee Pump Body In 4329300
8 1/8" ID, 1/4" OD 1.5 inches Sample Bypass Tee Sample Inlet Fitting 4329300
9 1/4" OD x 0.04 W, Black varies (1) Sample Conditioning Out Case Fitting 3061600
10 1/2" ID varies (1) Instrument Drain Customer Drain (not supplied)
11 0.031" ID, 0.193" OD 3 inches Sample Bypass Tee Drain fitting 4425300
12 0.031" ID, 0.193" OD 1.0 inch (1) Y-Fitting Colorimeter 4425300
13 1/2” ID, 11/16” OD 12 inches Colorimeter Drain Fitting 5410800
Table 8  Drain, air purge, sample-in, and enclosure locations
A Air purge, 0.01 CFM at 20 PSIG max, ¼ in. O.D. tube
B Case drain, ½ in. I.D. tube
C Sample drain, ½ in. I.D. tube
D Sample in, 5 PSIG max, ¼ in. O.D. tube
EEnclosure
```

### PDF p44

```text
42
Maintenance
6.2.2 Clean the instrument enclosure
With the enclosure securely latched, use a soft cloth and a mild detergent to wipe the 
outside of the enclosure. Do not allow moisture to enter the enclosure. 
6.2.3 Clean the colorimeter
The colorimeter measuring cell may collect sediment or develop a film growth on the 
inside walls. Cleaning with an acid solution and a cotton swab on a monthly basis is 
recommended. Depending on sample conditions, it may be necessary to clean the cell 
more often. 
CAUTION 
Chemical exposure hazard. The chemicals used in this procedure may be 
hazardous if inappropriately handled or accidentally misused. Please read all 
warnings on the reagent labels. Protective eye wear is always recommended when 
contact with chemicals is possible.
Colorimeter cell cleaning procedure:
1. Press the MENU key, then press the down ARROW key until the MAINT menu 
appears. Press ENTER.
2. Press the down ARROW key to scroll to the CLEAN option. Press ENTER.
3. Refer to Figure 22 and locate the colorimeter.
4. Remove the rubber plug on the top of the colorimeter assembly.
5. Remove the magnetic stir bar using a bent steel paper clip as a retrieval tool. Refer 
to Figure 22.
6. Wait until CLEAN flashes on the status line of the display, then fill the colorimeter with 
19.2 N Sulfuric Acid Standard Solution (203832).
Note: Lower normality sulfuric acid will NOT be sufficient for cleaning the colorimeter.
7. Allow the sulfuric acid to stand in the colorimeter for 15 minutes.
8. Insert a wooden or paper cotton-tipped swab* into the opening and move it up and 
down with a gentle scrubbing action, cleaning the interior surfaces of the colorimeter 
cell. Clean the stir bar with the cotton swab (Figure 23).
9. Install the stir bar. 
10. Replace the rubber plug on the top of the colorimeter assembly and make sure the 
cover is on the viewing port of the colorimeter. 
11. Press the EXIT key to immediately return to normal operation; the instrument will 
return to normal operation automatically after 60 minutes.
*Do not use a plastic swab when cleaning the colorimeter with sulfuric acid. The the acid will dissolve the plastic. 
```

### PDF p47

```text
45
Section 7 Troubleshooting
In the event the instrument should malfunction, the following troubleshooting guide may 
be used to help isolate the problem. Please contact the nearest Service Center for 
assistance or shipping instructions if the instrument must be returned.
7.1 Troubleshooting guide
Table 9 supplies troubleshooting information for the instrument. After determining the 
symptom and probable cause, perform the corrective action steps in the order given.
Table 9  Troubleshooting guide
Symptom Probable Cause Corrective Action
Display does not light and 
the pump motor is not 
operating
No operating power Check power switch position, fuses, and power cord connections.
Display does not light and 
the pump motor operates. Problem with power supply Replace the main circuit board.
Display lights and the pump 
motor does not operate.
Low operating power Verify the line voltage is within specifications.
Incorrect line voltage selector switch 
setting Check the line voltage selector switch position.
Motor cable not connected to the 
circuit board Check the motor cable connection. 
Defective motor Replace motor.
Zero reading
No Stir Bar Place Stir Bar into Colorimeter 
Pinch Plate thumb screws are not 
fully tightened. Tighten the thumb screws.
Sample is not flowing to the 
instrument. 
Check the sample conditioning and other sample 
supply lines. 
More than one stir bar
Remove the plug from the top of the colorimeter and 
use a flashlight to illuminate the inside of the cell. 
Look into the colorimeter to determine if more than 
one stir bar is inside. Remove excess stir bars.
Sample is overflowing from 
the colorimeter
Drain line clogged or air lock in drain 
line
Clean drain line and/or eliminate air lock from 
drain plumbing. 
Excessive moisture is 
condensing on the 
colorimeter
Temperature differential between 
sample and analyzer environment is 
too large.
When practical, allow the sample temperature to 
warm to room temperature before it enters the 
analyzer.
Low reading Clogged tubing Replace the tubing
```

### PDF p48

```text
46
Troubleshooting
7.2 System alarms 
An alarm message is displayed and the instrument ceases to function normally when a 
System Alarm is activated. Resolve the alarm to resume normal operation.
Table 10 System alarms
Alarm What the Alarm Indicates Alarm Display and Instrument Indication Resolution
EE Error Inability to write to the EE ROM EE ERROR 
Press the EXIT key to restart the instrument. If the 
problem recurs, the main circuit board may need 
to be replaced. 
Call Hach Service.
A2D Error
Reference measurement = 0 
A/D counts
Indicates that the colorimeter is 
reading zero light throughput. So 
it is likely the photo 
detector/analog to digital 
converter is faulty.
A/D ERROR - EXIT TO 
RESTART
Alarm LED is lit
Press the EXIT key to restart the instrument. If the 
problem recurs, there is a problem with the 
colorimeter. The connector between the 
instrument and the colorimeter may not be making 
a proper connection. Remove the colorimeter, 
inspect the connector pins and straighten the pins 
if necessary. Reinstall the colorimeter. If the 
problem remains, replace the colorimeter.
LED 
Failure
The colorimeter’s photo detector 
is reading an extremely low level 
of light for the reference reading 
(less than 100 A/D counts).
LED ERROR - EXIT TO 
RESTART
Alarm LED is lit
Press the EXIT key to restart the instrument. If the 
problem recurs clean the sample cell.
If the problem is not yet resolved, remove the plug 
from the colorimeter’s sample viewing port. You 
should be able to observe a white light. (You must 
wait several minutes from instrument turn on for 
the light to come on.) It will remain on 
continuously thereafter. If the light does not come 
on and the colorimeter has just been removed and 
re-inserted, the colorimeter connector is not 
making a proper connection. Remove the 
colorimeter and inspect the connector pins. If the 
pins are bent, straighten them and reinsert the 
colorimeter. If the problem still remains, replace 
the colorimeter. 
Contact Hach Service.
Motor 
Failure
Indicates that the pump motor’s 
home position flag was not 
detected.
MOTOR ERROR - EXIT 
TO RESTART 
Alarm LED is lit
Press the EXIT key to restart the instrument. If the 
problem recurs, check the following.   If the motor 
does not turn when the instrument is turned on, 
try the following: 
1 Check that the motor is plugged into the main 
circuit board. 
2 Replace the motor. 
3 Replace the main circuit board.
If the motor does run and the motor coupler is 
turning, try the following: 
1 Check that the optical switch is properly 
plugged into the main circuit board and the 
switch is properly located in the chassis.
2 Replace the optical switch.
3 Replace the main circuit board.
SCR Error
The Cycle Motor does not turn off 
at the appropriate time, resulting 
in a short total cycle time.
SCR ERROR - EXIT TO 
RESTART 
Alarm LED is lit
Press the EXIT key to restart the instrument. If the 
problem recurs, replace the main circuit board.
```

### PDF p49

```text
47
Troubleshooting
7.3 Sensor warnings
To view the sensor warnings, use the RECALL WARNINGS function in the alarm menu. To 
clear the warnings use the CLEAR WARNINGS function in the alarm menu.
Table 11 Sensor warnings
Warning What the Alarm Indicates Alarm Display and Instrument Indication Resolution
POWER Power failed. In default condition, this warning is disabled. POWER Inspect wiring and circuit breakers that deliver power to the CL17.
Low Signal Reference measurement is less than 2000 A/D counts. LOWSIG Clean sample cell Replace sample cell
Marginal 
Gain
A calibration resulted in a gain correction 
factor greater than 1.1 or less than 0.9. The 
calibration standard and the value that the 
operator is attempting to input do not match. 
Re-test the calibration standard and perform a 
new calibration on the CL17.
MARG G 
Set CAL Defaults.
Verify standard value.
Recalibrate the instrument.
Marginal 
Zero
A calibration resulted in an offset correction 
factor greater than 0.2 and less than 0.5. MARG Z
Set CAL Defaults.
Verify zero value.
Recalibrate the instrument.
Marginal 
Offset
A high offset count was measured with the 
LED off. Usually caused by light leaks. MARG 0
Verify the colorimeter end caps 
are firmly screwed in place. 
Check for light leaks.
```
