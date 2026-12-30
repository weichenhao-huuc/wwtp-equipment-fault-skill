# Hydrotech Drumfilter HDF 12/16/20/24 Series 转鼓微滤机 操作与维护手册摘录（英文原文；ManualsLib 第三方公开全文副本）

> 来源说明：本文件摘自 Hydrotech AB（A Veolia Solutions & Technologies Company）《Operation & maintenance manual, Drum filter HDF 12/16/20/24 -series》（40 页，英文）。本轮实际访问的是 ManualsLib 公开全文阅读页（逐页可见，非厂家官网直链 PDF）：`https://www.manualslib.com/manual/1606056/Veolia-Hydrotech-12-Series.html`；故障表在 p37。本文件为主审整合后的 active 主源摘录，配套条目、目录、未知型号树与测试见仓库。

- 文档：`Operation & maintenance manual, Drum filter HDF 12/16/20/24 -series`（页脚/正文标题作 `Operation & maintenance manual, Drum filter HDF 12/16/20/24 -series`）
- 制造商：`Hydrotech AB (A Veolia Solutions & Technologies Company)`，`Mejselgatan 6, 235 32 Vellinge, Sweden`，Tel. +46 (0)40 42 95 00（p1）
- 文档号/版本：封面与内文未见文档号、版次或出版日期；封面仅印 `SERIAL NO: ....`（未填写）。不得补造文档号或版本。
- 页数/语言：40 页；英文
- 主源 URL：`https://www.manualslib.com/manual/1606056/Veolia-Hydrotech-12-Series.html`；故障表页：`https://www.manualslib.com/manual/1606056/Veolia-Hydrotech-12-Series.html?page=37#manual`
- 来源性质：`third_party_copy`（ManualsLib 公开全文阅读页，逐页可读 40 页原厂手册的完整副本；未找到厂家官网可直接下载的 PDF 直链。主审按 `fiber-disc-filter-huadian` 先例有条件接受为 active 主源，来源性质如实登记，不改标 official_pdf）
- 覆盖型号：`Hydrotech Drumfilter HDF 12, 16, 20 and 24 series`（封面）；p5 明确“includes HDF12, in 16, 20 and 24 series. Exception: HDF16-1G”（即 HDF 12/16/20/24 系列，**不含 HDF16-1G**）。p9 章节标题只写 `12, 16, & 20 -SERIES`，与封面/p5 的 24 系列表述不一致，照录存疑。
- line id：`microfilter-hydrotech-hdf12`（主审核定）
- 边界：本手册只覆盖 Hydrotech HDF 12/16/20/24 系列常压重力式转鼓微滤机本体及随机/选配接口（转鼓、滤板/滤布、槽体/机架、反洗喷嘴与反洗管、液位传感器、PFC 控制柜、驱动电机/蜗轮蜗杆减速机/链条、可选反洗水过滤器/外接反洗电磁阀/化学清洗小车/变频器 HPC 等，按手册实际所列）；不是转鼓格栅（`drum-screen`）、纤维转盘滤池（`fiber-disc-filter`）、自清洗过滤器（`self-cleaning-filter`）、砂滤池/滤头滤板、BAF、MBR/超滤/反渗透膜系统、叠螺/带式/离心脱水机、独立泵类/鼓风机/加药装置或独立控制柜。手册未包含独立反洗泵、独立加药装置、PLC 通信协议或外部管路系统；可选化学清洗小车/HPC 只在手册列出的控制接口范围内，不外扩为独立设备条目。

## 1. 手册卡与候选对比（A1）

### 1.1 章节结构（据目录 p2–4）

- `1. Introduction`（p5）：Hydrotech Drumfilter HDF12,16,20,24 series；p5 覆盖范围与 HDF16-1G 例外
- `2. Safety instructions`（p6–8）：2.1 安全须知、2.2 电气安全、2.3 高压清洗安全、2.4 化学品安全、2.5 锁定/挂牌、2.6 警告标签、2.7 维修前安全说明
- `3. Hydrotech drum filter 12, 16, & 20 -series`（p9–11）：3.1 总览与主要部件（图 3.1，p9–10）；3.2 识别（图 3.2，p11）
- `4. Reception and handling`（p12）
- `5. General installation instructions`（p13–14）：5.1 接收检查、5.2 吊装、5.3 电气连接、5.4 等电位连接、5.5 检查转鼓转向、5.6 管道连接、5.7 反洗系统、5.8 滤机布置间距
- `6. Start-up and operation`（p15–19）：6.1 启动前检查、6.2 启动/运行模式（HAND/AUTO）、6.2.2 HAND 连续旋转/反洗、6.2.3 AUTO 液位自动控制、6.2.4 液位差、6.2.5 液位传感器调整、6.2.6 液位继电器设定、6.2.7 时间继电器延时、6.3 反洗系统
- `7. Function`（p20）：7.1 预期用途、7.2 非预期用途、7.3 过滤与反洗过程
- `8. Maintenance/service`（p21–36）：8.1 反洗系统（8.1.1 常规喷嘴/自清洁喷嘴）、8.2 反洗水过滤器、8.3 轴承润滑、8.4 滤板/滤布（高压清洗、化学清洗、更换）、8.5 驱动链条（磨损、张紧、调整、更换）、8.6 驱动电机/蜗轮蜗杆、8.7 液位传感器、8.8 入口密封、8.9 维护周期表、8.10 长期停用
- `9. Troubleshooting`（p37）：**1 张 3 列表（Problem / Possible cause / Solution），2 个问题、8 条原因行（1A–1D、2A–2D）**
- `Symbols`（p38）；`Manuals & technical information`（p39）；封底（p40）

### 1.2 候选对比

1. **采用为主源：Hydrotech《Operation & maintenance manual, Drum filter HDF 12/16/20/24 -series》（ManualsLib 公开全文，40 页，英文）** — p37 有逐行可核对的 `Problem / Possible cause / Solution` 故障表，2 个问题、8 条原因行（1A–1D、2A–2D），每行原因与处置按字母 A–D 一一对应；覆盖安装、启动、运行、功能、维护、故障，覆盖 HDF 12/16/20/24 系列（p5 例外 HDF16-1G）。来源为 `third_party_copy`，已实际逐页读取 p37 及手册关键页核对原文。
2. **未采用：WCSEE《3FBO Microscreen — Installation, Operation & Maintenance Manual》（Marlowe Environmental Services 公开 PDF，46 页，2022-11-29）** — 虽然也是具名转鼓微滤机完整手册，但第 11 节 Troubleshooting 为 a)–f) 分症状的条列叙述，并非结构化故障表；多条原因（如“filter overloaded”“filter capacity is exceeded”）没有对应处置，不能按“故障现象—原因—处置”逐行一一核对，不满足本任务“完整故障表”门槛。仅作边界，不拼版。
3. **未采用：Hydrotech HDF501 Series Operation and Maintenance（ManualsLib，26 页，英文）** — 同品牌不同系列，p24 有 Troubleshooting 表；本轮只选一条主源，不拼版，未作为主源。其型号范围（HDF501 系列）与本轮 HDF 12/16/20/24 不同，不得混用。
4. **未采用：DVS Filtertechniek《Quick Guide Drum Filter》（2023，12 页）** — 仅为快速指南且面向锦鲤池/池塘鼓式过滤，非市政污水/水处理完整 IOM，不满足完整手册与行业适用性。
5. **未采用：Aqua Exclusive《RDF 100 PRO Drum Filter — Owner's Manual》（2024-06，28 页）** — 池塘/水产养殖用转鼓微滤机，非市政污水/给水微滤机完整 IOM；不采用。
6. **未采用：Pentair PR Aqua Rotofilter 手册线索** — 搜索结果未能取得可读全文 PDF，未核验其故障表；已有满足故障表门槛的 Hydrotech 主源，不再拼版。

### 1.3 结构、原理与成套组成（据 p9–11、p16–20）

- 用途与原理（p20）：用于**常压（无压）水流系统**去除固体颗粒的机械过滤设备；`The filter is not a pressure vessel.` 水靠重力从转鼓内部流向外部的滤板/滤布，固体颗粒被截留在滤布内侧；截留物使过流减小、鼓内水位上升；水位到达液位传感器后，在 AUTO 模式下启动转鼓旋转与反洗；反洗喷嘴从转鼓外侧喷淋干净反洗水，把滤板上的固体冲入污泥槽并随反洗水靠重力排出（p20）。
- 运行模式（p18–19）：HAND = 连续旋转/连续反洗；AUTO = 液位自动控制（液位传感器触发，液位降到传感器以下后经时间继电器延时停反洗）。
- 主要组成（按 p9–11 图 3.1 与正文实际所列）：转鼓（drum）与滤板/滤布（filter panels/filter fabric，装在滤板外侧）；槽体/机架（tank/frame）；进水口/出水口；污泥槽/污泥出口（sludge trough）；反洗喷管与喷嘴（backwash nozzles，装在转鼓外侧）；反洗水过滤器（wash water filter，可选，p24）；液位传感器（level sensor，导电式）；PFC 控制柜（控制盘面见 p16：`DRUM DRIVE TRIPPED`、`PUMP TRIPPED`、`DRY RUNNING`、`RESET DRY RUNNING`、`OPERATION MODE`、`PUMP`、`CLEANING START`、`CLEANING`、`CLEANING SEQUENCE START`、主电源开关）；驱动电机/蜗轮蜗杆减速机/链条（p29）；支撑轮/中心轴滑动轴承（p25）；入口橡胶密封（p35）；可选外接反洗水电磁阀（p18，AUTO 模式下用电磁阀代替反洗泵）、可选化学清洗小车 HCT、可选 HPC 变频清洗程序。手册未列独立进水提升泵、独立污泥泵/外排泵、独立加药装置或 PLC 型号。
- 主要参数/阈值：
  - 覆盖型号：HDF12，16，20，24 系列，**不含 HDF16-1G**（p5）。
  - 最高允许鼓内外水位差：`450 mm`；超过会损坏滤布（p15）。
  - 液位传感器安装位置：溢流堰以下 `50–100 mm`（p18）。
  - 反洗水系统压力：`7–9 bar`（p19）。
  - 反洗水管路：新接反洗水管至少冲洗 `10 minutes` 后再接滤机，并检查喷嘴不堵塞（p14）。
  - 进水管道流速：不超过 `1 m/s`；排泥管最小下坡 `1%`（p14）。
  - 维护间距：建议四周 `1000 mm`，无法满足时不少于 `600 mm`（p14）。
  - 等电位连接：电缆截面 `10–16 mm2`（p14）。
  - HDF16/20/24 必须带变频器；变频器最低 `ramp up 5 seconds`、`ramp down 3 seconds`（p16）；标准频率 `50 Hz`（p16）。
  - 首次运行 2 个工作周或 80 小时后复紧螺栓/接头（p19）。
  - 反洗水过滤器压差：压力表比正常压力低超过 `0.5 bar` 时应清洗（p24）。
  - 高压清洗：最高 `80 bar`；喷嘴与滤布保持至少 `200 mm` 并持续移动；严禁将喷嘴直接对准滤布，否则必须更换滤布（p26）。
  - 驱动链条非张紧侧挠度：`5–15 mm`（p29）。
  - 滤布化学清洗：`4–5% HCl` 或 `1–2% NaClO`（p26，仅作手册原文参数，不外推其他药剂）。
  - 液位继电器灵敏度：高电导/低电阻水质（如海水）用 `L` 档，低电导/高电阻水质用 `H` 档（p18）；灵敏度范围选择 `H / S / L`（p18）。
  - 液位传感器/液位继电器安装调试：下方调节螺钉必须始终指向标有 `EMPTY` 的一侧；上方调节螺钉在 `MIN` 与 `MAX` 之间调整灵敏度（p18）。
- 维护（p21–36）：
  - 反洗系统最常见故障是喷嘴堵塞（p21）：反洗水中的颗粒和/或管路生物污垢造成；清洗喷嘴用压缩空气或塑料刷，严禁钢丝刷/金属针；喷嘴螺母只许四分之一圈拆装，装回必须到位，否则喷嘴头脱落的水射流会损坏滤布（p21–22）。
  - 滤板高压清洗/化学清洗（p26）：自动反洗频率增加说明需要人工清洗；高压清洗按 p26；化学清洗按 p26（HCl/NaClO）。
  - 滤板更换（p28）：断电挂牌，松开张紧带螺母，取出旧滤板/装入新滤板，按步骤复紧张紧带；启动前按 6.1 重启检查。
  - 驱动链条（p29–31）：检查磨损、张紧（5–15 mm）、调整、更换。
  - 液位传感器/继电器（p18、p37）：按 p18 设定；故障查 p37。
  - 手册维护周期表见 p36（8.9，按手册表执行；本摘录不逐项抄表）。

## 2. 故障表逐行清单（A2，p37 原文）

> 表位：p37 `9. TROUBLESHOOTING`，3 列表头 `Problem / Possible cause / Solution`。共 **2 个 Problem、8 条原因行（1A–1D、2A–2D）**；每个字母原因对应同字母 Solution。`cause_key` 按“章节号-r行号”编号为 `9-r1`～`9-r8`。

| cause_key | Problem（原文 quote） | Possible cause（原文 quote） | Solution（原文 quote） | 项目译文（原因→处置） |
|---|---|---|---|---|
| `9-r1` | `1. The filter does not start despite the water level in the drum having reached the level sensor.` | `A. The water has low conductivity.` | `A. Increase the sensitivity by turning the selector for the level relay towards MAX. If this does not help, you can change the sensitivity range to a more sensitive setting (see 6.2.6).` | 鼓内水位已到液位传感器但滤机不启动 / 水的电导率低 → 将液位继电器灵敏度旋钮向 MAX 方向调高；若无效，按 6.2.6 将灵敏度范围改到更高灵敏度档。 |
| `9-r2` | `1. The filter does not start despite the water level in the drum having reached the level sensor.` | `B. The sensor is not correctly earthed. For detection, the sensor's lower section must have electrical contact with the filter frame via the water. A cable from the level relay is connected to the filter frame.` | `B. Check that all cables are free from damage and the screw threaded into the filter frame for tightness.` | 同上 / 传感器未正确接地（检测要求传感器下段经水与滤机机架电气接触；液位继电器有一根电缆接到滤机机架） → 检查所有电缆无损伤，并检查拧入滤机机架的螺钉是否紧固。 |
| `9-r3` | `1. The filter does not start despite the water level in the drum having reached the level sensor.` | `C. The level relay is defective. The red LED on the level relay should light for as long as the water is in contact with the sensor. The green LED should always be on (when the relay is powered).` | `C. Replace the defective level relay.` | 同上 / 液位继电器损坏（正常时水与传感器接触期间液位继电器红灯应亮，通电时绿灯应常亮） → 更换损坏的液位继电器。 |
| `9-r4` | `1. The filter does not start despite the water level in the drum having reached the level sensor.` | `D. The FILL/EMPTY selector is in the FILL position.` | `D. Set the selector to the EMPTY position.` | 同上 / FILL/EMPTY 选择开关在 FILL 位 → 将选择开关置于 EMPTY 位。 |
| `9-r5` | `2. The filter does not stop after the time set on the time relay.` | `A. There is permanent contact between the level sensor and the filter tank/frame.` | `A. Remove anything that could create contact between the sensor and the filter tank/frame, e.g. biological growth.` | 时间继电器设定时间到后滤机仍不停 / 液位传感器与滤机槽体/机架之间存在持续接触 → 清除传感器与槽体/机架之间可能造成接触的异物，例如生物附着/生物垢。 |
| `9-r6` | `2. The filter does not stop after the time set on the time relay.` | `B. The level relay is set to excessively high sensitivity.` | `B. Reduce the level sensor's sensitivity by setting the level relay towards MIN sensitivity. If this is not enough, switch to a lower sensitivity range (see 6.2.6).` | 同上 / 液位继电器灵敏度设定过高 → 将液位继电器向 MIN 方向调低液位传感器灵敏度；若仍不够，按 6.2.6 切换到更低灵敏度范围。 |
| `9-r7` | `2. The filter does not stop after the time set on the time relay.` | `C. The time relay is defective. When the red LED on the level relay is on, the red LED on the time relay should also be on for as long as the water is in contact with the level sensor, plus the time set on the time relay. The green LED should always be on (when the relay is powered).` | `C. Replace the defective time relay.` | 同上 / 时间继电器损坏（正常时液位继电器红灯亮时，时间继电器红灯应在水与液位传感器接触期间并加上时间继电器设定延时的时间内保持亮；通电时绿灯应常亮） → 更换损坏的时间继电器。 |
| `9-r8` | `2. The filter does not stop after the time set on the time relay.` | `D. The level relay is defective. The red LED does not turn off when the water level drops below the sensor's level.` | `D. Replace the defective level relay.` | 同上 / 液位继电器损坏（水位降到传感器以下时红灯不熄灭） → 更换损坏的液位继电器。 |

### 2.1 逐行核对说明（A 区）

- `9-r1` 与 `9-r6` 是方向相反的两条灵敏度问题：`9-r1` 为“低电导率导致不启动”，向 MAX 调高或改更高灵敏度档；`9-r6` 为“灵敏度过高导致不停”，向 MIN 调低或改更低灵敏度档。不得互相套用或合并。
- `9-r3` 与 `9-r8` 同为 `The level relay is defective.`，但现象与 LED 判据不同：`9-r3` 属“水位已到传感器仍不启动”，红灯应亮但异常；`9-r8` 属“水位已低于传感器仍不停”，红灯应熄灭却不熄灭。保留 2 行 2 key，不合并。
- `9-r2` 的处置原文只要求“检查电缆无损伤、检查拧入机架的螺钉紧固”，没有写清洁电极；`9-r5` 才写清除传感器与槽体/机架之间的接触异物（如生物附着）。不得把 `9-r5` 的清洁处置挪到 `9-r2`。
- `9-r4` 的 FILL/EMPTY 选择开关与 p18 的“下方调节螺钉必须始终指向 EMPTY 侧”为同一开关/螺钉的不同表述；原文照录，B 条目不要把 `FILL/EMPTY` 写成 `AUTO/HAND`。
- p37 仅此 8 条原因；手册 p21–35 的喷嘴堵塞、滤布堵塞/破损、驱动链条磨损、轴承润滑、反洗水过滤器压差、高压清洗、化学清洗、滤板更换、入口密封泄漏等均属维护/保养章节，**不在 p37 故障表内**，本次不生成 cause_key、不新增原因；B 条目如要写这些只能作为维护提示，不能冒充故障表原因。
- p37 未给“低电导率”的具体电导率阈值、液位继电器型号/端子号、时间继电器可调范围、喷嘴数量/流量、PLC 寄存器/报警码；不得补造。

## 3. 与现有条目的差异、阈值、传感器、疑点（A3）

### 3.1 与现有条目的差异

- **对 `microfilter` 新类型**：本系列是常压重力式转鼓微滤机（微滤机/转鼓微滤），以转鼓+滤板/滤布+反洗喷嘴+液位传感器/继电器为核心；与转鼓格栅（`drum-screen`）的栅条/筛筒截留栅渣、与纤维转盘滤池（`fiber-disc-filter`）的盘片+滤布+反洗抽吸、与自清洗过滤器（`self-cleaning-filter`）的压力容器+压差/水力驱动均不同。新增的是 `microfilter-hydrotech-hdf12` 一条 active 线，不并入上述类型。
- **对 `drum-screen-wastex-rds`**：WasTex/转鼓格栅按栅隙截留栅渣并刮渣/输送，Hydrotech 为滤布微滤并靠液位触发反洗；不得把格栅的栅隙、栅渣压榨、刮渣板条目或故障原因套到本系列。
- **对 `fiber-disc-filter-huadian`**：纤盘滤池为多个盘片+滤布+抽吸/反洗，故障多围绕盘片/滤布/污泥泵/反洗抽吸；Hydrotech HDF 为单个转鼓+滤板+外喷淋反洗+液位继电器/时间继电器；不得把纤盘滤池的“滤布堵塞/抽吸负压/污泥泵”等条目直接搬入本系列。
- **对 `self-cleaning-filter-amiad-m100`**：Amiad 为压力容器（最小 2.5 bar、最大 10 bar）+水力涡轮驱动+压差 0.5 bar 触发自清洗；Hydrotech HDF 为常压、非压力容器、液位传感器触发、反洗水压力 7–9 bar。不得套用 Amiad 的压差触发、排污阀、转子腔压力等阈值/原因。
- **对泵/阀/加药/风/脱水/除臭/消毒类**：本手册不含独立反洗泵、独立加药装置、独立控制柜或脱水机；选配外接反洗电磁阀/化学清洗小车/HPC 仅作接口说明，不另建泵/阀/加药/控制柜条目，不把泵类/阀门/加药条目故障直接套入。

### 3.2 阈值、传感器与关键数字（仅本手册原文）

- 最高鼓内外水位差 `450 mm`（p15）；超过会损坏滤布。
- 液位传感器位置 `50–100 mm` below overflow wall（p18）；导电式，依靠传感器下段经水与槽体/机架接触（p37 `9-r2`）。
- 液位继电器：灵敏度调节 `MIN–MAX`，范围 `H / S / L`；高电导/低电阻水（如海水）用 `L`，低电导/高电阻水用 `H`（p18）；下方调节螺钉始终指向 `EMPTY`，上方螺钉调灵敏度（p18）；p37 另有 `FILL/EMPTY` 选择开关（`9-r4`）。
- 时间继电器：用于液位降到传感器以下后延时停反洗；具体可调时间范围手册未给（p18–19、p37 `9-r7`）。
- 反洗水压力 `7–9 bar`（p19）；反洗水管新接需先冲洗至少 `10 minutes`（p14）。
- 反洗水过滤器：压差比正常低 `> 0.5 bar` 时清洗（p24）。
- 高压清洗 `max 80 bar`，喷嘴距滤布至少 `200 mm` 并持续移动，严禁直接对准滤布（p26）。
- 驱动链条挠度 `5–15 mm`（p29）；HDF16/20/24 变频器最低 ramp up 5 s / ramp down 3 s（p16）；标准频率 50 Hz（p16）。
- 进水速度 ≤ `1 m/s`；排泥管下坡 ≥ `1%`；维护间距建议 `1000 mm`、最小 `600 mm`；等电位电缆 `10–16 mm2`（p14）。
- 首次运行 2 个工作日/80 h 后复紧螺栓/接头（p19）。
- 滤布化学清洗 `4–5% HCl` 或 `1–2% NaClO`（p26）；不得外推其他药剂/浓度。

### 3.3 不确定点与疑点（必须保留给主审）

1. **来源性质**：本主源为 ManualsLib 公开全文副本（`third_party_copy`），不是厂家官网直链 `official_pdf`；文档号/版次/日期在手册上未标注，封面 `SERIAL NO` 空白；主审需决定是否接受 `third_party_copy` 作为本轮 active 主源，如坚持 `official_pdf` 则本线需停用/重找官方直链 PDF。
2. **型号范围表述不一致**：封面写 HDF 12/16/20/24 series，p5 写 includes HDF12, in 16, 20 and 24 series. Exception: HDF16-1G；p9 章节标题只写 `12, 16, & 20 -SERIES`（漏 24）。按封面+p5 取 12/16/20/24 且排除 HDF16-1G，条目须写明不覆盖 HDF16-1G；不要把 24 系列或 HDF16-1G 当作已覆盖。
3. **故障表范围很窄**：p37 仅 2 个问题、8 条原因，全部集中在“液位传感/液位继电器/时间继电器/FILL-EMPTY 选择/灵敏度”控制链；手册维护章节中的喷嘴堵塞、滤布堵塞/破损、驱动链条磨损、轴承、反洗水过滤器、入口密封、高压清洗、化学清洗等**不是 p37 故障表行**，不生成 cause_key。主审核定按 2 条条目/8 原因收录（一个 Problem 一条条目），不可为凑数把维护章节写成故障原因。
4. **9-r2 处置边界**：原文只查电缆损伤和机架螺钉紧固，没有写“清洁电极”；不得补写。`9-r5` 才写清除传感器与槽体/机架间接触异物（如生物附着）。
5. **9-r4 开关术语**：p37 用 `FILL/EMPTY selector`；p18 写下方调节螺钉指向 `EMPTY` 侧。二者按原文分别保留，不强行统一为 `AUTO/HAND` 或 `FILL/EMPTY` 面板档位。
6. **无电气参数**：手册未给液位继电器/时间继电器型号、端子号、额定电压、时间范围、传感器材质/长度、PLC/通信协议/报警码、反洗泵参数、喷嘴数量/型号/流量；不得编造。
7. **选配项覆盖边界**：反洗水过滤器、外接反洗电磁阀、化学清洗小车、HPC 变频器在手册中为可选/特定配置；p37 故障表提到泵（`PUMP` 指示灯、`PUMP TRIPPED`），但未列泵本体故障排查。B 条目只按故障表 8 行，不写泵/电磁阀/过滤器本体故障条目；如主审要纳入选配，需另立范围。
8. **英文拼写/大小写照录**：`9-r1` `low conductivity`；`9-r4` `FILL/EMPTY`；`9-r5` `filter tank/frame`；`9-r8` `the sensor's level` 均按 p37 原文照录；翻译统一用“液位继电器/时间继电器/液位传感器”，不要改写成 PLC 或液位计。

## 4. 改动文件（A4）

- 新增：`references/manuals/microfilter-hydrotech-hdf12.md`（本文件）
- 更新：`子agent交接/共享施工单-内容扩充152-微滤机转鼓微滤.md` 的 A 区、C 区
- 未改动：`references/catalog.yaml`、`references/faults/`、`references/cases/`、`references/unknown-trees/`、`tests/`、`README.md`、`SKILL.md`、`docs/`（均按 A+C 岗权限不动）
