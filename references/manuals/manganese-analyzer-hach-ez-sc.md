# Hach EZ sc 系列在线锰分析仪（EZ1025sc / EZ2725sc）手册摘录（英文原版 + 中文整理）

- 主源手册：Hach《EZ-series User Manual》，文档号 `DOC023.52.90633`（文件 `DOC0235290633_9ed.pdf`），`02/2025, Edition 9`，英文，PDF 共 58 页；制造商 `AppliTek NV/SA`，经销商/发布方 `Hach Lange GmbH / Hach Company`。
- 主源官方 URL：https://cdn.hach.com/7FYZVWYB/at/mbgvnkcs46jftpxx4992h34/DOC0235290633_9ed.pdf
- 型号/参数官方补充资料（同属 Hach EZ sc 系列，仅用于型号、量程、试剂与维护信息，不引入第二套故障表）：
  - Hach《EZ sc Series Manganese Analyzers - EZ1025sc and EZ2725sc》技术数据表，`DOC053.53.35366.Jul26`，英文，6 页，官方 URL https://cdn.hach.com/7FYZVWYB/at/55v54k4jkbv5gh63v79vkhnp/DOC0535335366-EZ-sc-Manganese.pdf
  - Hach《EZ2725sc Manganese, Total Analyzer》方法/试剂表，`DOC312.53.94563`，`04/2026, Edition 3`，英文，8 页，官方 URL https://cdn.hach.com/7FYZVWYB/at/qwx628nggvghjc6qkvn393hm/DOC3135394563_2ed.pdf
- 来源性质：三份均为 `cdn.hach.com` 托管的 Hach 官方公开 PDF（`official_pdf`）；2026-12-31 下载核对。主源手册为全系列通用操作手册（EZ-series，涵盖 EZ 1000/EZ 2000 等在线比色分析仪平台），第 9 节“Troubleshooting”位于印刷页 51–52（PDF p53–54），给出 12 条错误/警告消息、可能原因和纠正措施。
- 覆盖范围：只收 Hach EZ sc 系列在线锰分析仪本体：`EZ1025sc`（溶解锰，Manganese）与 `EZ2725sc`（总锰，Manganese, total）及手册实际所列分析仪侧组成（分析面板/反应测量池、光度计、搅拌器、微型泵/蠕动泵/阀/分配器（按配置）、样品/试剂/标液/清洗液/排液管路、触摸屏与数据面板、模拟量/继电器/通信接口、机柜与内置稀释单元（选配）、标准溶液/试剂套件 APPC1025 系列、EZ2003 Total Manganese Nitric Solution 等）。
- 故障表口径：只纳入主源手册第 9 节中适用于比色法在线分析仪的 10 条消息（`9-r1` 分析结果不稳定拆分出 7 个原因/处置动作，其余 9 条各 1 个原因，共 16 个 cause_key/16 条原因），合并为 12 条故障条目/16 条原因；`9-r3 Sensor pH/mV error` 与 `9-r4 Titration error` 以及第 8 节电极/滴定相关维护项属 EZ 平台 pH/滴定型号，不是 EZ1025sc/EZ2725sc 比色法锰分析仪本体，仅作边界不立条。
- 边界：不并入控制器/变送器主机（如 SC4500 外部控制器/显示主机、PLC、控制柜）、选配外置样品预处理/过滤/多流路 Moduplex 阀组/外置溢流杯/采样泵及外置采样系统、外置清洗/反冲洗/加药/投加系统；不并入便携式/实验室锰分析仪、试纸/试剂盒、比色管、实验室分光光度计/比色计、原子吸收/ICP/ICP-MS、离子色谱、其他参数分析仪（铁/铝/硬度/碱度/硅酸盐/氟化物/钠/磷酸盐/总磷/氨氮/硝酸盐/亚硝酸盐/总氮/COD/TOC/余氯/浊度/悬浮物/溶解氧/pH/ORP/电导率等）；不跨品牌/跨型号/跨原理套量程、精度、试剂、维护周期、阈值或故障原因；不改其他系列/目录/faults/tests/docs。
- 型号与主要参数（以型号技术数据表 DOC0535335366 为准，仅适用 EZ1025sc/EZ2725sc，不当作其他品牌/型号通用值）：

### EZ1025sc（溶解锰，Manganese）
- 测量变量/单位：`Manganese`（溶解锰）；单位以手册/界面实际为准，技术数据表与试剂表列 `mg/L Mn`（方法表另列 ppm、ppb、µg/L）。
- 量程（技术数据表 p2）：`No Dilution` 0.002 - 0.1 mg/L Mn、0.005 - 0.25 mg/L Mn、0.005 - 0.5 mg/L Mn、0.01 - 1 mg/L Mn；`Internal Dilution` 0.05 - 5、0.1 - 10、0.25 - 25、0.5 - 50、0.75 - 75、1 - 100 mg/L Mn。LOD 对应：无稀释 0.002/0.005/0.005/0.01 mg/L；内稀释 0.05/0.1/0.25/0.5/0.75/1 mg/L。
- 测量方法：`Colorimetric`（比色法）；方法表同系列总锰为甲醛肟比色法、450 nm（技术数据表仅写 Colorimetric，不把总锰方法表波长套到达标未写的溶解锰型号上）。
- 精度：`Better than 2% full scale range for standard test solutions`。
- 周期时间：无稀释 `Default: 10 min. Continuous: 10 min.`；内稀释 `Default: 15 min. Continuous: 13 min.`（照录数据表）。
- 电源：`100 - 240 VAC, 50/60 Hz`，`Max. power consumption: 120 VA`。
- 自动清洗/校准/验证：自动清洗、自动两点校准（offset 或 slope）、自动验证，频率可编程（6 小时/12 小时/每日/每周）；试剂更换时建议校准。
- 环境/样品：环境温度 10 - 30 °C ±4 °C，湿度 5 - 95% 非冷凝；试剂保存 10 - 30 °C；样品温度 5 - 30 °C；样品压力由外部溢流容器（对大气开放）；样品流量 100 - 300 mL/min；样品质量最大颗粒 100 µm、< 0.1 g/L、浊度 < 50 NTU；仪表空气无油干燥，压力 0.2 - 0.5 bar；排液对大气、通气，最小 Ø32 mm；接地 < 1 Ω、> 2.5 mm²；模拟输出有源 0 - 20 mA（或 4 - 20 mA）、最大负载 500 Ω、标准 4 路/可选 8 路；数字输出 Profibus DP 或 Modbus RTU；防护 IP44；尺寸 740 x 500 x 340 mm；重量最大 35 kg。

### EZ2725sc（总锰，Manganese, total）
- 测量变量/单位：`Manganese, total`（总锰）；`mg/L Mn(T)`（技术数据表/方法表；方法表另列 mg/L default、ppm、ppb、µg/L）。
- 量程（技术数据表 p3）：`No Dilution` 0.02 - 1 mg/L Mn(T)、0.004 - 0.1 mg/L Mn(T)、0.01 - 0.25 mg/L Mn(T)、0.01 - 0.5 mg/L Mn(T)；`Internal Dilution` 0.1 - 5、0.2 - 10、0.5 - 25 mg/L Mn(T)。LOD：无稀释 0.02/0.004/0.01/0.01 mg/L；内稀释 0.1/0.2/0.5 mg/L。
- 测量方法（方法表 p1）：`Formaldoxime colorimetric method`；测量波长 `450 nm`；参数 `Manganese, Total`；单位 `mg/L (default); ppm, ppb, µg/L`；精度 `Better than 2% full scale range for standard test solutions`（技术数据表补充：0.004 - 0.1 mg/L 为 better than 3% of full scale，其余量程 better than 2%）。
- 周期时间：无稀释 `Default: 30 min. Continuous: 27 min.`；内稀释 `Default: 30 min. Continuous: 30 min.`。
- 电源：`230 VAC, 50/60 Hz`，`Max. power consumption: 240 VA`（订购信息另列 220/110 VAC）。
- 自动清洗/校准/验证：自动清洗、自动两点校准、自动验证，频率 6 小时/12 小时/每日/每周可编程；试剂更换时建议校准。
- 环境/样品：环境温度 10 - 30 °C ±4 °C、5 - 95% RH 非冷凝；试剂保存 10 - 30 °C；样品温度 10 - 30 °C；样品压力由外部溢流容器（对大气开放）；流量 100 - 300 mL/min；颗粒最大 100 µm、< 0.1 g/L、浊度 < 50 NTU；仪表空气无油干燥 0.2 - 0.5 bar；数字输出无，可选 Modbus (TCP/IP, RTU)、Profinet、Profibus DP、EtherNet/IP；模拟输出/防护/IP/尺寸/重量同表列。
- 试剂与维护（方法表 p1、p3、p7；型号数据表 p5–6）：方法表建议 `replace the reagents, stock and standard solution at 28-day intervals unless specified differently`；不要混合新旧试剂，更换容器内试剂/标液/去离子水时先倒空、按当地法规处置、冲洗容器后加入新配试剂；EZ2725sc 推荐清洗液为 `0.5 M hydrochloric acid (HCl) solution`（方法表 p7，默认不启用自动清洗）。数据表列 EZ sc 清洗频率 6h/12h/日/周；校准频率 6h/12h/日/周，并建议更换试剂时校准。维护计划（主源手册 Table 10，印刷页 39–40）：1 天/7 天查看活动报警；7 天/30 天泄漏与故障检查；7 天/30 天试剂准备与更换；90 天清洁分析仪部件；90 天清洁排液管；365 天更换蠕动泵管；按需更换分配器注射器/阀/管路/电极（电极项属平台 pH/滴定型号，不适用本比色型号）、用双蒸水校准光度计、更换微型泵单向阀、更换保险丝。
- 试剂/备件（数据表 p5–6）：`1279142 Manganese Standard Solution, 1000 mg/L`；`APPC1025-01 EZ1025 Manganese Buffer Solution`、`APPC1025-02 EZ1025 Manganese Color Solution`、`APPC1025-03 EZ1025 Manganese Reducing Reagent`、`APPC1025-04 EZ1025 Manganese EDTA Solution`；EZ2725sc 另 `APPC2003-05 EZ2003 Total Manganese Nitric Solution`。不套用其他品牌/型号试剂。
- 安全摘录（主源手册与型号方法表原文要点）：仅允许合格人员执行安装、维护和故障排除；安装于室内、非危险、无腐蚀性流体、清洁干燥通风温控环境，不直射阳光/热源；可燃试剂时远离热源火花明火、禁止吸烟饮食、使用局部排风/防爆电器与照明、防静电；进入分析仪前必须断电；维护前断电，运动部件夹手风险禁止触碰；化学品暴露风险须穿戴劳保、查阅当前 SDS/MSDS、化学品和废液按当地/区域/国家法规处置；使用认证公司试剂，不混合新旧试剂，旧试剂先按法规处置；更换玻璃组件（注射器等）防止割伤；更换保险丝前断电，必须使用同类型同电流规格，先查熔断原因（F3 1A、F4 3.15/4 A、F5 500 mA）；样品/溢流/排液/排气管道对大气开放、不得加背压，排液管保持向下坡度，不可浸没/堵塞；仪表空气必须干燥无油；如使用易燃试剂按手册额外防火要求执行。
- 安全门固定引 CJJ 60-2011 3.2.5 与 3.1.6，并在故障 YAML safety 中绑定本手册适用安全说明。

## 1. 章节结构（主源手册目录）
Section 1 Legal information (p3)；Section 2 Specifications (p5–6)；Section 3 General information / Safety / Intended use / Product overview (p7–12)；Section 4 Installation (p13–28)；Section 5 User interface and navigation (p29–30)；Section 6 Startup (p31–34)；Section 7 Operation (p35–38)；Section 8 Maintenance (p39–50)；Section 9 Troubleshooting (p51–52)；Section 10 Replacement parts and accessories (p53–54)。

## 2. 第 9 节 Troubleshooting 逐行清单（A2）
编号规则：`9-r<行号>`（按主源手册印刷页 51–52 的 Error/Warning message 行编号）。主源手册共列出 12 条错误/警告消息；其中 `9-r3 Sensor pH/mV error`、`9-r4 Titration error` 属 EZ 平台 pH/滴定型号，不适用于 EZ1025sc/EZ2725sc 比色法锰分析仪，仅作边界不立条。其余 10 条入线，`9-r1 Analysis results are unstable` 含 7 个并列可能原因/纠正措施，拆为 7 条 cause；其余 9 条各 1 条 cause：共 `16` 个 cause_key。

| cause_key | 错误/警告消息（原文） | 可能原因（原文） | 纠正措施（原文） | 页码 | 是否入线 |
|---|---|---|---|---|---|
| `9-r1a` | Analysis results are unstable | Micropump is defective | Make sure the reagents are dosed correctly and there is no air in the tubing. | p51 | active |
| `9-r1b` | Analysis results are unstable | Peristaltic pump is defective | Make sure that the drain and sample pump are operating correctly. | p51 | active |
| `9-r1c` | Analysis results are unstable | Valve is defective | Make sure that the valves (sample, REF1, REF2, clean) are operating correctly. | p51 | active |
| `9-r1d` | Analysis results are unstable | Stirrer is defective | Examine if there is a magnetic stirrer bar in the analysis vessel and if the solution is stirred during analysis. | p51 | active |
| `9-r1e` | Analysis results are unstable | Dispenser is defective | Make sure that the dispenser piston is filled with liquid and that there is no air in the tubing. | p51 | active |
| `9-r1f` | Analysis results are unstable | The position of tubes in the analysis vessel is not correct | Examine the position of the tubing in the analysis vessel. Make sure that the drain tubing is at the back side of the analysis vessel and in the ringlets. Other tubing should be above the liquid level. | p51 | active |
| `9-r1g` | Analysis results are unstable | The reagents have expired. | Prepare a new set of reagents when the reagent bottles are empty. Flush/Prime all tubing before a measurement is started. | p51 | active |
| `9-r2` | E-stop/ Reinitialize the dispenser! | When Emergency stop is pushed, the dispenser stops and must be started again. | Examine the dispenser. Push F2 > Dispenser to start the dispenser again. | p51 | active |
| `9-r3` | Sensor pH/mV error | The pH or mV electrode are defective or not connected. | Examine if the electrode is connected correctly. Examine the electrolyte level in the electrode, refill if necessary. | p51 | boundary（pH 电极不适用比色法锰分析仪） |
| `9-r4` | Titration error | The titration did not measure an EP or the maximum amount of titration solution was added without getting an endpoint pH or mV. | Examine if sample solution goes into the vessel. Examine if the dispenser is filled. Make sure that the sensing part of the electrode is fully in the sample. Make sure that the electrode is filled with electrolyte solution. Examine the level of reagents and titrant solution. Fill if necessary. | p51 | boundary（滴定型号不适用比色法锰分析仪） |
| `9-r5` | Result alarm | The measured result is too high or lower than the set values in the results (F5 > Software > Results > Alarm). | Identify if the previous calibration measured correctly (slope ok?). Make sure that the sample concentration is correct. Identify if the vessel is clean. Clean if necessary. | p51 | active |
| `9-r6` | Sample alarm | No sample found in the analysis vessel at the start of the analysis. | Examine if there is sample in the sample line. Make sure that there is not a blockage in the tubing. Make sure that the valves are operating correctly. Examine if the pinch valve tubing has a leakage or does not stay closed. Make sure that there is sufficient sample in the vessel and the photometer operates correctly. | p52 | active |
| `9-r7` | Dispenser alarm | Dispenser is defective | Examine the dispenser. Push F2 > Dispenser to start the dispenser again. | p52 | active |
| `9-r8` | Event alarm (No air pressure) | There is no pressurized air. | Examine if the pressurized air is connected and set to on. | p52 | active |
| `9-r9` | DI Alarm (No air pressure, flow alarm) | The external components are defective (e.g., flow sensor, air pressure sensor) | Examine the connection and status of the components. | p52 | active |
| `9-r10` | Calculation alarm | There is a mistake in the programming of the calculation result or when the infinite result was measured (divide by 0). | Examine the calculation formulas and the measurement (AI). | p52 | active |
| `9-r11` | No stream selected | The method was started with no streams selected in the automatic sequence. | Push F1 > Method > Playlist > Automatic sequence and select one or more stream for the method. | p52 | active |
| `9-r12` | Battery discharged | The battery in the display is discharged. Time and date settings can be lost when power is removed. | Replace the battery in the display. Refer to Figure 6 on page 19. | p52 | active |

统计：纳入 active 的 cause_key = 16（r1a–r1g 7 条 + r2/r5/r6/r7/r8/r9/r10/r11/r12 9 条），边界 2 条（r3/r4）。按故障条目合并为 12 条 / 16 条原因：unstable-fluidics 4（r1a/r1b/r1c/r1e）、unstable-stirrer-tubing 2（r1d/r1f）、unstable-reagents 1（r1g）、estop-dispenser 1（r2）、result-alarm 1（r5）、sample-alarm 1（r6）、dispenser-alarm 1（r7）、air-pressure-event 1（r8）、di-alarm 1（r9）、calculation-alarm 1（r10）、no-stream-selected 1（r11）、battery-discharged 1（r12）。

## 3. 与近期 active 系列差异/阈值/传感器/疑点
- 近期 active 系列包括 `iron-analyzer-eh-ca80fe`（E+H CA80FE，湿化学光度比色法，172 页完整中文手册）、`hardness-analyzer-eh-ca80ha`、`silica-analyzer-eh-ca80si` 等；本线为 Hach EZ sc 比色平台，故障表为消息/现象级表（共 10 条可比色型号适用的消息、16 个原因/措施），不是 E+H CA80 诊断代码表，不借 CA80FE 的诊断代码、量程、维护周期、试剂牌号或数值。
- 与 E+H 平台主要差异：Hach EZ sc 无 4–20 mA 错误电流 21.5 mA / NAMUR NE43 参数，数字输出型号间不同（EZ1025sc 表列 Profibus DP/Modbus RTU；EZ2725sc 表列无、可选 Modbus TCP/IP、RTU、Profinet、Profibus DP、EtherNet/IP）；EZ1025sc 电源 100–240 VAC 50/60 Hz 最大 120 VA、EZ2725sc 230 VAC 最大 240 VA；EZ1025sc 无稀释默认/连续测量 10 min，EZ2725sc 无稀释默认 30 min/连续 27 min；EZ1025sc 样品温度 5–30 °C，EZ2725sc 10–30 °C；防护 IP44、重量最大 35 kg、尺寸 740×500×340 mm；量程与 LOD 各档详见数据表摘录 p2–3，不跨档/跨型号混写。
- 疑点裁定：主源手册为 EZ-series 通用用户手册（不逐字写 manganese 型号名），型号/参数身份由 Hach 官方 EZ sc 锰数据表 `DOC0535335366` 与 EZ2725sc 方法/试剂表 `DOC3135394563_2ed` 证明同属 EZ sc 系列，且主源手册产品概述覆盖 EZ 1000/EZ 2000 在线比色平台、第 9 节故障表适用于比色法 EZ 分析仪；故以 `manganese-analyzer-hach-ez-sc` 一条线收录 EZ1025sc/EZ2725sc，以主源手册第 9 节为故障表唯一来源，型号表/方法表仅补型号量程、试剂、维护和安全，不另造故障原因。`9-r3 Sensor pH/mV error`、`9-r4 Titration error`、Section 8 电极校准/更换/滴定相关维护属 EZ 平台其他型号，作边界不立条；`Result alarm` 中“too high or lower than set values”按原文保留，不补造报警上下限数值；`Calculation alarm` 按原文（计算公式/除零）保留；`No stream selected` 用原文选择 stream 操作；电池更换断电与防静电按手册通用安全执行。
- 手册未给各量程报警默认阈值、试剂/标液有效期具体天数（方法表只给 28-day 建议）、泵管/单向阀具体寿命小时数、保险丝更换周期等，不补造；问题无法定位时联系 Hach 服务。

---

## 4. 主源手册原文（Hach EZ-series User Manual，DOC0235290633_9ed.pdf，PDF p1–p58 逐页照录）

> 以下英文原文由 pymupdf 从 Hach 官方 PDF 逐页抽取；quote 以本段原文去空白后比较，中文解释见上文与故障 YAML。

### UM PDF p1

DOC023.52.90633
EZ-series
User Manual
02/2025, Edition 9

### UM PDF p2



### UM PDF p3

Table of Contents
Section 1  Legal information..............................................................................................................3
Section 2  Specifications.................................................................................................................... 5
Section 3  General information......................................................................................................... 7
3.1  Safety information........................................................................................................................ 7
3.1.1  Use of hazard information................................................................................................... 7
3.1.2  Precautionary labels............................................................................................................ 7
3.1.3   Icons used in illustrations .................................................................................................. 9
3.1.4  Chemical and biological safety............................................................................................ 9
3.1.5  Ozone precautions.............................................................................................................. 9
3.2  Intended use................................................................................................................................ 9
3.3  Product overview........................................................................................................................10
3.4  Product components.................................................................................................................. 11
Section 4  Installation........................................................................................................................ 13
4.1  Installation guidelines................................................................................................................. 13
4.2  Analyzer dimensions.................................................................................................................. 14
4.3  Mechanical installation............................................................................................................... 14
4.3.1  Attach the instrument to a wall.......................................................................................... 14
4.3.2  Open the analyzer door.....................................................................................................16
4.4  Electrical installation...................................................................................................................17
4.4.1  Electrostatic discharge (ESD) considerations................................................................... 17
4.4.2  Electrical access................................................................................................................17
4.4.3  Connect to AC power........................................................................................................ 19
4.4.4  Connect the signal and control cables.............................................................................. 21
4.4.5  Modbus connection (optional)........................................................................................... 21
4.4.5.1  Modbus TCP/IP........................................................................................................ 22
4.4.5.2  Modbus RS232/485..................................................................................................22
4.5  Plumbing.................................................................................................................................... 23
4.5.1  Sample line guidelines...................................................................................................... 23
4.5.2  Drain line guidelines.......................................................................................................... 24
4.5.3  Vent line guidelines........................................................................................................... 25
4.5.4  Plumb the analyzer............................................................................................................25
4.5.5  Install the bottles............................................................................................................... 27
Section 5  User interface and navigation......................................................................................29
Section 6  Startup............................................................................................................................... 31
6.1  Do a test on the components..................................................................................................... 31
6.2  Do an input/output signal test.....................................................................................................32
6.3  Prime the reagents..................................................................................................................... 33
Section 7  Operation.......................................................................................................................... 35
7.1  Select the user level................................................................................................................... 35
7.2  Method overview........................................................................................................................ 35
7.3  Software emergency stop.......................................................................................................... 36
7.4  View data................................................................................................................................... 36
7.5  Do a calibration.......................................................................................................................... 36
7.6  Do a clean cycle......................................................................................................................... 37
7.7  Remote control........................................................................................................................... 37
7.8  Analyzer settings........................................................................................................................ 37
Section 8  Maintenance.....................................................................................................................39
8.1  Maintenance schedule............................................................................................................... 39
8.2  Show the active alarms.............................................................................................................. 40
1

### UM PDF p4

8.3  Examine for leaks and malfunctions.......................................................................................... 40
8.4  Prepare and replace the reagents..............................................................................................40
8.5  Examine and clean the electrode............................................................................................... 41
8.6  Calibrate the pH electrode......................................................................................................... 41
8.7  Calibrate the analyzer................................................................................................................ 41
8.8  Clean the analyzer components.................................................................................................41
8.9  Clean the drain tubing................................................................................................................ 42
8.10  Replace the peristaltic pump tubing......................................................................................... 42
8.11  Replace the dispenser syringe................................................................................................. 44
8.12  Replace the dispenser valve.................................................................................................... 45
8.13  Replace the tubing................................................................................................................... 46
8.14  Replace the electrodes............................................................................................................ 46
8.15  Calibrate the photometer with bi-distilled water....................................................................... 46
8.16  Replace the micropump duckbills............................................................................................ 47
8.17  Replace the fuses.................................................................................................................... 48
8.18  Shut down the analyzer............................................................................................................48
Section 9  Troubleshooting..............................................................................................................51
Section 10  Replacement parts and accessories........................................................................53
Table of Contents
2

### UM PDF p5

Section 1 Legal information
Manufacturer: AppliTek NV/SA
Distributor: Hach Lange GmbH
The translation of the manual is approved by the manufacturer.
3

### UM PDF p6

Legal information
4

### UM PDF p7

Section 2 Specifications
Specifications are subject to change without notice.
Table 1  General specifications
Specification
Details
Dimensions (W x H x D) 460 × 688 × 340 mm (18.11 × 27.09 × 13.39 in.)
Enclosure
Enclosure rating: IP44; indoor use only
Enclosure material: ABS, PMMA and coated steel
Weight
25 to 40 kg (55 to 88 lb) (based on analyzer model)
Power requirements
110–240 VAC ±10%, 50/60 Hz1
Power consumption
150 VA maximum1
Installation category
II
Pollution degree
2 
Operating temperature
10 to 30 °C (50 to 86 °F); 5 to 95% relative humidity, non-condensing, non-corrosive
Storage temperature
-20 to 60 °C (-4 to 140 °F), ≤ 95% relative humidity, non-condensing
Instrument air feed
Dry and oil free according to ISA-S7.0.01-1996 quality standard for instrument air
Minimum pressure: 6 bar (600 kPa or 87 PSI)
Demineralized water
For rinsing and/or dilution
Drain
Atmospheric pressure, vented, minimum Ø 64 mm
Earth connection
Dry and clean grounding pole with low impedance (< 1 Ω) with an earth cable of > 2.5 mm2
(13 AWG)
Analog inputs
Electrodes, temperature, conductivity, colorimeter
Analog outputs
Two to four 4–20 mA; maximum load: 500 Ω, galvanically isolated2
Digital inputs
Four digital inputs: remote start/stop (potential-free contact) (optional)
Digital outputs
Four potential-free digital outputs (FCT) to control internal valves/pumps; 24 VDC
Four powered digital outputs to control external vavles/pumps; 24 VDC, 500 mA
Communication
USB port for data transfer
Optional: Ethernet, Modbus
Relay
Five power relays (PCT), contact loading maximum 24 VDC, 0.5 A (resistive load)
Five potential free contact (FCT), maximum loading 24 VDC, 0.5 A (resistive load)
Ethernet connection
Controller: Intel 82551ER
Transfer rate: 10/100 Mbps
Connector: RJ45 twisted pair (10 Base T / 100 Base T)
Cables: S/STP (category 5)
Alarms
Malfunctioning alarm (potential free contact)
User interface
IP65 flat color TFT touch screen (5.7 in.)
Ethernet 10 M (RJ45) NE 2000 compatible, Compact flash slot
System clock
Battery life 4 years (approximately)
Certifications
CE, ETL certified to UL and CSA safety standards, UKCA
Warranty
USA: 1 year, EU: 2 years
1 Power requirements and consumption are based on the analyzer model, refer to the analyzer serial number
plate for detailed information.
2 Optional modules are available to add a maximum of 10 analog outputs to the analyzer.
5

### UM PDF p8

Table 2  Ethernet configuration (optional)
Specification
Description
Connection
Remote TCP/IP server
IP address
192.168.10.1803
Service port
502 
Modbus point type
40001–...
Read/write protocol
Holding register
Table 3  RS232/485 configuration (optional)
Specification
Description
Baud rate
9600 
Parity
None
Data bits
8 (word length)
Stop bits
1 
Protocol
None
Modbus point type
40001–40100 (holding register)
Transmission mode
RTU
Device ID (default)
1 
3 Standard value, user-programmable
Specifications
6

### UM PDF p9

Section 3 General information
In no event will the manufacturer be liable for damages resulting from any improper use
of product or failure to comply with the instructions in the manual. The manufacturer
reserves the right to make changes in this manual and the products it describes at any
time, without notice or obligation. Revised editions are found on the manufacturer’s
website.
3.1 Safety information
The manufacturer is not responsible for any damages due to misapplication or misuse of
this product including, without limitation, direct, incidental and consequential damages,
and disclaims such damages to the full extent permitted under applicable law. The user is
solely responsible to identify critical application risks and install appropriate mechanisms
to protect processes during a possible equipment malfunction.
Please read this entire manual before unpacking, setting up or operating this equipment.
Pay attention to all danger and caution statements. Failure to do so could result in serious
injury to the operator or damage to the equipment.
If the equipment is used in a manner that is not specified by the manufacturer, the
protection provided by the equipment may be impaired. Do not use or install this
equipment in any manner other than that specified in this manual.
3.1.1 Use of hazard information
D ANG ER
 
Indicates a potentially or imminently hazardous situation which, if not avoided, will result in death
or serious injury.
WA RNI N G
 
Indicates a potentially or imminently hazardous situation which, if not avoided, could result in
death or serious injury.
CA U T ION
 
Indicates a potentially hazardous situation that may result in minor or moderate injury.
N O TIC E
 
Indicates a situation which, if not avoided, may cause damage to the instrument. Information that
requires special emphasis.
3.1.2 Precautionary labels
Read all labels and tags attached to the instrument. Personal injury or damage to the
instrument could occur if not observed. A symbol on the instrument is referenced in the
manual with a precautionary statement.
This is the safety alert symbol. Obey all safety messages that follow this symbol to avoid potential injury. If on the
instrument, refer to the instruction manual for operation or safety information.
This symbol indicates the need for protective eye wear.
This symbol indicates the need for protective gloves.
7

### UM PDF p10

This symbol indicates the need for safety footwear.
This symbol indicates the need for protective clothing.
This symbol identifies a risk of chemical harm and indicates that only individuals qualified and trained to work with
chemicals should handle chemicals or perform maintenance on chemical delivery systems associated with the
equipment.
This symbol indicates that a risk of electrical shock and/or electrocution exists.
This symbol indicates that the marked item can be hot and should not be touched without care.
This symbol indicates that a risk of fire is present.
This symbol identifies the presence of a strong corrosive or other hazardous substance and a risk of chemical harm.
Only individuals qualified and trained to work with chemicals should handle chemicals or perform maintenance on
chemical delivery systems associated with the equipment.
This symbol indicates the presence of a harmful irritant.
This symbol indicates that the marked item should not be opened during operation.
This symbol indicates that the marked item should not be touched.
This symbol indicates a potential pinch hazard.
This symbol indicates that the object is heavy.
This symbol indicates the presence of devices sensitive to Electro-static Discharge (ESD) and indicates that care
must be taken to prevent damage with the equipment.
This symbol indicates that the marked item requires a protective earth connection. If the instrument is not supplied
with a ground plug on a cord, make the protective earth connection to the protective conductor terminal.
Electrical equipment marked with this symbol may not be disposed of in European domestic or public disposal
systems. Return old or end-of-life equipment to the manufacturer for disposal at no charge to the user.
General information
8

### UM PDF p11

3.1.3 Icons used in illustrations
Manufacturer
supplied parts
User supplied parts
Look
Do steps in reverse
order
Use fingers only
Use two people
3.1.4 Chemical and biological safety
D ANG ER
 
Chemical or biological hazards. If this instrument is used to monitor a treatment process
and/or chemical feed system for which there are regulatory limits and monitoring
requirements related to public health, public safety, food or beverage manufacture or
processing, it is the responsibility of the user of this instrument to know and abide by any
applicable regulation and to have sufficient and appropriate mechanisms in place for
compliance with applicable regulations in the event of malfunction of the instrument.
3.1.5 Ozone precautions
CA U T ION
 
Ozone inhalation hazard. This instrument produces ozone that is contained within the
equipment, specifically within the internal plumbing. The ozone could be released under
fault conditions.
It is recommended to plumb the exhaust gas port to a fume hood or to the building
exterior in accordance with local, regional and national requirements.
Exposure to even low concentrations of ozone can damage delicate nasal, bronchial and
pulmonary membrane. In sufficient concentration, ozone can cause headaches,
coughing, eye, nose and throat irritation. Immediately, move the victim to uncontaminated
air and seek first aid.
The type and harshness of symptoms are based on the concentration and exposure time
(n). Ozone poisoning includes one or more of the symptoms that follow.
•
Irritation or burning of the eyes, nose or throat
•
Lassitude
•
Frontal headache
•
Sensation of sub-sternal pressure
•
Constriction or oppression
•
Acid taste in mouth
•
Asthma
In case of more severe ozone poisoning, the symptoms can include dyspnea, cough,
choking sensation, tachycardia, vertigo, lowering of blood pressure, cramping, chest pain,
and generalized body pain. Ozone can cause a pulmonary oedema one or more hours
after exposure.
3.2 Intended use
The Hach EZ-series analyzers are intended for use by individuals who measure multiple
water quality parameters in samples from industrial and environmental applications. The
Hach EZ-series analyzers do not treat or alter water and are not used to control
procedures.
General information
9

### UM PDF p12

3.3 Product overview
N O TIC E
 
Perchlorate Material—Special handling may apply. Refer to www.dtsc.ca.gov/perchlorate. This
perchlorate warning applies only to primary batteries (provided singly or installed on this
equipment) when sold or distributed in California, USA.
The Hach EZ-series analyzers are on-line analyzers that measure one or multiple
parameters in water samples from industrial and environmental applications. Refer to 
Figure 1.
The sample line moves the sample into the analyzer. The analyzer uses pumps, valves
and syringes to move the sample and reagents to the measuring cell on the analytics
panel. When the measurement cycle is complete, the analyzer discards the sample
through the drain line. The analysis results shows on the display of the data processing
panel. The data processing panel controls and configures the analyzer. The data
processing panel saves the analyzer data (i.e., trends , alarms, analysis results and data
log files).
A set of reagent bottles is supplied with the analyzer to hold the reagent and solutions.
Sample preconditioning could be necessary based on the analysis technology. Optional
sample preconditioning panels are available for the sample line.
There are different analyzer series available with different measurement technology and
measured parameters:
•
EZ 1000 series—On-line colorimetric analyzers for general water analysis (chemical
parameters) and nutrient analysis (i.e., nitrate, phosphate, ammonia)
•
EZ 2000 series—On-line colorimetric analyzers with digestion for general water
analysis (chemical parameters) and nutrient analysis (i.e., nitrate, phosphate,
ammonia)
•
EZ 3000 series—On-line ion-selective (ISE) analyzers for general water analysis
•
EZ 4000 series—On-line titrimetric analyzers for general water analysis (chemical
parameters)
•
EZ 5000 series—Multiparametric on-line titrimetric analyzers for general water
analysis (chemical parameters)
•
EZ 6000 series—On-line voltammetry analyzers for heavy/trace metal analysis (e.g.,
Ag, As, Cr, Hg, Pb, Se)
•
EZ 7x00 serires—On-line analyzers for industrial applications (e.g, COD, TOC, Total
Nitrogen, Total Phosphorus, volatile fatty acids FOS/TAC, influent toxicity,
international bitternes units, Adenosine Triphospahte)
The EZ-analyzer has different options such as: Sample detection, level detection for
reagent bottles, remote Start/Stop, auto-validation, auto-calibration, auto-cleaning,
RS232 and Modbus.
General information
10

### UM PDF p13

Figure 1  Product overview
1   Electrical connectors and plumbing
access ports
4   USB port for data transfer
7   Door lock for electrical compartment
2   EZ analyzer
5   Keypad and display
8   Analysis panel cover
3   M20 cable gland for power cord
6   Analyzer door
3.4 Product components
Make sure that all components have been received. Refer to Figure 2. If any items are
missing or damaged, contact the manufacturer or a sales representative immediately.
General information
11

### UM PDF p14

Figure 2  Product components
1   EZ analyzer
5   Lock washer, M8 (4x)
9   Power cord (EU)
2   Power cord (USA and Canada)
6   Flat washer, M8 (4x)
10   Key for electrical compartment
3   Mounting brackets (2x)
7   Tube fittings and ferrules4
4   Hex bolt, M8 × 16 (4x)
8   Reagent and solution bottles4
4 Quantity and type is based on the supplied analyzer.
General information
12

### UM PDF p15

Section 4 Installation
D AN G ER
 
Multiple hazards. Only qualified personnel must conduct the tasks described in this
section of the document.
4.1 Installation guidelines
W ARN I NG
 
Fire hazard. The user is responsible to make sure that sufficient precautions are taken
when the equipment is used with methods that use flammable liquids. Make sure to obey
correct user precautions and safety protocols. This includes, but is not limited to, spill
and leak controls, proper ventilation, no unattended use, and that the instrument is never
left unattended while power is applied.
C A UT IO N
 
Chemical exposure hazard. Obey laboratory safety procedures and wear all of the
personal protective equipment appropriate to the chemicals that are handled. Refer to
the current safety data sheets (MSDS/SDS) for safety protocols.
C A UT IO N
 
Chemical exposure hazard. Dispose of chemicals and wastes in accordance with local,
regional and national regulations.
•
Install the analyzer indoors, in a non-hazardous environment.
•
Install the analyzer in an environment that is protected from corrosive fluids.
•
Install the analyzer in a clean, dry, well-ventilated and temperature-controlled
location.
•
Install the analyzer as near to the sampling point as possible.
•
Do not install the analyzer in direct sunlight or near a heat source.
•
Make sure that there is sufficient clearance to make plumbing and electrical
connections.
•
Make sure to leave sufficient space in front of the analyzer to open the analyzer door.
Refer to Analyzer dimensions on page 14.
•
Make sure that the ambient conditions are within operating specifications. Refer to 
Specifications on page 5.
Although the analyzer is not designed for use with flammable samples, some EZ-
analyzers use flammable reagents. If the analyzer uses flammable reagents, make sure
to obey the safety precautions that follow:
•
Keep the analyzer away from heat, sparks and open flame.
•
Do not eat, drink or smoke near the analyzer.
•
Use a local exhaust ventilation system.
•
Use spark and explosion-proof appliances and lighting system.
•
Prevent electrostatic discharges. Refer to Electrostatic discharge (ESD)
considerations on page 17.
•
Fully clean and dry the instrument before use.
•
Wash hands before breaks and at the end of the working period.
•
Remove contaminated clothing. Wash clothing before reuse.
•
These fluids must be handled in accordance with local regulatory agency
requirements on permissible exposure limits.
13

### UM PDF p16

4.2 Analyzer dimensions
Figure 3  Analyzer dimensions
4.3 Mechanical installation
4.3.1 Attach the instrument to a wall
WA R NIN G
 
Personal injury hazard. Make sure that the wall mounting is able to hold 4 times the
weight of the equipment.
WA R NIN G
 
Personal injury hazard. Instruments or components are heavy. Use assistance to install
or move.
WA R NIN G
 
Personal injury hazard. The object is heavy. Make sure that the instrument is securely
attached to a wall, table or floor for a safe operation.
Installation
14

### UM PDF p17

Attach the instrument upright and level on a flat, vertical wall surface. Install the
instrument in a location and position where the user can easily disconnect the instrument
from the power source. Refer to the illustrated steps that follow. Mounting hardware is
supplied by the user. Make sure that the fastening has sufficient load bearing capacity
(approximately 160 kg, 353 lb). The wall plugs must be selected and approved to suit the
properties of the wall.
Installation
15

### UM PDF p18

4.3.2 Open the analyzer door
Use the supplied key to unlock the two locks on the side of the analyzer. Open the
analyzer door to get access to the wiring connections and plumbing. Refer to Figure 4.
Make sure to close the door before operation to maintain the enclosure and safety rating.
Figure 4  Open the analyzer door
Installation
16

### UM PDF p19

4.4 Electrical installation
D AN G ER
 
Electrocution hazard. Always remove power to the instrument before making electrical
connections.
4.4.1 Electrostatic discharge (ESD) considerations
N OTI C E
 
Potential Instrument Damage. Delicate internal electronic components can be damaged
by static electricity, resulting in degraded performance or eventual failure.
Refer to the steps in this procedure to prevent ESD damage to the instrument:
•
Touch an earth-grounded metal surface such as the chassis of an instrument, a metal
conduit or pipe to discharge static electricity from the body.
•
Avoid excessive movement. Transport static-sensitive components in anti-static
containers or packages.
•
Wear a wrist strap connected by a wire to earth ground.
•
Work in a static-safe area with anti-static floor pads and work bench pads.
4.4.2 Electrical access
Connect external cables to the communications, relay or input/output module terminals
through the electrical access ports. Refer to Figure 5. Refer to Specifications on page 5
for wire gauge requirements. Keep the plugs in the electrical access ports that are not
used.
Open the door to get access to the electrical connections. Refer to Figure 6 for the
electrical overview.
The power switch is a circuit breaker that automatically cuts off the main power supply
from the AC power line if an overcurrent (short circuit for example) or overvoltage
condition occurs.
Installation
17

### UM PDF p20

Figure 5  Electrical access ports
1   M20 cable glands
3   M25 cable glands
2   M16 cable glands
4   Plug
Installation
18

### UM PDF p21

Figure 6  Electrical overview
1   Ethernet connection
4   Power receptacle
7   Power contacts (digital outputs)
2   Battery cover
5   Fuses
8   Free contacts (digital output)
3   Power switch
6   Digital inputs
9   Analog outputs
4.4.3 Connect to AC power
D AN G ER
 
Make sure that the supplied cord meets the applicable country code requirements.
Connect to AC power with the supplied AC power cord. Make sure that a circuit breaker
with sufficient electrical current capacity is installed in the power line.
Installation
19

### UM PDF p22

Installation with a power cord
•
Connect the power cord to an electrical box with applicable rated switch and
protective earth ground.
•
Connected through a cable gland (strain relief) that holds the power cable securely
and seals the enclosure when tightened.
•
Connect equipment in accordance with local, state or national electrical codes.
Refer to the power requirements in Specifications on page 5. The analyzer must have a
dedicated, unswitched circuit. Do not connect the analyzer to a circuit that supplies power
to other equipment, so power is not accidentally removed from the analyzer. Connect the
AC power as follows:
1.
Open the analyzer. Refer to Open the analyzer door on page 16.
2.
Put the power cord through the strain relief fitting for the AC power cord. Refer to the
illustrated steps that follow and Table 4.
3.
Tighten the strain relief fitting.
4.
Close the analyzer.
Installation
20

### UM PDF p23

Table 4  Wiring information—AC power
Terminal
Description
Cable color—North America and Canada
Cable color—EU
L
Hot/Line (L)
Black (1)
Blue
N
Neutral (N)
White (2)
Brown
Protective earth ground (PE)
Green with yellow stripe
Green with yellow stripe
4.4.4 Connect the signal and control cables
Connect external devices to the signal and control terminals (e.g., sample level
detection). The analyzer has two analog outputs, five relay contacts, four digital outputs
and four digital inputs. Refer to Figure 6 on page 19 and Table 5.
Table 5  Wiring—Signal terminals
Pin
Description
AO1–AO25
Analog outputs: 4–20 mA, active current, maximum load 500 Ω
FCT1–FCT5 
Free contacts (digital output): Relay output, contact loading maximum 24 VDC, 0.5 A
PCT1–PCT4 
Power contacts (digital outputs): 24 VDC, 0.5 A output
INP1–INP4 
Digital inputs: 24 VDC, trigger with external potential free contact
4.4.5 Modbus connection (optional)
Optional TCP/IP or RS232/485 outputs are supplied with the analyzer for communication
with external devices.
5 Optional modules are available to add a maximum of 10 analog outputs to the analyzer.
Installation
21

### UM PDF p24

4.4.5.1 Modbus TCP/IP
The Modbus TCP/IP option uses an Ethernet cable for communication. Use one cable
strain relief fitting to install the Ethernet cable in the analyzer. Connect the Ethernet cable
at the Ethernet port at the rear side of the display. Refer to Figure 6 on page 19. The
LEDs on the ethernet port shows the connection status. Refer to Table 6. Table 7 shows
the pin assigments on the RJ45 twisted pair connection. Refer to Specifications
on page 5 for the Modbus TCP/IP configuration. Change the IP address of the analyzer to
agree with the domain requirements.
Table 6  Ethernet—LEDs
LED
Color
Status
Description
ACT
Orange
On
No Ethernet activity on bus
Blinking
Ethernet activity on bus
LNK
Green
On
Link to the remote station successful
Table 7  Ethernet—Interface
Pin
Description
1 
RXD: receive signal
2 
RXD\: receive signal inverted
3 
TXD: transmit signal
4 
Termination
5 
Termination
6 
TXD\: transmit signal inverted
7 
Termination
8 
Termination
4.4.5.2 Modbus RS232/485
For Modbus RS232/485 communication, install a RS232/485 converter in the electrical
compartment of the analyzer. Connect the data+ and data– cables at the
RS485 terminals on the RS232/485 converter. Refer to Specifications on page 5 for the
Modbus RS232/485 configuration.
Table 8 shows an example of the dedicated configuration of the Modbus protocol. Refer
to the manufacturer's website for additional information about the actual protocol settings.
Table 8  Standard UPA3.X protocol
Envirolyzer TM
R/W
Length
40001 
Remote start
V
W
1 
40002 
Remote stop
V
W
1 
40003 
Remote Abort
V
W
1 
40004 
Start Cleaning
V
W
1 
40005 
Start calibration
V
W
1 
40010 
Malfunctioning
V
R
1 
40011 
Set Master/Slave
V
R/W
1 
40020 
STR1 Ready
R
1 
40021 
STR2 Ready
R
1 
40022 
STR3 Ready
R
1 
Installation
22

### UM PDF p25

Table 8  Standard UPA3.X protocol (continued)
Envirolyzer TM
R/W
Length
40023 
STR4 Ready
R
1 
40024 
STR5 Ready
R
1 
40025 
STR6 Ready
R
1 
40026 
STR 7 Ready
R
1 
40027 
STR8 Ready
R
1 
40028 
40029 
40030 
Remote start CH1 
V
W
1 
40031 
Remote start CH2 
W
1 
40032 
Remote start CH3 
W
1 
40033 
Remote start CH4 
W
1 
40034 
Remote start CH5 
W
1 
40035 
Remote start CH6 
W
1 
40036 
Remote start CH7 
W
1 
40037 
Remote start CH8 
W
1 
40038 
Remote start CH9 
W
1 
40039 
Remote start CH10 
W
1 
40040 
Result CH1 
V
R
1 
40041 
Result CH2 
R
1 
40042 
Result CH3 
R
1 
40043 
Result CH4 
R
1 
40044 
...
40080 
Result Slope
R
1 
40081 
Result Offset
R
1 
40082 
Result Time
R
4 
40086 
Result Calibration Time
R
4 
40090-40099 
Specific Alarms
R
1 
4.5 Plumbing
4.5.1 Sample line guidelines
CAU T I ON
 
Fire hazard. This product is not designed for use with flammable samples.
Select a good, representative sampling point for the best instrument performance. The
sample must be representative of the entire system.
•
Make sure that the sample flow is higher than the flow to the analyzer.
Installation
23

### UM PDF p26

•
Make sure that the sample line is at atmospheric pressure if the analyzer uses a
peristaltic pump to move the sample into the analysis vessel.
•
Make sure that the sample line collects sample from a small overflow vessel near to
the analyzer.
The sample in the overflow vessel must be continuously refreshed. If the size of solids in
the sample is too high, sample filtration is also recommended.
4.5.2 Drain line guidelines
WA R NIN G
 
Fire hazard. The user is responsible to make sure that sufficient precautions are taken
when the equipment is used with methods that use flammable liquids. Make sure to obey
correct user precautions and safety protocols. This includes, but is not limited to, spill
and leak controls, proper ventilation, no unattended use, and that the instrument is never
left unattended while power is applied.
CAU T I ON
 
Chemical exposure hazard. Dispose of chemicals and wastes in accordance with local,
regional and national regulations.
NO TICE
 
Do not connect the drain lines to other lines because backpressure or damage to the analyzer can
occur. Make sure that the drain lines are open to air.
NO TICE
 
To prevent backpressure and damage to the analyzer, make sure that the analyzer is higher than
the facility drain(s) used and that the drain line has a constant downward slope. Install the drain
lines with a 2.54 cm (1 inch) or more vertical decrease for each 0.3 m (1 ft) length of tubing.
The analyzer uses the drain line to release the sample and reagents after analysis.
Correct installation of the drain lines is important to make sure that all of the liquid is
removed from the instrument. Incorrect installation can cause liquid to go back into the
instrument and cause damage. A floor or sink drain is sufficient for the drain line. The
recommended external diameter for the drain tube is 32 mm.
•
Make the drain lines as short as possible.
•
Make sure that the drain is lower than the analyzer.
•
Make sure that the drain lines have a constant slope down.
•
Make sure that the drain lines do not have sharp bends and are not pinched.
•
Make sure that the drain lines are open to air and are at zero pressure.
•
Make sure that the drain lines are closed to the ambient of the installation room.
•
Do not block or submerge the drain line.
A water connection is also recommended so that the drain sink and drain tubing are
regularly flushed with clean water to prevent blockage by crystallization.
If the analyzer uses flammable reagents, make sure to obey the safety precautions that
follow:
•
Do not plumb the drain line to a floor drain.
•
Dispose of waste in accordance with local, state and national environmental
regulations.
Installation
24

### UM PDF p27

4.5.3 Vent line guidelines
WA R NIN G
 
Fire hazard. The user is responsible to make sure that sufficient precautions are taken
when the equipment is used with methods that use flammable liquids. Make sure to obey
correct user precautions and safety protocols. This includes, but is not limited to, spill
and leak controls, proper ventilation, no unattended use, and that the instrument is never
left unattended while power is applied.
CAU T I ON
 
Chemical exposure hazard. Dispose of chemicals and wastes in accordance with local,
regional and national regulations.
NO TICE
 
Do not connect the vent line (exhaust gas port) to other lines because backpressure or damage to
the analyzer can occur. Make sure that the vent line is open to air at the building exterior.
NO TICE
 
To prevent backpressure and damage to the analyzer, make sure that the analyzer is higher than
the facility vent(s) used and that the vent line has a constant downward slope. Install the vent line
with a 2.54 cm (1 inch) or more vertical decrease for each 0.3 m (1 ft) length of tubing.
The analyzer uses the vent line to keep the analysis vessel at atmospheric pressure.
Correct installation of the vent line is important to make sure that during the pump
operation no liquid enters the analysis vessel from the vent line. Incorrect installation can
cause gas to go back into the analyzer and cause damage. The recommended external
diameter for the header tube of the vent line is 32 mm.
•
Make the vent line as short as possible.
•
Make sure that the vent line has a constant slope down.
•
Make sure that the vent line does not have a sharp bend and is not pinched.
•
Make sure that the vent line is closed to the ambient of the installation room and is at
zero pressure.
•
Do not block or submerge the vent line.
If the analyzer uses flammable reagents, make sure to obey the safety precautions that
follow:
•
Do not plumb the vent line to a floor drain.
•
Dispose of waste in accordance with local, state and national environmental
regulations.
4.5.4 Plumb the analyzer
CAU T I ON
 
Chemical exposure hazard. Dispose of chemicals and wastes in accordance with local,
regional and national regulations.
Reagents, standards and cleaning solutions are supplied by the user. The tubing is
factory installed. Read the label on each tube to identify the correct plumbing connection.
Do the steps that follow to install all of the necessary fluid connections.
Installation
25

### UM PDF p28

1.
Use 1/8-in. or 1/4-in. OD tubing (PFA based on the application) to connect the sample
line. If a selection pinch valve is used, make sure to pull the tubes into the pinch
valve. Refer to Figure 7, number 6.
2.
Use 1/8 in. OD tubing to connect the rinse line to the rinse selection valve. The rinse
solution is de-mineralized water.
Note: There are pre-installed tubes for the rinse line, reagents, validation and drain
connections at the fluid connections port on the bottom of the analysis panel. Refer to Figure 7,
number 2.
3.
Use 1/8-in. OD tubing to connect the reagents and validation solutions line. Connect
the reagent line to the applicable bottle. Refer to Refer to Figure 7 number 2 and 
Install the bottles on page 27.
4.
Use 1/4-in. OD tubing to connect the drain line. Refer to Figure 7 number 2 and Drain
line guidelines on page 24.
5.
Use 1/4-in. OD tubing to connect the instrument air feed. Use the instrument air is
used to purge the analyzer and prevent corrosion caused by gases (e.g., chlorine
gas) from outside the analyzer. The instrument air is also used to operate the external
sample valves on the preconditioning panel (if installed). Refer to Figure 7, number 1.
6.
Use 3/8-in. OD tubing to connect the overflow tube. The overflow tube drains the
analysis compartment if there are leakage of sample fluids or reagent fluids in the
compartment. Use the same guidelines as the drain line to install the overflow tube.
Refer to Figure 7, number 3.
7.
Push on the pinch valve to manually open the pinch valve and install the tubing. Refer
to Figure 7, number 4.
Installation
26

### UM PDF p29

Figure 7  Fluid connections
1   Air feed
4   Pinch valve
2   Fluids connections (reagents/rinse/drain)
5   Sample feed
3   Overflow
6   Multi-stream selection (sample/reagents)
4.5.5 Install the bottles
WA R NIN G
 
Fire hazard. The user is responsible to make sure that sufficient precautions are taken
when the equipment is used with methods that use flammable liquids. Make sure to obey
correct user precautions and safety protocols. This includes, but is not limited to, spill
and leak controls, proper ventilation, no unattended use, and that the instrument is never
left unattended while power is applied.
Installation
27

### UM PDF p30

CAU T I ON
 
Chemical exposure hazard. Obey laboratory safety procedures and wear all of the
personal protective equipment appropriate to the chemicals that are handled. Refer to
the current safety data sheets (MSDS/SDS) for safety protocols.
Pre-requisite: Reagents, standards and cleaning solutions are supplied by the user. Visit
the manufacturer's website to get detailed information about all of the necessary chemical
solutions based on the analyzer serial number.
Make sure that there is sufficient clearance below the analyzer to install the bottles. The
tubing is factory installed. Install the bottles of reagents, standard solutions and the
cleaning solution. Refer to Figure 8.
If the analyzer uses flammable reagents, make sure to obey the safety precautions that
follow:
•
Use only manufacturer-supplied bottles for the reagents.
•
Keep the reagent bottles in well-ventilated location and at 15 to 20 °C (50 to 86 °F).
•
Keep the reagent bottles away from heat, sparks and open flame.
•
Keep the reagent bottles and reagent away from oxidizing agents, reducing agents
strong acids, strong bases, halogens and amines.
•
Keep the reagent bottles closed when not in use.
•
Obey the same precautions with uncleaned empty reagent bottles.
Figure 8  Solution bottle installation
1   Fitting
3   Bottle cap
2   Ferrule
4   Bottle
Installation
28

### UM PDF p31

Section 5 User interface and navigation
N O TIC E
 
Do not use writing tips of pens or pencils or other sharp objects to make selections on the screen
or damage to the screen will occur.
Figure 9 shows the keypad and an overview of the home screen. Refer to Table 9 for the
functions of the keys on the keypad.
The instrument display is a touch screen. Only use a clean, dry finger tip to navigate the
functions of the touch screen. A screen saver becomes active and the screen is
automatically set to off after a period of inactivity. Touch the screen to set the screen back
to operation again.
Note: Go to the Configuration menu to disable the screen saver or set the inactivity period.
Values that can be changed or entered show as white text on a blue background on the
display. Push a field to change or enter a value.
Figure 9  Keypad and Home screen
1   LEFT and RIGHT arrow keys
(submenu keys)
3   Last measurement data6
5   User level selection
2   Soft keys (menu keys)
4   Emergency stop button
6   Method selection
6 The last ten results show. Press the right arrow key to see five more results. For each parameter, the display
shows the sample stream (CH), result value, unit and alarm status.
29

### UM PDF p32

Table 9  Keypad Description
Soft key
Description
F1 
Shows the Home screen. The home screen shows the last measurement data, messages and alarm
conditions. The user level7, method navigation and emergency stop are also selected on the Home
screen.
F2 
Shows the STATUS screen. The Status screen shows an icon representation of the analyzer components.
The submenus are digital outputs (DO), analog outputs (AO), digital inputs (DI), analog inputs (AI),
dispensers and modules.
F3 
Shows the DATA menu. Shows the data saved on the analyzer: results, messages, history, M-values (raw
measurements).
F4 
Shows the Method menu. Sets the method configuration. The submenus are analysis, preconditioning,
cleaning, priming, initialization and exit.
F5 
Shows the Configuration menu. Configures the analyzer. The submenus are hardware, software,
communication and options.
F6 
Shows the Titratrion graph (if applicable). Shows a graph and table of the titration curve.
F7 
Shows graphs and settings for voltametric measurements (if applicable).
F8 
Shows spectrum and settings for spectrophotometer (if applicable).
RIGHT arrow
Shows the submenu screens. Push the RIGHT arrow to scroll through menu options.
LEFT arrow
Shows the submenu screens. Push the LEFT arrow to scroll through menu options.
7 Sets access levels to the menu items to prevent accidental changes to configuration values.
User interface and navigation
30

### UM PDF p33

Section 6 Startup
Complete all electrical and plumbing connections before startup. When power is applied
to the instrument, the instrument automatically starts an initialization process. Make sure
to close the analyzer doors before operation,
1.
Set the power switch to the on position. Refer to Figure 6 on page 19.
2.
Supply power to the analyzer.
Connect the AC power plug to an electrical outlet with earth ground.
3.
Wait for the initialization procedure to complete.
The main screen shows on the display.
6.1 Do a test on the components
WA RNI N G
 
Pinch hazard. Parts that move can pinch and cause injury. Do not touch moving parts.
CAU T I ON
 
Chemical exposure hazard. Obey laboratory safety procedures and wear all of the
personal protective equipment appropriate to the chemicals that are handled. Refer to
the current safety data sheets (MSDS/SDS) for safety protocols.
Do a test on the analyzer components before the analyzer is put into operation. Use the
status menu to individually start each component to examine its operation.
Note: Make sure that the analyzer is in standby mode (i.e., all of the methods are stopped).
1.
On the analyzer display, push F2.
An illustration of the analyzer components used in the chemical analysis
compartment shows on the screen. Refer to Figure 10.
2.
Push the icon on the screen to control the component. A control panel based on the
selected component shows on the right side of the screen.
Figure 10  Status screen
3.
If external components do not show on the screen, push F2 > Right arrow > DO and
select the external component to see it.
4.
Based on the analyzer model, do a test on the components that follow.
31

### UM PDF p34

Component
Description
Peristaltic pump(s)
Sets the pump to on and off to examine the operation. If there is no flow, examine if there is a blockage
in the pump tubing between the two pump halves. Keep the drain pump set to on during the test to let
fluids drain.
Micropump(s)
Sets the micropump to on and off to examine the operation. If the micropump does not operate during
the start-up, there may be a blockage in the micropump duckbill (e.g., caused by calcium carbonate).
Carefully flush the micropump with a syringe filled with demineralized water while the micropump is
active. Enter a number of pulses and push Pulse. If the blockage continues and the micropump does
not activate, replace the micropump duckbills. Refer to Replace the micropump duckbills on page 47.
Dispenser(s)
Examine the dispensers operation with the empty and filling button. If the Emergency stop button was
pushed, startup the dispensers with the INIT button.
Drain/Level pinch
valve(s)
Sets the pinch valve and drain pump to on and off to examine the operation. When the pinch valve is
set to off and the drain pump is set to on, the analysis vessel is drained. When the pinch valve and the
drain pump are set to on, the level procedure is done. If the component is not operating correctly, make
sure that the tubing is not clogged or there is a blockage. Examine the tube position in the pinch valve.
The tubing in the rear side is for level procedure. The tubing in the front is for drain procedure.
Stirrer
Sets the stirrer to on and off to examine the operation.
Colorimetric sensor
Do the steps that follow to examine the operation:
1.
Fill the analysis vessel with water.
2.
Set the voltage of the sensor output to 9.5 V.
3.
Do a calibration.
4.
Absorbance output value is ~0 mAU.
5.
Drain the analysis vessel.
6.
Absorbance output value is approximately 300 mAU.
If there is no difference in the result values, the photometer operation is not correct.
Titrimetric and ion-
selective analyzer
unit
Do the steps that follow to examine the operation:
1.
Do a calibration.
2.
Drain the analysis vessel.
Stream selection
valve(s)
Sets the stream selection valve to on and off to examine the operation.
6.2 Do an input/output signal test
Do a test on the analyzer inputs/outputs before the unit is put into operation.
1.
On the analyzer display, push F2 > RIGHT arrow.
A list with all of the installed components shows. Refer to Figure 11.
Startup
32

### UM PDF p35

Figure 11  Status submenus screen
2.
Use the LEFT and RIGHT arrow keys to navigate the submenus.
3.
Scroll down to select a component. Push the E button to open the control panel for
the selected component.
4.
Based on the analyzer model, do a test on the components in the table that follows.
Component
Description
DO (digital output)
Sets the digital output to on and off to examine the operation. Set a time (in seconds) and push start.
The digital output will then be active (on) during the set number of seconds.
Use the pulse option for micropumps. Enter a number of pulses and push pulse.
Note: If a DO is linked to a program, the DO cannot be controlled manually while the program is active.
AO (analog outputs) Sets the value (mA) at the analog outputs to examine the connection. Enter a value between 4 and
20 and push the Accept. The AO output supplies the value as a mA signal.
DI (digital inputs)
Shows the digital inputs, their value (True/False) and the programs to which they are linked.
AI (analog inputs)
Shows the analog inputs, their actual values, their status (OK/Alarm), and the programs to which they
are linked. Push E to control the selected analog input.
The sensors (AI) can be calibrated on the next screen. Select the sensor to start a calibration. If
applicable, enter the values of the pH buffers used to calibrate the pH electrode.
6.3 Prime the reagents
Prime the reagents during startup and reagent replacement. The prime procedure flushes
the reagent micropump tubing.
1.
Push F1 > Method > Priming.
2.
Wait until the priming procedure is complete.
Startup
33

### UM PDF p36

Startup
34

### UM PDF p37

Section 7 Operation
WA R NIN G
 
Chemical exposure hazard. Obey laboratory safety procedures and wear all of the
personal protective equipment appropriate to the chemicals that are handled. Refer to
the current safety data sheets (MSDS/SDS) for safety protocols.
7.1 Select the user level
Set the user levels to prevent accidental changes to the settings. When the analyzer is
first started, the 'Automatic' user level shows.
When the analyzer is locked, the METHOD (F4) and CONFIG (F5) menus are not
accessible. Select a higher user level to make changes to the method or the analyzer
configuration. Do the steps that follow to change the user level.
1.
Push F1 to go to the Home screen.
2.
Push the user label to edit the user.
3.
Enter the password to change the user level:
Option
Description
Automatic
Factory-configured user. The automatic user level is also used for online
operation.
User 1
Password: a. This user level has access to all menus but F4 and F5.
User 2
Password: b. This user level has access to all menus and submenus but
some submenus and configuration are locked.
Administrator Password: not released. Only used by Technical support.
Note: The administrator can change the access by user level.
7.2 Method overview
The analysis procedure is saved in the analyzer methods. Methods are factory-
programmed based on the analyzer model (e.g, Main, Free Al, Total Al). A maximum of
nine methods are saved and configured in the analyzer. The method is configured with all
of the necessary steps for the analysis. Each method is divided into seven subroutines:
analysis, preconditioning, cleaning, priming and initialization. Each subroutine is divided
into the necessary steps to complete the analysis.
Note: Select the method on the Main screen. The name of the method shows on the top-left corner
of the Method screen.
If necessary, change the method to do the analysis a specified number of times or a
continuous on-line analysis. If applicable, select from the available sample streams.
1.
Push F1 > Method > Playlist > Automatic sequence.
2.
Select an option.
Option
Description
Module Selects the Analysis from the available subroutines.
CH
Sets the number of the sample stream. Select between 1 and 8.
#Runs
Sets the number of times the automatic sequence of the method is done. After the
sequence is complete, the analyzer goes to standby mode.
3.
To start a method, push F1 > Method > Playlist > Start.
Note: Push "Start with calibration off" to start the method and skip the calibration step.
Note: Set #Runs to 0 to operate the analyzer in continuous mode. The sequence is done
continuously until a stop command is entered.
4.
To stop a method go to F1 > Method
35

### UM PDF p38

•
Push Stop to stop the analysis at the end of the analysis cycle and set the
analyzer to standby mode.
•
Push Abort to cancel the method. The analysis cycle immediately stops and all of
the outputs are set to off.
7.3 Software emergency stop
To stop all methods when the analyzer is in operation, do the steps that follow:
1.
Push F1 to go to the Home screen.
2.
Push E-Stop.
A confirmation windows shows. Push Stop to stop all methods.
Note: If the analyzer is set to remote control, the analyzer automatically changes to local
control.
7.4 View data
N O TIC E
 
Only use the USB port to export analyzer data. If the USB port is used for other functions, such as
to supply power to other devices, damage to the analyzer can occur.
The analyzer saves the data of the last 1000 measurements (including sample stream,
date and time), the last 30 titration curves and a record of the messages and alarms. Use
the USB port to export the data to a flash drive. Refer to Product overview on page 10.
1.
Push F3 > Database.
2.
Select the method and push E. A list of the measurements shows.
3.
Push Export to send the data to the connected flash drive.
7.5 Do a calibration
The standard8 calibration procedure has the steps that follow:
•
Three calibration cycles (#runs) of reagent REF1 on stream 9 
•
Three calibration cycles (#runs) of reagent REF2 on stream 10 
The concentration of the solutions REF1 and REF2 and the number of cycles is user-
programmable.
1.
Push F1 > Method > Calibrate.
2.
Push Calibrate to start the calibration procedure.
3.
Push Cal hist to see the calibration history. A list with calibration results shows with
the slope (A1) and offset (A0) values.
4.
Push F5 > Software > Results.
5.
Scroll down to select a result and push E to access the settings for the result. Push
Calibration on the edit window to see the full calibration cycle with the results.
Note: From this screen, the user can make changes on the calibration settings. To save the
configuration, go to the Software menu (F5).
6.
To set the solutions concentration and number of cycles, push F5 > Software >
Results > Calibration > RIGHT arrow key.
8 This procedure is a standard two-point calibration procedure. In some analyzers, a different calibration
procedure is necessary (e.g., one-point calibration).
Operation
36

### UM PDF p39

7.6 Do a clean cycle
1.
Push F1 > Method
2.
Push Cleaning to start a cleaning procedure.
3.
Wait until the cleaning procedure is complete and the analyzer stops.
7.7 Remote control
Remotely control the analyzer over a Local Area Network (LAN) with a PC and commonly
available VNC Ethernet software.
Do the steps that follow to set the analyzer operation to local or remote:
1.
Push F1 > Method.
2.
Push Is Master > Toggle to change the analyzer operation to remote control.
When the analyzer shows "Is Slave" on the Method screen, the analyzer is in remote
operation.
Note: When the analyzer is in remote operation, the method can only be started remotely (i.e.,
by a digital inputs or Modbus communication).
3.
Push Is Slave to change the analyzer back to local control.
4.
Push Abort and confirm to set the analyzer back to local control.
7.8 Analyzer settings
The wet part modules, digital inputs and outputs, analog inputs and outputs, date and
time and more analyzer settings are configured in the Configuration (F5) menu.
When the analyzer is in operation, it is not possible to change the configuration. Make
sure to save the configuration after changes are made.
1.
Push F5 > Hardware.
2.
Select an option.
Option
Description
Config DO
Sets the digial outputs.
Config DI
Sets the digital inputs.
Config AI
Sets the dark current value of colorimeter if used for first time
3.
Push F5 > Software.
4.
Select an option.
Option
Description
Constants
Sets the constants values in the calculation results (e.g., sample
volume, concentration, titrant and molecular weight).
Algorithms
Changes the algorithm settings used for the analysis.
Results
Lists the results of the analysis. Changes the settings for the results.
Group DO
Selects and groups DO actions (e.g., drain, sample, flush or level).
Alarms
Shows a list of the programmed alarms and their status. Enables or
disables the alarms.
Times
Shows tables of different operation times.
CH interval
Shows a list of the channel intervals. Configures a maximum of
20 channel intervals.
Operation
37

### UM PDF p40

Option
Description
CH DO
Shows a list of the configured DO channels. Selects and activates
different operations for the channel.
Frequencies
Shows a list of the configured frequencies.
Reagents
Sets the reagent counter.
Methods and
sequences
Shows more setting options for each method.
5.
Push F5 > Com (Communications) .
6.
Select an option.
Option
Description
Ethernet
Changes the Ethernet communication settings: IP, subnetmask and
Default gateway.
Modbus configuration Changes the Modbus configuration settings: RS232 or TCP/IP
7.
Push F5 > Options.
8.
Select an option.
Option
Description
About
Shows the software version of the analyzer.
Date and Time Sets the date and time of the analyzer.
Screen
Changes the display settings: brightness and screensaver time. Shows the
CPU and analyzer temperature.
•
Cleaning: Sets the screen to off for some seconds for cleaning.
•
Calibrate: Calibrates the touchscreen.
•
Screensaver: Sets the screensaver activation time. Set to 0 to disable
the screensaver.
Files export
Exports the analyzer configuration, the database or the method.
Files import
Imports the analyzer configuration from a flash drive.
Note: A security code is necessary to import analyzer configurations.
9.
When changes are completed, push F5 > Hardware > Save config to save the
configuration.
Operation
38

### UM PDF p41

Section 8 Maintenance
D AN G ER
 
Electrocution hazard. Remove power from the instrument before doing maintenance or
service activities.
W ARN I NG
 
Multiple hazards. Only qualified personnel must conduct the tasks described in this
section of the document.
W AR N ING
 
Pinch hazard. Parts that move can pinch and cause injury. Do not touch moving parts.
CAU T I ON
 
Chemical exposure hazard. Obey laboratory safety procedures and wear all of the
personal protective equipment appropriate to the chemicals that are handled. Refer to
the current safety data sheets (MSDS/SDS) for safety protocols.
CAU T I ON
 
Chemical exposure hazard. Dispose of chemicals and wastes in accordance with local,
regional and national regulations.
8.1 Maintenance schedule
Table 10 shows the recommended schedule of maintenance tasks. Facility requirements
and operating conditions may increase the frequency of some tasks.
Table 10   Maintenance schedule
Task
1 day 7 days
30 days
90 days
365 days
As necessary
Show the active alarms on page 40
X
X
Examine for leaks and malfunctions on page 40
X
X
Prepare and replace the reagents on page 40
X
X
Examine and clean the electrode on page 41
X
Calibrate the pH electrode on page 41
X
X
Calibrate the analyzer on page 41
X
X
X
Clean the analyzer components on page 41
X
X
Clean the drain tubing on page 42
X
Replace the peristaltic pump tubing on page 42
X
Replace the dispenser syringe on page 44
X
Replace the dispenser valve on page 45
X
Replace the tubing on page 46
X
Replace the electrodes on page 46
X
Calibrate the photometer with bi-distilled water on page 46
X
39

### UM PDF p42

Table 10   Maintenance schedule (continued)
Task
1 day 7 days
30 days
90 days
365 days
As necessary
Replace the micropump duckbills on page 47
X
Replace the fuses on page 48
X
8.2 Show the active alarms
A red box for alarms and an orange box for messages shows on the Home screen for
new messages or alarms. Do the steps that follow to show the messages or alarms that
occurred:
1.
To see the active messages and alarrms, push F3 > RIGHT arrow key (2x) >
Message.
2.
To reset an alarm, scroll to select a message or alarm, then push the Acknowledge
(A) button.
Note: Some messages and alarms are automatically reset.
3.
To see a list of the saved messages and alarms, push F3 > RIGHT arrow key (3x) >
History to see a list of all of the messages and alarms that occured on the analyzer.
8.3 Examine for leaks and malfunctions
1.
Make sure that all of the components in the analyzer cabinet are operating correctly
(e.g, pumps, valves, dispensers, photometer/electrode and stirrer). Refer to Do a test
on the components on page 31.
Do a measurement to examine the photometer/electrode measurement values. If the
values are not the usual result, do a calibration.
2.
Examine all of the components in the analysis compartment, the connectors and
tubings for leaks.
3.
Examine the reagent, zero, calibration and cleaning solutions and the sample stream
connections. Make sure that the connections are tight and with no leaks.
4.
Examine the air pressure connection. Make sure the air pressure is correct (6 to 7 bar
for pneumatic valves activation or 1 to 2 bar for enclosure air purge).
8.4 Prepare and replace the reagents
WA R NIN G
 
Fire hazard. The user is responsible to make sure that sufficient precautions are taken
when the equipment is used with methods that use flammable liquids. Make sure to obey
correct user precautions and safety protocols. This includes, but is not limited to, spill
and leak controls, proper ventilation, no unattended use, and that the instrument is never
left unattended while power is applied.
CAU T I ON
 
Chemical exposure hazard. Dispose of chemicals and wastes in accordance with local,
regional and national regulations.
NO TICE
 
Do not mix new reagents with old reagents. Discard the old reagents before new reagents are
added to bottles.
Maintenance
40

### UM PDF p43

1.
Reagents and solutions are supplied by the user. Use only reagents supplied by a
certified company. As an alternative, follow the instructions from the
Method&Reagent Sheet from the specific application (EZxxxx) on the manufacturer's
website to prepare the reagents. 
2.
Discard the old reagents from the bottles. If necessary, rinse the bottles with tap
water.
3.
Fill the bottles with new reagents. Make sure that the tube touches the bottom of the
bottle. Make sure that the tube is not twisted and does not have a blockage.
8.5 Examine and clean the electrode
The electrode maintenance is based on the type of electrode. Refer to the information
supplied with the electrode.
8.6 Calibrate the pH electrode
The calibration procedure is based on the type of electrode. Refer to the information
supplied with the electrode.
8.7 Calibrate the analyzer
The calibration procedure of the analyzer is based on the analyzer method.
Refer to Do a calibration on page 36.
8.8 Clean the analyzer components
Do a cleaning cycle to automatically clean the analyzer components.
Refer to Do a clean cycle on page 37.
If the cleaning cycle does not remove all of the dirt in the analyzer components or unclog
the tubing and valves, do a manual cleaning as follows:
1.
Use a syringe filled with demineralized water to flush tubings, pumps and valves to
remove blockages.
Replace the tubing and valves that stay clogged.
Note: If micropumps stay clogged, examine the micropump duckbills and replace if necessary.
Refer to Replace the micropump duckbills on page 47.
2.
Drain and disassemble the analysis vessel. Clean the analysis vessel components
with a moist cloth. Dry with a soft cloth. Refer to Figure 12.
3.
Make sure that all tubing connected to the analysis vessel is at the correct position
after maintenance.
Maintenance
41

### UM PDF p44

Figure 12  Analysis vessel
1   Analysis vessel
8.9 Clean the drain tubing
Make sure that the external drain tube does not have a blockage. Clean if necessary.
8.10 Replace the peristaltic pump tubing
The peristaltic pump is used to:
•
Drain and rinse the analysis vessel.
•
Add the cleaning and validation solution and the sample.
•
Remove the excess of sample when used as a leveling system.
The peristaltic pump has a motor and a peristaltic pump head. Replace the peristaltic
pump tubing regularly for the best analyzer performance. Refer to the illustrated steps
that follow.
Note: When the procedure is complete, set the pump to on to make sure the pump operates
correctly.
Maintenance
42

### UM PDF p45

Maintenance
43

### UM PDF p46

8.11 Replace the dispenser syringe
CA U T ION
 
Personal injury hazard. Glass components can break. Handle with care to prevent cuts.
N O TIC E
 
Carefully push the syringe upwards when a new piston is installed. The thread on the dispenser
valve is easily damaged.
The analyzer uses the dispenser to accurately dose a volume of liquid during titration or
dilution. The dispenser has a syringe, a valve and a stepper motor. The syringe has a
glass cylinder and a plunger.
Do the steps that follow to replace the dispenser piston:
1.
Flush the dispenser piston with deionized water to remove the reagent.
2.
Fill the dispenser with air to remove the deionized water.
3.
Dose half of the syringe volume to put the syringe plunger in the middle position.
Note: Set the drain pump to on during this step.
4.
Do the steps in the illustrated steps that follow.
5.
When the procedure is complete, push F2 > Dispenser > [select dispenser] > E > Init
to start the dispenser operation.
Maintenance
44

### UM PDF p47

8.12 Replace the dispenser valve
Do to the steps that follow to replace the dispenser valve:
1.
Flush the dispenser piston with deionized water to remove the reagent.
Note: Set the drain pump to on during this step.
2.
Remove the deionized water from the dispenser (fill the dispenser with air).
Note: Set the drain pump to on during this step.
3.
Remove power to the analyzer.
4.
Remove the syringe. Refer to Replace the dispenser syringe on page 44.
5.
Replace the valve. Refer to the illustrated steps that follow.
6.
Apply power to the analzer. Set the analyzer to on.
7.
Fill the dispenser with reagent. Examine for leaks.
8.
When the procedure is complete, push F2 > Dispenser > [select dispenser] > E > Init
to start the dispenser operation.
Maintenance
45

### UM PDF p48

8.13 Replace the tubing
Replace all of the analyzer tubing: pinch valve tubing, sample tubing, reagents tubing,
drain and rinse tubing. Tubing sets are available based on the analyzer model.
1.
Replace the tubing and make the connections at the same fittings.
2.
When the procedure is complete, start the analyzer and look for leaks.
8.14 Replace the electrodes
The usual lifespan of an electrode is approximately one year with standard laboratory
use, but the actual lifespan of the sensing module can change based on the type of
samples. Replace the electrode when the slope decreases and readings start to drift.
Before an electrode is replaced, make sure that the unusual measurements are caused
by a defective sensing module.
Refer to the documentation supplied with the electrode for additional information.
8.15 Calibrate the photometer with bi-distilled water
1.
Fill the analysis vessel with demineralized water.
2.
Set the voltage of the sensor output to 9.5 V.
3.
Do a calibration.
The absorbance output value is ~0 mAU.
4.
Drain the analysis vessel.
Maintenance
46

### UM PDF p49

The absorbance output value is approximately 300 mAU.
5.
If no difference is seen between the two absorbance output values, the photometer is
not operating correctly.
8.16 Replace the micropump duckbills
Micropumps are used to dose the reagents into the analysis vessel or to dilute the
sample. Each pulse of the micropump doses about 50 µl (± 1%) of liquid. There are two
types of micropumps available: standalone or installed on a manifold.
When the micropump duckbills are replaced, make sure the duckbill valves stay in the
correct position or the micropump will not operate correctly.
1.
Open the electrical cabinet.
2.
Remove the micropump valve.
3.
Remove and discard the micropump duckbills.
4.
Select the position for the micropump on the manifold. Put a duckbill valve with the
top down in the upper position on the manifold. In the lower position, place the
duckbill with the top pointed towards the outside.
5.
Install the micropump motor. Use the metal pin on the manifold to install the motor in
the correct position.
Note: The metal pin on the manifold only fits on the micropump in one way.
Maintenance
47

### UM PDF p50

8.17 Replace the fuses
D AN G ER
 
Electrocution hazard. Remove power from the instrument before this procedure is
started.
D AN G ER
 
Fire hazard. Use the same type and current rating to replace fuses.
Use only fuses that have the specified current and triggering characteristics. An incorrect
fuse can cause injury and damage. Find the cause of a blown fuse before the fuse is
replaced. The analyzer has the three fuses that follow:
•
F3: Fuse for the power supply, the PC and the controller, 1 A
•
F4: Fuse for the power supply for the valves and pumps, 3.15/4 A
•
F5: Fuse for the sensor, 500 mA
Refer to the illustrated steps that follow to replace a fuse.
8.18 Shut down the analyzer
Do the steps that follow to prepare the analyzer to be stopped for a long period (more
than 3 days):
Maintenance
48

### UM PDF p51

1.
Rinse the sample tubing, reagent tubing, dispenser and analysis vessel with de-
mineralized water or a cleaning solution.
2.
Drain the analyzer to remove all of the liquid.
3.
Remove power from the analyzer.
4.
Remove the electrodes from the analysis vessel. Keep the electrodes with the
supplied electrode cap. Fill the electrode cap with electrolyte so the electrode does
not become dry during storage.
5.
Close the filling gap with the supplied plug to prevent evaporation of the electrolyte.
Note: For storage, do not keep the electrodes in de-mineralized water. Demineralized water
significantly decreases the lifespan of the electrodes.
Maintenance
49

### UM PDF p52

Maintenance
50

### UM PDF p53

Section 9 Troubleshooting
Refer to the following table for common problem messages or symptoms, possible
causes and corrective actions.
Error/Warning message
Possible cause
Solution
Analysis results are unstable
Micropump is defective
Make sure the reagents are dosed
correctly and there is no air in the
tubing.
Peristaltic pump is defective
Make sure that the drain and sample
pump are operating correctly.
Valve is defective
Make sure that the valves (sample,
REF1, REF2, clean) are operating
correctly.
Stirrer is defective
Examine if there is a magnetic stirrer bar
in the analysis vessel and if the solution
is stirred during analysis.
Dispenser is defective
Make sure that the dispenser piston is
filled with liquid and that there is no air
in the tubing.
The position of tubes in the analysis
vessel is not correct
Examine the position of the tubing in the
analysis vessel. Make sure that the
drain tubing is at the back side of the
analysis vessel and in the ringlets. Other
tubing should be above the liquid level.
The reagents have expired.
Prepare a new set of reagents when the
reagent bottles are empty. Flush/Prime
all tubing before a measurement is
started.
E-stop/ Reinitialize the dispenser!
When Emergency stop is pushed, the
dispenser stops and must be started
again.
Examine the dispenser. Push F2 >
Dispenser to start the dispenser again.
Sensor pH/mV error
The pH or mV electrode are defective or
not connected.
Examine if the electrode is connected
correctly. Examine the electrolyte level
in the electrode, refill if necessary.
Titration error
The titration did not measure an EP or
the maximum amount of titration
solution was added without getting an
endpoint pH or mV.
•
Examine if sample solution goes
into the vessel.
•
Examine if the dispenser is filled.
•
Make sure that the sensing part of
the electrode is fully in the sample.
•
Make sure that the electrode is
filled with electrolyte solution.
•
Examine the level of reagents and
titrant solution. Fill if necessary.
Result alarm
The measured result is too high or lower
than the set values in the results (F5 >
Software > Results > Alarm).
•
Identify if the previous calibration
measured correctly (slope ok?).
•
Make sure that the sample
concentration is correct.
•
Identify if the vessel is clean. Clean
if necessary.
51

### UM PDF p54

Error/Warning message
Possible cause
Solution
Sample alarm
No sample found in the analysis vessel
at the start of the analysis.
•
Examine if there is sample in the
sample line. Make sure that there is
not a blockage in the tubing. Make
sure that the valves are operating
correctly. Examine if the pinch valve
tubing has a leakage or does not
stay closed.
•
Make sure that there is sufficient
sample in the vessel and the
photometer operates correctly.
Dispenser alarm
Dispenser is defective
Examine the dispenser. Push F2 >
Dispenser to start the dispenser again.
Event alarm (No air pressure)
There is no pressurized air.
Examine if the pressurized air is
connected and set to on.
DI Alarm (No air pressure, flow alarm)
The external components are defective
(e.g., flow sensor, air pressure sensor)
Examine the connection and status of
the components.
Calculation alarm
There is a mistake in the programming
of the calculation result or when the
infinite result was measured (divide by
0).
Examine the calculation formulas and
the measurement (AI).
No stream selected
The method was started with no
streams selected in the automatic
sequence.
Push F1 > Method > Playlist >
Automatic sequence and select one or
more stream for the method.
Battery discharged
The battery in the display is discharged.
Time and date settings can be lost when
power is removed.
Replace the battery in the display. Refer
to Figure 6 on page 19.
Troubleshooting
52

### UM PDF p55

Section 10 Replacement parts and accessories
WA R NIN G
 
Personal injury hazard. Use of non-approved parts may cause personal injury, damage
to the instrument or equipment malfunction. The replacement parts in this section are
approved by the manufacturer.
Note: Product and Article numbers may vary for some selling regions. Contact the appropriate
distributor or refer to the company website for contact information.
Refer to the manufacturer's website to find the replacement parts and accessories based
on the analyzer part number.
53

### UM PDF p56

Replacement parts and accessories
54

### UM PDF p57



### UM PDF p58

HACH COMPANY World Headquarters
P.O. Box 389, Loveland, CO 80539-0389 U.S.A.
Tel. (970) 669-3050
(800) 227-4224 (U.S.A. only)
Fax (970) 669-2932
orders@hach.com
www.hach.com
HACH LANGE GMBH
Willstätterstraße 11
D-40549 Düsseldorf, Germany
Tel. +49 (0) 2 11 52 88-320
Fax +49 (0) 2 11 52 88-210
info-de@hach.com
www.de.hach.com
HACH LANGE Sàrl
6, route de Compois
1222 Vésenaz
SWITZERLAND
Tel. +41 22 594 6400
Fax +41 22 594 6499
© Hach Company/Hach Lange GmbH, 2018, 2020-2022, 2024-2025. All rights reserved. Printed in Ireland. 
*DOC023.53.90633*

---

## 5. 型号技术数据表原文（DOC0535335366-EZ-sc-Manganese.pdf，PDF p1–p6 逐页照录）

### DS PDF p1

EZ sc Series 
Manganese Analyzers - 
EZ1025sc and EZ2725sc
Applications
• Wastewater
• Drinking Water
• Power Generation
• Surface Water
Reliable Online Monitoring for Dissolved and 
Total Manganese
Monitor free and total manganese with confidence across critical water applications. The Hach® 
EZ1025sc Dissolved Manganese, and EZ2725sc Total Manganese Analyzers provide reliable online 
monitoring of free and total manganese to help operators protect water quality, optimise treatment 
performance, and reduce manual testing. Designed for continuous measurement across challenging 
sample matrices, these analyzers deliver actionable manganese data for drinking water, surface water, 
groundwater, and industrial process applications. EZ1025sc supports dissolved manganese monitoring, 
while EZ2725sc supports total manganese measurement, helping customers match analysis to 
treatment goals, regulations, and sample matrices more confidently. 
Stable Calibration and Repeatable 
Measurement
High-quality materials and robust engineering come together 
in the EZ sc Series to provide 24/7 reliability. Designed for 
long-term performance, it reduces breakdowns and ensures 
consistent operational success. Equipped with advanced 
Manganese monitoring, the EZ sc Series accurately analyses 
Dissolved Manganese to 0.002 mg/L and Total Manganese 
to 0.004 mg/L. This helps maintain compliance with drinking 
water standards and prevents issues like staining and 
corrosion.
Closed Digestion for Total Manganese 
A closed digestion vessel isolates the sample path, 
improving oxidation control and consistency while reducing 
contamination risk, vapor exposure, and digestion-related 
variability during manganese measurement. No cooling 
water, no open vent, and fewer manual handling points 
simplify installation, reduce operator exposure, and help 
increase uptime. 
Choose the Manganese Insight 
Your Process Needs
EZ1025sc supports dissolved manganese monitoring, while 
EZ2725sc adds total manganese measurement, helping 
customers match analysis to treatment goals, regulations, 
sample matrices, and process decisions with greater 
confidence and clarity.
Build Confidence with Ready-to-Use 
Chemistry
Hach ready-to-use reagents and standards reduce 
preparation steps and operator variability. Combined with 
automated calibration, validation, cleaning, reagent routines, 
and photometer checks, standardized chemistry helps reduce 
operator dependency and supports consistent manganese 
measurement with less routine intervention.

### DS PDF p2

2
	
EZ sc Series Manganese Analyzers - EZ1025sc and EZ2725sc
Technical Data*
Model
EZ1025sc
Parameter
Manganese
Range
No Dilution
0.002 - 0.1 mg/L Mn
0.005 - 0.25 mg/L Mn
0.005 - 0.5 mg/L Mn
0.01 - 1 mg/L Mn
Internal Dilution
0.05 - 5 mg/L Mn
0.1 - 10 mg/L Mn
0.25 - 25 mg/L Mn
0.5 - 50 mg/L Mn
0.75 - 75 mg/L Mn
1 - 100 mg/L Mn
Lower Limit of 
Detection (LOD)
No Dilution
0.002 - 0.1 mg/L Mn: 0.002 mg/L
0.005 - 0.25 mg/L Mn: 0.005 mg/L
0.005 - 0.5 mg/L Mn: 0.005 mg/L
0.01 - 1 mg/L Mn: 0.01 mg/L
Internal Dilution
0.05 - 5 mg/L Mn: 0.05 mg/L
0.1 - 10 mg/L Mn: 0.1 mg/L
0.25 - 25 mg/L Mn: 0.25 mg/L
0.5 - 50 mg/L Mn: 0.5 mg/L
0.75 - 75 mg/L Mn: 0.75 mg/L
1 - 100 mg/L Mn: 1 mg/L
Measurement Method
Colorimetric
Power
100 - 240 VAC, 50/60 Hz
Max. power consumption: 120 VA
Precision
Better than 2% full scale range for standard test solutions
Interferences
The ions commonly found in water and wastewater do not interfere. Large quantities of color and 
turbidity interfere. Fats, oil, proteins, surfactants and tar interfere.
Cycle Time
No Dilution
Default: 10 min.
Continuous: 10 min.
Internal Dilution
Default: 15 min.
Continuous: 13 min.
Automatic cleaning
Yes; Frequency freely programmable: 6 hours, 12 hours, daily, weekly
Calibration
Automatic; 2-point; offset or slope; Frequency freely programmable: 6 hours, 12 hours, daily, weekly. 
Note: manufacturer recommends that a calibration is done when the reagents are replaced
Validation
Automatic; Frequency freely programmable: 6 hours, 12 hours, daily, weekly
Ambient Temperature
50 - 86°F (10 - 30 °C)  ± 4 °C deviation at 5 - 95% relative humidity (non-condensing)
Reagent Requirements
Keep between 50 - 86 °F (10 - 30 °C)
Sample Temperature
41 - 86 °F (5 - 30 °C)
Sample Pressure
By external overflow vessel (open to atmospheric pressure)
Sample Flow Rate
100 - 300 mL/min
Sample Quality
Maximum particle size 100 µm, < 0.1 g/L; Turbidity < 50 NTU
Instrument Air
Dry and oil free according to ISA-S7.0.01-1996 quality standard for instrument air. 
Used to flush the instrument in corrosive environement. Min. 0.2 bar - Max. 0.5 bar
Demineralized Water
Internal dilution option: Rinse water & Dilution water 
Drain
Atmospheric pressure, vented, min. Ø 32 mm
Earth Connection
Dry and clean earth pole with low impedance (< 1 Ohm) using an earth cable of > 2.5 mm²
Analog Outputs
Active 0 - 20 mA (or 4 - 20 mA) max. 500 Ohm load, standard: 4, optional: 8
Digital Outputs
Profibus DP or Modbus RTU
Protection Class
IP44
Material
Hinged part: Thermoform ABS, door: PMMA
Wall section: Galvanized steel, powder coated
Dimensions (H x W x D)
740 mm x 500 mm x 340 mm
Weight
Max. 77 lb (35 kg)
Certifications
CE, ETL certified to UL and CSA safety standards, UKCA
*Subject to change without notice.

### DS PDF p3

3
	
EZ sc Series Manganese Analyzers - EZ1025sc and EZ2725sc
Technical Data*
Model
EZ2725sc
Parameter
Manganese, total
Range
No Dilution
0.02 - 1 mg/L Mn(T)
0.004 - 0.1 mg/L Mn(T)
0.01 - 0.25 mg/L Mn(T)
0.01 - 0.5 mg/L Mn(T)
Internal Dilution
0.1 - 5 mg/L Mn(T)
0.2 - 10 mg/L Mn(T)
0.5 - 25 mg/L Mn(T)
Lower Limit of 
Detection (LOD)
No Dilution
0.02 - 1 mg/L Mn(T): 0.02 mg/L
0.004 - 0.1 mg/L Mn(T): 0.004 mg/L
0.01 - 0.25 mg/L Mn(T): 0.01 mg/L
0.01 - 0.5 mg/L Mn(T): 0.01 mg/L
Internal Dilution
0.1 - 5 mg/L Mn(T): 0.1 mg/L
0.2 - 10 mg/L Mn(T): 0.2 mg/L
0.5 - 25 mg/L Mn(T): 0.5 mg/L
Measurement Method
Colorimetric
Power
230 VAC, 50/60 Hz
Max. power consumption: 240 VA
Precision
Better than 3% of full scale for 0.004 - 0.1 mg/L; better than 2% of full scale for all other measuring 
ranges
Cycle Time
No Dilution
Default: 30 min.
Continuous: 27 min.
Internal Dilution
Default: 30 min.
Continuous: 30 min.
Interferences
Large amounts of colour and turbidity interfere. Fats, oil, proteins, surfactants and tar.
Automatic cleaning
Yes; Frequency freely programmable: 6 hours, 12 hours, daily, weekly
Calibration
Automatic; 2-point; Frequency freely programmable: 6 hours, 12 hours, daily, weekly. Note: 
manufacturer recommends that a calibration is done when the reagents are replaced
Validation
Automatic; Frequency freely programmable: 6 hours, 12 hours, daily, weekly
Ambient Temperature
50 - 86 °F (10 - 30 °C) ± 4 °C deviation at 5 - 95% relative humidity (non-condensing)
Reagent Requirements
Keep between 50 - 86 °F (10 - 30 °C)
Sample Temperature
50 - 86 °F (10 - 30 °C)
Sample Pressure
By external overflow vessel (open to atmospheric pressure)
Sample Flow Rate
100 - 300 mL/min
Sample Quality
Maximum particle size 100 µm, < 0.1 g/L; Turbidity < 50 NTU
Instrument Air
Dry and oil free according to ISA-S7.0.01-1996 quality standard for instrument air. 
Used to flush the instrument in corrosive environement. Min. 0.2 bar - Max. 0.5 bar
Demineralized Water
Internal dilution option: Rinse water and Dilution water 
Drain
Atmospheric pressure, vented, min. Ø 32 mm
Earth Connection
Dry and clean earth pole with low impedance (< 1 Ohm) using an earth cable of > 2.5 mm²
Analog Outputs
Active 4 - 20 mA max. 500 Ohm load, standard 4, max. 8 (option)
Digital Outputs
None
Optional: Modbus (TCP/IP, RTU), Profinet, Profibus  DP, Ethernet IP
Protection Class
IP44
Material
Hinged part: Thermoform ABS, door: PMMA
Wall section: Galvanized steel, powder coated
Dimensions (H x W x D)
740 mm x 500 mm x 340 mm
Weight
Max. 77 lb (35 kg)
Certifications
CE, ETL certified to UL and CSA safety standards, UKCA
*Subject to change without notice.

### DS PDF p4

4
	
EZ sc Series Manganese Analyzers - EZ1025sc and EZ2725sc
Dimensions
Enable the Benefits of Smart Monitoring
Hach Service Protects Your Investment
This instrument connects to Claros, Hach’s innovative Water 
Intelligence System. Claros allows you to seamlessly connect 
and manage instruments, data, and process – anywhere, 
anytime. The result is greater confidence in your data and 
improved efficiencies in your operations. To unlock the full 
potential of Claros, insist on Claros Enabled instruments.
With Hach Service, you have a global partner who understands 
your needs and cares about delivering timely, high-quality 
service you can trust. Our Service Team brings unique expertise 
to help you maximize instrument uptime, ensure data integrity, 
maintain operational stability, and reduce compliance risk.

### DS PDF p5

5
EZ sc Series Manganese Analyzers - EZ1025sc and EZ2725sc
Order Information
EZ1025.97
X
X
X
X
X
Measurement range
0.002 - 0.1 mg/L 
0.005 - 0.25 mg/L 
0.005 - 0.5 mg/L 
0.01 - 1 mg/L 
0.05 - 5 mg/L (with internal dilution)
0.1 - 10 mg/L (with internal dilution)
0.25 - 25 mg/L (with internal dilution)
0.5 - 50 mg/L (with internal dilution)
0.75 - 75 mg/L (with internal dilution)
1 - 100 mg/L (with internal dilution)
0
V
Power supply
100 - 240 VAC, 50/60 Hz
0
Number of sample streams
1 stream
1
Outputs
4x mA
8x mA
4x mA + Modbus RTU
8x mA + Modbus RTU
4x mA + Modbus TCP/IP
8x mA + Modbus TCP/IP
4x mA + Profinet
8x mA + Profinet
4x mA + Profibus DP
8x mA + Profibus DP
4x mA + Ethernet/IP
8x mA + Ethernet/IP
4
8
D
E
I
J
N
O
S
T
X
Y
No adaption, “SC4500” version
0T
Accessories
APPAZ0080011 - Overflow Vessel 100 mL for EZ sc
APPAZ0080002 - Moduplex, 2 streams, Pinch Valve, 1/8” OD
APPAZ0080004 - Moduplex, 4 streams, Pinch Valve, 1/8” OD
APPAZ0080008 - Moduplex, 8 streams, Pinch Valve, 1/8” OD
Reagents Manganese
1279142 - Manganese Standard Solution, 1000 mg/L
APPC1025-01 - EZ1025 Manganese Buffer Solution
APPC1025-02 - EZ1025 Manganese Color Solution
APPC1025-03 - EZ1025 Manganese Reducing Reagent
APPC1025-04 - EZ1025 Manganese EDTA Solution

### DS PDF p6

6
EZ sc Series Manganese Analyzers - EZ1025sc and EZ2725sc
DOC053.53.35366.Jul26
Order Information
www.hach.com
EZ2725.97
X
X
X
X
X
Measurement range
0.004 - 0.1 mg/L 
0.01 - 0.25 mg/L 
0.01 - 0.5 mg/L 
0.02 - 1 mg/L 
0.1 - 5 mg/L (with internal dilution)
0.2 - 10 mg/L (with internal dilution)
0.5 - 25 mg/L (with internal dilution)
0
V
Power supply
220 VAC, 50/60 Hz
110 VAC, 50/60 Hz
Max. power consumption: 240 VA
A
B
Number of sample streams
1 stream
1
Outputs
4x mA
8x mA
4x mA + Modbus RTU
8x mA + Modbus RTU
4x mA + Modbus TCP/IP
8x mA + Modbus TCP/IP
4x mA + Profinet
8x mA + Profinet
4x mA + Profinet DP
8x mA + Profinet DP
4x mA + Ethernet/IP
8x mA + Ethernet/IP
4
8
D
E
I
J
N
O
S
T
X
Y
No adaption, “SC4500” version
0T
Accessories
APPAZ0080011 - Overflow Vessel 100 mL for EZ sc
APPAZ0080002 - Moduplex, 2 streams, Pinch Valve, 1/8” OD
APPAZ0080004 - Moduplex, 4 streams, Pinch Valve, 1/8” OD
APPAZ0080008 - Moduplex, 8 streams, Pinch Valve, 1/8” OD
Reagents Total Manganese
1279142 - Manganese Standard Solution, 1000 mg/L
APPC1025-01 - EZ1025 Manganese Buffer Solution
APPC1025-02 - EZ1025 Manganese Color Solution
APPC1025-03 - EZ1025 Manganese Reducing Reagent
APPC1025-04 - EZ1025 Manganese EDTA Solution
APPC2003-05 - EZ2003 Total Manganese Nitric Solution

---

## 6. 方法/试剂表原文（DOC3135394563_2ed.pdf，EZ2725sc，PDF p1–p8 逐页照录）

### MS PDF p1

EZ2725sc Manganese, Total
Analyzer
DOC312.53.94563
Standard range: 0.02 to 1 mg/L Mn
Method
EZ2725sc
Scope and application: For industrial and municipal water.
Test preparation
Before starting
Chemical exposure hazard. Obey laboratory safety procedures and wear all of the personal protective equipment
appropriate to the chemicals that are handled. Refer to the current safety data sheets (MSDS/SDS) for safety protocols.
Review the Safety Data Sheets (MSDS/SDS) for the chemicals that are used. Use the recommended personal protective
equipment. Dispose of chemicals and wastes in accordance with local, regional and national regulations.
Review the Safety Data Sheets (MSDS/SDS) before the bottles are filled or the reagents are prepared.
All chemicals must be of reagent grade, ACS grade or better1. The use of pro-analysis chemicals is recommended. Use of
reagents that are not of sufficient quality can have a negative effect on the analyzer performance.
All EZ analyzers are put through long tests with standard solutions, reagents and dilution water prepared with Type I water or
better water as specified in ASTM D1193-91.
To get the specifications shown on the data sheet, method and reagents sheet and acceptance test reports, the same water
quality (or better) must be used to prepare the standard solutions, reagents and dilution water.
In addition, prepare the standard solutions for an EZ analyzer with water that does not contain the parameter to be
measured or interferences for the method.
When operating the device, always make sure to follow the reagent recommendations given in Reagent consumption
on page 3.
For longer-term storage, keep the reagents in a cold and dark place. Do not keep reagents longer than recommended. If
applicable, keep the reagents in a refrigerator during measurements. Refer to Reagent consumption on page 3 for the
reagent temperature.
The manufacturer recommends to replace the reagents, stock and standard solution at 28-day intervals unless specified
differently in the sections that follow. Do not mix used reagents with freshly prepared reagents. If reagents, standards or DI
water in the containers are replaced, discard all of the container contents in accordance with local, regional and national
regulations. Rinse out all of the containers and then fill each container with freshly prepared new reagent.
Specifications
Specifications are subject to change without notice.
Specification
Details
Analysis method
Formaldoxime colorimetric method
Measurement wavelength
450 nm
Parameter
Long description: Manganese, Total
Short description (default): Mn, Total
Options: None
Unit
mg/L (default); ppm, ppb, µg/L
Precision
The precision value is found on the full-scale range for standard test solutions. Refer to Table 1.
1 Analytical Reagent (AR), Guaranteed Reagent (GR), UNIVAR, AnalaR, Premium Reagent (PR),
ReagentCertified ACS reagent, ACS Plus reagent, puriss p.a. ACS reagent, ReagentPlus
®, TraceCERT
®,
Suprapur
®, Ultrapur
®, or better are also possible.
1

### MS PDF p2

Specification
Details
Cleaning
Automatic or manual; frequency is freely programmable
Calibration
Automatic or manual; 2-point, offset or slope; frequency is freely programmable
Note: The manufacturer recommends that a calibration is done when the reagents are replaced.
Validation
Automatic or manual; frequency is freely programmable
Interferences
The ions commonly found in water and wastewater do not interfere.
Large quantities of color and turbidity interfere. Fats, oil, proteins, surfactants and tar interfere.
Table 1   Measuring ranges 
Range code
Description
LOD (mg/L)
Range (mg/L)
Precision (%)
Cycle time (minutes)
Continuous
Default
A
10% of standard range
0.004 
0.1 
3 
27 
30 
B
25% of standard range
0.01 
0.25 
2 
27 
30 
C
50% of standard range
0.01 
0.5 
2 
27 
30 
0 
Standard range
0.02 
1 
2 
27
30 
V
internal dispenser dilution (factor 5)
0.1 
5 
2 
30 
30 
W
internal dispenser dilution (factor 10)
0.2 
10 
2 
30 
30 
X
internal dispenser dilution (factor 25)
0.5 
25 
2 
30 
30 
Summary of method
Summary
Manganese ions in the water sample react with formaldoxime in an alkaline solution of
ammonium hydroxide to form a strong orange-red color. The absorbance is measured at
a wavelength of 450 nm. EDTA and hydroxylamine hydrochloride (reducing reagent) are
added to minimize the interference of iron (Fe²+ and Fe³+). The sample is first digested
with heat and acid to make sure that all forms of manganese are measured.
Analysis steps
The analyzer mixes the sample with acid in the digester vessel and heats the solution to
110 °C (230 °F) for 10 minutes (default digestion temperature and time). The undissolved
and complexed forms of manganese break apart into a reactive form. After digestion, the
sample temperature is decreased until sufficiently cool.
The digested sample is then moved into the analysis vessel. The initial absorbance value
is measured, which corrects for possible background color in the sample. The color and
buffer reagents are then added and a stir period starts.
After the stir period, the color is fully developed. The EDTA and reducing agent reagents
are added and the final absorbance value is measured. The analyzer uses the
absorbance values and Beer's Law to calculate the concentration of manganese in the
sample.
Calibration
The calibration procedure measures the REF1 solution (Channel 9, REF1 valve) and the
REF2 solution (Channel 10, REF2 valve).
Validation
The validation procedure measures the REF2 solution (Channel 10, REF2 valve).
2
EZ2725sc Manganese, Total Analyzer

### MS PDF p3

Reagent consumption
Table 2, Table 3 and Table 4 show the consumption rate of the reagents and calibration
standards. Examine the consumption of the reagents after 28 days to adjust the
quantities prepared. Refer to Necessary reagents on page 4 to collect the necessary
items to prepare the reagents.
Table 2  Reagent consumption
Product information
Consumption
Recommendation
Code
Label
Product
Each analysis Per 28 days, rate of
1 analysis/30 minutes
Use life Containers
Operation
temperature
Red
Reagent 1 Color
~ 0.5 mL
~ 0.68 L
28 days Plastic; 2.5 L 10 to 30 °C
(50 to 86 °F)
Blue
Reagent 2 Buffer
~ 1 mL
~ 1.4 L
28 days Plastic; 2.5 L 10 to 30 °C
(50 to 86 °F)
Green
Reagent 3 EDTA
~ 0.5 mL
~ 0.68 L
28 days Plastic; 2.5 L 10 to 30 °C
(50 to 86 °F)
Yellow Reagent 4 Reducing
agent
~ 0.5 mL
~ 0.68 L
28 days Plastic; 2.5 L 10 to 30 °C
(50 to 86 °F)
White
Reagent 5 Acid
~ 0.6 mL2
~ 0.8 mL3
~ 0.81 L2
~ 1.1 L3
28 days Plastic; 2.5 L 10 to 30 °C
(50 to 86 °F)
Table 3  Calibration standards
Product information
Consumption
Recommendation
Label
Product
Per calibration
Use life
Containers
REF1 
REF1 standard
~ 0.2 L
28 days
Plastic, 1 L (align with recommendation)
REF2 
REF2 standard
~ 0.2 L
28 days
Plastic, 1 L (align with recommendation)
Table 4  Calibration recommendations
Calibration
Time (minutes)
Recommended frequency
Solutions
No dilution
With dilution
Offset
71
81
—
REF1 
2-point (recommended)
142
162
Reagent replacement (28 days)
REF1 and REF2 
DI water consumption
The volumes shown in Table 5 are an estimation of the consumption for rinse and dilution
water based on a standard operating procedure as given in the specifications of the EZ
analyzer.
Note: Rinse water volumes can increase because of the sample matrix.
Note: The range codes A, B, C, 0 are configured as default without the use of rinse and dilution
water.
Table 5  DI water consumption
Range code
Rinse water Type I
(mL/analysis)
Dilution water Type I
(mL/analysis)
Total (mL/analysis)
Per 28 days, rate of
1 analysis each
30 minutes
A - B - C - 0 (no dilution) —
—
—
—
V - W - X (with dilution)
63 mL
16 mL
79 mL
107 L
2 A - B - C - 0 (no dilution)
3 V - W - X (with dilution)
EZ2725sc Manganese, Total Analyzer
3

### MS PDF p4

Rinse water
If the analyzer does a dilution, a deionized water rinse must be used. If no dilution is
done, use the sample to rinse. If there is a filter panel in front of the analyzer, make sure
that the rinse water also flows through the filter.
Necessary reagents
A reagent kit with mixing instructions is available that decreases the preparation time.
Refer to Table 6. The full list of reagents is shown in Table 7. The product name, formula,
molecular weight, CAS number and the necessary quantity to prepare 1 L of the reagents
are given.
Table 6   Reagent kit for EZ2725sc: APPC2003KTO 
Code
Label
Product
Quantity
Item no.
Red
Reagent 1 
Color
2 L (1x)
APPC1025-02 
Blue
Reagent 2 
Buffer
2 L (1x)
APPC1025-01 
Green
Reagent 3 
EDTA
2 L (1x)
APPC1025-04 
Yellow
Reagent 4 
Reducing agent
2 L (1x)
APPC1025-03 
White
Reagent 5 
Acid
1 L (2x)
APPC2003-05 
—
Stock solution
1000 mg/L Mn
100 mL (1x)
1279142 
Table 7  Reagent list
Solutions
Products
Formula
MW
(g/mol)
CAS number For each 1 L
solution
Reagent 1: Color
Code: Red
Hydroxylamine
hydrochloride
H3NO * HCl
69.49 
5470-11-1 
40 g
Formaldehyde (37%)
CH2O
30.03 
50-00-0 
20 mL
Reagent 2: Buffer
Code: Blue
Ammonium hydroxide
solution (25%)4
NH4OH
35.05 
1336-21-6 
100 mL
Reagent 3: EDTA
Code: Green
EDTA5
C10H14N2Na2O8 *
2H2O
372.2 
6381-92-6 
37.22 g
Reagent 4: Reducing
agent
Code: Yellow
Hydroxylamine
hydrochloride
H3NO * HCl
69.49 
5470-11-1 
10 g
Reagent 5: Acid
Code: White
Nitric acid (65%)
HNO3
63.01 
7697-37-2 
69 mL
Stock solution
Manganese (II) nitrate
tetrahydrate
MnN2O6 * 4H2O
251.01 
20694-39-7 
4.5688 g
Nitric acid (65%)
HNO3
63.01 
7697-37-2 
35 mL
REF1 calibration standard Deionized water
(Type I or better)
—
—
—
—
REF2 calibration standard 1000 mg/L Mn stock
solution
—
—
—
Refer to Table 8
on page 6.
Validation standard
(optional)
REF2 calibration
standard
—
—
—
Refer to Validation
standard
on page 6.
Cleaning solution
(optional)
Hydrochloric acid (36%)
HCl
36.46 
7647-01-0 
41.5 mL
4 Density: 0.91 g/mL (20 °C)
5 Ethylenediaminetetraacetic acid disodium salt dihydrate
4
EZ2725sc Manganese, Total Analyzer

### MS PDF p5

Reagent preparation
As an alternative to the reagent kit, the user can prepare the reagents as follows. Refer to 
Table 7 on page 4 to collect the applicable items. To calculate the correct reagent
quantity, refer to Reagent consumption on page 3.
Make sure to discard the remaining solution from the analyzer bottles before new
reagents are added.
Reagent 1: Color
1.
Add 500 mL of deionized water to a beaker.
2.
Add 40 g of hydroxylamine hydrochloride (H3NO * HCl).
3.
Mix until fully dissolved.
4.
Add 20 mL of formaldehyde solution, 37% (CH2O).
5.
Fully mix the solution.
6.
Pour the solution into a 1000-mL volumetric flask.
7.
Add deionized water to the mark.
8.
Fully mix the solution.
The reagent is stable for 2 weeks.
Reagent 2: Buffer
1.
Add 500 mL of deionized water to a beaker.
2.
Add 100 mL of ammonium hydroxide solution, 25% (NH4OH).
3.
Fully mix the solution.
4.
Pour the solution into a 1000-mL volumetric flask.
5.
Add deionized water to the mark.
6.
Fully mix the solution.
The reagent is stable for 1 month.
Reagent 3: EDTA
1.
Add 500 mL of deionized water to a beaker.
2.
Add 37.22 g of EDTA (ethylenediaminetetraacetic acid disodium salt).
3.
Mix until fully dissolved.
4.
Pour the solution into a 1000-mL volumetric flask.
5.
Add deionized water to the mark.
6.
Fully mix the solution.
The concentration of the EDTA reagent is 0.1 M EDTA.
Reagent 4: Reducing agent
1.
Add 500 mL of deionized water to a beaker.
2.
Add 10 g of hydroxylamine hydrochloride (H3NO * HCl)
3.
Mix until fully dissolved.
4.
Pour the solution into a 1000-mL volumetric flask.
5.
Add deionized water to the mark.
6.
Fully mix the solution.
Reagent 5: Acid
1.
Add 500 mL of deionized water to a beaker.
2.
Slowly mix in 69 mL nitric acid (HNO3, 65%).
3.
Pour the solution into a 1000-mL volumetric flask.
EZ2725sc Manganese, Total Analyzer
5

### MS PDF p6

4.
Add deionized water to the mark.
5.
Fully mix the solution.
Calibration standards
Calibrations are completed with two standards: a REF1 calibration standard and a
REF2 calibration standard. The REF2 calibration standard is a dilution of a stock solution.
Stock solution
Prepare a 1000-mg/L Mn stock solution as follows. Refer to Necessary reagents
on page 4 to collect the applicable items.
1.
Add 300 mL of deionized water to a beaker.
2.
Add 4.5688 g manganese (II) nitrate tetrahydrate (MnN2O6 * 4H2O).
3.
Mix until fully dissolved.
4.
Slowly add 35 mL of concentrated nitric acid (HNO3, 65%).
5.
Fully mix the solution.
6.
Pour the solution into a 1000-mL volumetric flask.
7.
Add deionized water to the mark.
8.
Fully mix the solution.
REF1 calibration standard
Use deionized water for the REF1 calibration standard.
REF2 calibration standard
Dilute the stock solution to prepare the REF2 calibration standard.
1.
Use a pipet to add the applicable quantity (mL) of the stock solution into a 1000-mL
volumetric flask. Refer to Table 8.
2.
Add deionized water to the mark.
3.
Fully mix the solution.
Table 8  Calibration standard preparation
Range code
REF2 concentration (mg/L Mn)
Quantity (mL) of stock solution
A
0.1 
0.1 
B
0.25 
0.25 
C
0.5 
0.5 
0 
1 
1 
V
5 
5 
W
10 
10 
X
25 
25 
Validation standard
By default, the automatic validation procedure is not enabled. When enabled, the default
validation standard is the REF2 calibration standard. For best results, do not use the
same solution that was used for calibration. Use a different standard solution from a
different source for the validation standard. The concentration of the validation standard
must be within the measuring range of the analyzer.
Before validation, connect the REF2 sample line to the validation standard. After
validation, connect the REF2 sample line to the REF2 calibration standard again. For
multi-channel setups, a different channel can be used.
Cleaning solution
By default, the automatic cleaning procedure is not enabled. When enabled, the default
volume of cleaning solution that is used during each cleaning cycle is 30 mL.
6
EZ2725sc Manganese, Total Analyzer

### MS PDF p7

The cleaning procedure must prevent the collection of chemicals in the analyzer. For an
accurate cleaning procedure, examine the cleaning solution and the cleaning interval for
each application. Make sure that the cleaning procedure is sufficient. Change the
cleaning procedure if necessary.
The manufacturer recommends to use a 0.5 M hydrochloric acid (HCl) solution. Refer to 
Necessary reagents on page 4. Prepare the solution as given in the steps that follow or
use a commercially available solution.
1.
Add 500 mL of deionized water to a beaker.
2.
Slowly mix in 41.5 mL of concentrated hydrochloric acid (HCl, 36%).
3.
Pour the solution into a 1000-mL volumetric flask.
4.
Add deionized water to the mark.
5.
Fully mix the solution.
EZ2725sc Manganese, Total Analyzer
7

### MS PDF p8

HACH COMPANY
WORLD HEADQUARTERS
Telephone: (970) 669-3050
FAX: (970) 669-2932
FOR TECHNICAL ASSISTANCE, PRICE INFORMATION AND ORDERING:
Call
800-227-4224
Contact the HACH office or distributor serving you.
www.hach.com
techhelp@hach.com
In the U.S.A. –
Outside the U.S.A. –
On the Worldwide Web –
; E-mail –
toll-free
© AppliTek NV/SA, 2024–2026. All rights reserved. Original instructions. Printed in Ireland. 
04/2026, Edition 3
