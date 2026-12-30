# Amiad Filtomat M100 Series（M104XLP / M106XLP / M108LP / M110P，Electronically-Controlled）自清洗过滤器 安装、操作与维护手册摘录（英文原文）

> 来源说明：本文件摘自 Amiad Water Systems Ltd. 官网公开 PDF《Filtomat M100 Series — Models: M104XLP, M106XLP, M108LP, M110P — Electronically-Controlled — Installation, Operation and Maintenance Instructions》（Ref: 910101-000443 / 10.2021，31 页，英文）。本文件为主审整合后的 active 主源摘录，配套条目、目录与测试见仓库。

- 文档：`Filtomat M100 Series — Models: M104XLP, M106XLP, M108LP, M110P — Electronically-Controlled — Installation, Operation and Maintenance Instructions`
- 制造商：`AMIAD Water Systems Ltd.`（Amiad Water Systems Ltd., D.N. Galil Elyon 1, 1233500, Israel）
- 文档号/版本：`Ref: 910101-000443 / 10.2021`；封面标注 `Original Instructions`
- 页数/语言：31 页；英文
- 主源 URL：https://amiad.com/wp-content/uploads/2021/11/M104XLP-M106XLP-M108LP-M110P_-Electronic_910101-000443_-CE_10.2021_EN.pdf
- 来源性质：`official_pdf`（Amiad 官网公开的完整原厂 IOM PDF）
- 覆盖型号：`M104XLP / M106XLP / M108LP / M110P`（4 / 6 / 8 / 10" 进/出口，100 / 150 / 200 / 250 mm）；电子控制版（Electronically-Controlled）
- line id：`self-cleaning-filter-amiad-m100`（主审核定）
- 边界：本手册只覆盖 Filtomat M100 系列电子控制版自清洗过滤器本体及其随机控制接口；不是纤维转盘滤池（`fiber-disc-filter`）、转鼓格栅/转鼓微滤、砂滤池/滤头滤板、MBR、超滤/反渗透膜组件、篮式/Y 型/袋式/手动反冲洗过滤器、泵前毛发聚集器/格栅、独立控制柜、独立加药装置或独立泵类；控制器本体另有 `Amiad AMC Controllers 6&12 Solenoids 910101-000499` 手册，本手册不含控制器内部故障码、接线图和电磁阀参数。

## 1. 手册卡与候选对比（A1）

### 1.1 章节结构（据目录 p3）

- `Technical Specifications`（p4）
- `Safety Instructions`（p5–7）：General Safety Instructions、Installation、Commissioning、Operation and Control、Maintenance
- `Dimensional Drawings`（p8–11）：M104XLP / M106XLP / M108LP / M110P
- `Introduction`（p12）；`Self-Cleaning Cycle`（p13）
- `Installation`（p14）：Design Recommendations、Preparations for Installation、Installation Procedure、IMPORTANT!!
- `Preparations` / `Getting Started` / `First Operation of the Filter`（p15）
- `Troubleshooting`（p16）：**1 张 3 列表（Problem / Possible Cause / Solution），6 个问题、8 条原因行**
- `Maintenance`（p17–24）：Checking the Filter、Winterization、Draining the Filter、Removing the Screen and the Dirt Collector、Re-installing the Screen and the Dirt Collector
- 备件与图纸（p25–29）：Parts Schedule / Parts Drawing / Control Tubes Scheme / Cover / Dirt Collector
- `Amiad Limited Warranty`（p30–31）

### 1.2 候选对比

1. **采用为主源：Amiad《Filtomat M100 Series（M104XLP/M106XLP/M108LP/M110P）— Electronically-Controlled — Installation, Operation and Maintenance Instructions》** — 官网完整 IOM PDF（31 页），p16 有逐行可核对的 `Problem / Possible Cause / Solution` 故障表（6 问题、8 原因行），覆盖安装、调试、自清洗周期、维护、备件。采用。
2. **未采用：Arkal《2" SpinKlin AAF Industrial IOM》（官网 PDF）** — 第 8 节 Troubleshooting 为流程图（p19–20），不是逐行“问题—原因—处置”表，不满足逐行故障表门槛。
3. **未采用：Forsta LP180 系列手册（官网 PDF）** — 故障章为流程图（p15），不是逐行“问题—原因—处置”表。
4. **未采用：Eaton MCS-500、Model 2596 2–8" PDF** — 本轮下载返回 403，未继续强取；已有 Amiad 满足主源门槛，不再拼版。
5. **未单独核查：ODIS** — 主源已满足门槛，未继续核验。

### 1.3 结构、原理与成套组成（据 p4、p12–13、p15、p25–29）

- 过滤原理：水从进口进入，先经粗滤网（`coarse screen`，RPP，保护清洗机构免受大颗粒杂物损伤，**不自动清洗**），再经细滤网（`fine screen`，SS316，模压塑料支撑结构）；颗粒在细滤网内表面形成滤饼，细滤网前后压差达到预设值（`0.5 bar; 7 psi`）时启动自清洗周期，清洗时出水不断流。
- 自清洗机构：`self-cleaning mechanism driven by a hydraulic turbine`；压差达到 0.5 bar（7 psi）时控制器驱动液压活塞并打开排污/冲洗阀，转子腔泄压，吸嘴在细滤网内表面产生吸力，液压转子驱动集污器（`dirt collector`）旋转，活塞带集污器作轴向往复运动，吸嘴扫过整个细滤网内表面（p12–13）。
- 成套组成（按手册实际所列）：过滤壳体/端盖（环氧涂层碳钢 37-2，可选 SS316）；粗滤网（RPP）；细滤网（SS316 + 模压塑料支撑）；清洗机构（PVC + SS316L）；水力马达/叶轮组件（增强尼龙、黄铜、不锈钢）；液压活塞（SS316、黄铜）；控制管（聚乙烯）；密封（BUNA-N）；控制组件（铝、黄铜、SS316、PVC、缩醛）；排污/冲洗阀（`flushing valve`）；排气阀（`exhaust valve`，40 mm，1.5"）；电子控制器接口（本电子控制版；控制器手册 910101-000499）；p14 建议在三通阀（`three-way valve`）上安装压力表。手册未列独立进水增压泵、加药装置、PLC 柜或独立控制柜。
- 主要参数（p4，系列级，非分型号流量表）：
  - 最大流量 `400 m3/h`（`1760 USgpm`）——原文同时注明 `Consult manufacturer for optimum flow depending on filtration degree & water quality`；**手册没有 M104XLP/M106XLP/M108LP/M110P 各自的分型号流量值**。
  - 最小工作压力 `2.5 bar`（`38 psi`）；最大工作压力 `10 bar`（`150 psi`）；最高工作温度 `60°C`（`140°F`）。
  - 过滤面积：总过滤面积 `8890 cm²`（`1378 in²`），净过滤面积 `6800 cm²`（`1054 in²`）。
  - 进/出口直径 `100 / 150 / 200 / 250 mm`（`4" / 6" / 8" / 10"`）。
  - 过滤度可用 `500 / 300 / 200 / 130 / 100 / 80 micron`（`0.5 / 0.3 / 0.2 / 0.13 / 0.1 / 0.08 mm`）；本型号细滤网等级按订货/铭牌，手册未给各型号固定过滤度。
  - 冲洗数据：排气阀 `40 mm; 1 1/2"`；冲洗周期 `15 seconds`（p13 写 `8–15 seconds, depending on the operating pressure`）；每次冲洗耗水 `125 liter; 35 USgallon`（`At 2 bar; 30 psi`）；冲洗最小流量 `30 m3/h; 130 USgpm`（`At 2 bar; 30 psi`）；清洗触发 `Differential pressure of 0.5 bar; 7 psi and manual operation`。
  - 重量（空/满）：M104XLP `121/225 kg`；M106XLP `131/241 kg`；M108LP `151/330 kg`；M110P `159/345 kg`。
  - 构造材质：壳体/端盖 `Epoxy-coated carbon steel 37-2 (St. St. 316 available on request)`；粗滤网 `RPP`；细滤网 `Stainless Steel 316, molded plastic support structure`；清洗机构 `PVC and Stainless Steel 316L`；水力马达组件 `Reinforced nylon, brass, stainless steel`；液压活塞 `Stainless Steel 316, brass`；控制管 `Polyethylene`；密封 `BUNA-N`。
- 安装/运行关键要求（p14–15）：
  - 上游压力在冲洗周期不得低于 `30 psi (2 bar)`；首次启动要求进口压力 `more than 2 bar (30 psi) during the rinse cycle`，并保持 `2 bar (30 psi) or higher`。
  - 排气阀接最小 `3" (75 mm)` 管，排气管按最小阻力 `20 m3/h (88 US-gpm)` 设计，允许自由排至大气（p14）；p15 又要求排污管公称直径至少 `3" (75 mm)`。
  - 冲洗控制器排污口接最小 `1" (25 mm)` 软管，通向大气。
  - 避免排污管爬坡（`Avoid placing the drainage pipe on a rising slope to minimize backpressure`）；固定排气管开口端，防止冲洗时移动。
  - 建议过滤器下游安装机械止回阀，防止回流损坏滤网；建议上下游设隔离阀/旁通；防止过滤器内静背压或倒流。
  - 首次运行第 8 步：清洗周期中检查过滤器进口和转子腔（`rotor chamber`）压力；注释：`The minimum pressure in the rotor chamber should be 1.5bar (22psi) lower than the inlet pressure.`（p15）。
  - 注意：过滤器可能无事先警告自动进入冲洗模式（p5、p14）。
- 维护（p7、p17–24）：维护前必须隔离电源（如带电）、关闭进出口阀、经压力释放/排污阀泄压、排空；拆端盖/滤网/集污器按手册步骤，检查/清理粗滤网和细滤网（可由外向内冲洗和/或尼龙刷），检查细滤网 O 形圈并必要时涂脂，检查集污器轴与轴承对中；冬季结冰环境应停用并按 Winterization 步骤排空、拆下上盖/滤网组件。手册未给定期维护周期表（小时/月/年），只有检查/拆装步骤和冬季停用步骤。

### 1.4 结论

- **主审核定：转 active**：Amiad 官网 31 页完整 IOM，p16 故障表 6 问题、8 条原因行，逐行有 `Problem / Possible Cause / Solution`，满足“具名厂家完整 IOM + 逐行故障表”门槛；主源为官方 PDF，可复核。
- 保留点：① 故障表所在 `Troubleshooting` 章节在手册中**没有章节编号**，仅印刷页码 p16；主审核定统一以 `16-r1`–`16-r8` 为 `cause_key`（按印刷页码 16）；② 手册是电子控制版，但故障表最后一行把控制器故障指向单独手册 `Amiad AMC Controllers 6&12 Solenoids 910101-000499`，本手册不含控制器内部故障码/电路/电磁阀参数；③ 手册存在多处内部不一致（见 A3），B 不得自行统一或补数；④ 无分型号流量表、无轴承温度/振动阈值、无预防性维护周期表、无故障报警代码表。
- 本文件只摘录项目会引用的条文、参数、安全门与故障表，非全文。

## 2. 故障表逐行清单（A2）

位置：印刷 p16 `Troubleshooting`，1 张表，6 个 Problem、8 个 cause 行。`cause_key = 16-r1`–`16-r8`（主审核定；该章节无编号，按印刷页码 16）。引文照录英文原文；项目译文仅作理解。

| cause_key | 问题（quote） | 原因（quote） | 处置（quote） | 项目译文（非原文） | 原表备注 |
|---|---|---|---|---|---|
| 16-r1 | `The filter does not flush` | `Valves are closed` | `Open valves` | 过滤器不冲洗—阀门关闭：打开阀门 | — |
| 16-r2 | `The filter does not flush` | `Pressure differential is not correct` | `Perform a manual flush as follows: 1. Close the filter outlet valve 2. Check that the filter outlet and inlet pressures are equal 3. Perform a manual flush as in item 7, page 9. 4. Check the pressures at the inlet valve and in the rotor chamber` | 过滤器不冲洗—压差/压差设定不正确：按以下执行手动冲洗：1 关闭过滤器出口阀；2 确认过滤器出口与进口压力相等；3 按第 9 页第 7 项手动冲洗；4 检查进口阀处和转子腔压力 | 原文引用 `item 7, page 9` 与手册实际页码不符：p9 是 M106XLP 尺寸图；实际手动冲洗为 p15 第 7 步（按控制器面板按钮启动手动冲洗）。照录原文不擅改 |
| 16-r3 | `Excessive pressure in the rotor chamber` | `Drain pipes are not clear` | `Check if drain lines are clear. If necessary replace with a larger (diameter) flush drain line, or shorten the existing lines.` | 转子腔压力过高—排水/排污管不畅：检查排水管是否畅通；必要时更换更大直径的冲洗排水管，或缩短现有管路 | 本行“原因”是排水管不畅，处置为检查/扩径/缩短排水管；不得把“转子腔压力过高”事实省略只留“排水管堵” |
| 16-r4 | `Insufficient inlet pressure (less than 2 bar—30 psi)` | `Inlet valves not fully open` | `Open inlet valves to maximum. Increase the inlet pressure or throttle the outlet to increase pressure during the flush cycle.` | 进口压力不足（低于 2 bar—30 psi）—进口阀未全开：将进口阀开至最大；提高进口压力，或节流出口以在冲洗周期提高压力 | 原表问题栏直接给出 `<2 bar—30 psi`；与 p4 `Min. working pressure 2.5bar` 并存（见 A3） |
| 16-r5 | `Pressure differential exceeds 0.7 bar (10 psi) during normal operation` | `Coarse filter is blocked` | `Check coarse filter` | 正常运行时压差超过 0.7 bar（10 psi）—粗滤网堵塞：检查粗滤网 | 粗滤网是 RPP 粗滤网，p12 明示不自动清洗，只能人工检查/清理 |
| 16-r6 | `Water does not flow through the filter` | `Inlet lines blocked` | `Check inlet lines` | 水不流过过滤器—进口管路堵塞：检查进口管路 | 仅指进口管路，不等于细滤网/粗滤网堵塞，也不等于排水管堵塞 |
| 16-r7 | `Water does not flow through the filter` | `Isolating valves are closed` | `Open isolating valves` | 水不流过过滤器—隔离阀关闭：打开隔离阀 | 与 16-r1 `Valves are closed` 区分：r7 是进出口隔离阀，症状是断流；r1 是不冲洗，症状不是断流 |
| 16-r8 | `Controller malfunction` | `Please Refer to the Controller's operation Manual  (Amiad AMC Controllers 6&12 Solenoids 910101-000499)` | （原表 Possible Cause 与 Solution 合并为同一单元格，无单独 Solution 文字） | 控制器故障：请参阅控制器操作手册（Amiad AMC Controllers 6&12 Solenoids 910101-000499） | 原表为合并单元格；本手册不含控制器故障码/电路图/电磁阀参数，不得补写 |

### 2.1 读表规则与异常

1. 故障表按印刷行保留 8 个 `cause_key`，不拆行、不把 Problem 与 Cause 合并。
2. `16-r1`（不冲洗/阀门关闭）与 `16-r7`（断流/隔离阀关闭）分属不同问题行：r1 是冲洗不动作，r7 是水不流通；跨案例不得因都写“valve closed”混挂。
3. `16-r2`（不冲洗/压差不对）与 `16-r5`（正常运行时压差高/粗滤网堵）不同：r2 是压差信号/手动冲洗验证与转子腔/进口阀压力检查，r5 是粗滤网堵塞导致运行压差高；不得把“压差高”笼统挂到 r2 或把“不冲洗”挂到 r5。
4. `16-r3` 的原文是“转子腔压力过高 + 排水管不畅 + 检查/扩径/缩短排水管”；只证实“排水管堵塞/过小”而未记录“转子腔压力过高”的案例，只能作低置信弱旁证并明示不证明症状，不得声称完整覆盖。
5. `16-r6`（进口管路堵塞）不等于细滤网堵塞/粗滤网堵塞/排水管堵塞；`16-r5` 只指粗滤网（coarse filter）；不得把“细滤网/滤芯/滤筒堵塞”直接挂到 r5 或 r6。
6. `16-r8` 是控制器故障外部引用，手册没有控制器内部原因/处置；不得把 AMC 控制器故障码或电磁阀故障写成来自本手册。

## 3. 与现有条目的差异、阈值、传感器、疑点（A3）

- 与 `fiber-disc-filter`（纤维转盘滤池）：滤池是滤布/转盘过滤 + 反抽吸泵/排泥，故障围绕减速机/链条、滤布、反抽吸水泵、浮球/液位；本机是压力式筒体 + 粗/细滤网 + 水力转子/活塞/吸嘴扫描集污器 + 排污/冲洗阀 + 压差触发，故障围绕不冲洗、转子腔压力、进口压力、粗滤网、进口管路、隔离阀、控制器。不得把纤维转盘滤池的滤布破损/反抽吸泵/链条案例搬入本线，也不得把本机吸嘴/转子腔案例搬到滤池。
- 与 `drum-screen-wastex-rds`（转鼓格栅/微滤）、`bar-screen-lanjiang-rotary-screen`（回转式格栅）：格栅是拦截/输送栅渣的机械筛分设备，故障围绕耙齿/链条/驱动/过载；本机是压力管道自清洗过滤器，不属格栅/筛分设备，不并入格栅的栅渣/链条/耙齿原因。
- 与泵系列（`pump`）：本机清洗由水力转子/活塞驱动，不是泵类；不把泵的轴承/密封/汽蚀/电机过载案例搬入本线；本机故障表也没有泵轴承温度、振动、轴封泄漏等独立原因行。
- 与手动篮式/Y 型/袋式过滤器：本机为压差触发自动自清洗成套装置，有集污器/吸嘴/冲洗阀/控制器；手动过滤器的滤网清洗/滤袋更换案例不能冒充本机自动清洗故障。
- 与砂滤池/活性砂滤/滤头滤板、MBR/超滤/反渗透膜组件：过滤介质与结构不同；只可作外部边界，不套用其反洗/压差/膜污堵阈值。
- 与独立控制柜/独立加药装置：本机含电子控制器接口，但控制器为 Amiad AMC 6&12 solenoids 单独手册；不扩成独立控制柜条目，不涉及加药装置。
- 阈值（均为该手册原文，不得改写成全行业通用值）：
  - 清洗触发差压 `0.5 bar; 7 psi` 或手动操作（p4、p12–13）；正常运行时压差超过 `0.7 bar (10 psi)` → 检查粗滤网（p16 r5）。
  - 进口压力：p4 `Min. working pressure 2.5bar; 38psi`；p14 上游压力源在冲洗周期不得低于 `30psi (2bar)`；p15 首次启动要求冲洗周期进口压力 `more than 2bar (30psi)` 且保持 `2bar (30psi) or higher`；p16 r4 问题栏写 `Insufficient inlet pressure (less than 2 bar—30 psi)`。**四处数值/口径不一致（2.5 bar vs 2 bar）**，B 阶段写 r4 只能照录 p16 `<2 bar—30 psi`，不得把 p4 的 2.5 bar 与 r4 的 2 bar 混为一个阈值。
  - 转子腔压力：p15 注释 `The minimum pressure in the rotor chamber should be 1.5bar (22psi) lower than the inlet pressure.` 这是首次运行检查的正常关系；p16 r3 的“Excessive pressure in the rotor chamber”没有给具体报警定值/传感器型号，B 不得补数。
  - 冲洗时间/耗水：p4 `15 seconds`、`125 liter; 35 USgallon`（at 2 bar; 30 psi）；p13 `8–15 seconds, depending on the operating pressure`；p4 与 p13 表述差异，B 引用时应注明页码/原文，不写成统一固定值。
  - 排气阀/排水管：p4 排气阀 `40 mm; 1 1/2"`；p14 排气阀接最小 `3" (75 mm)` 管、按最小阻力 `20m3/h (88 US-gpm)` 设计；p15 排污管公称直径至少 `3" (75 mm)`；p14 冲洗控制器排污口最小 `1" (25 mm)` 软管。**p4 排气阀 40 mm 与 p14/p15 要求 75 mm 管径并存**，B 不得将 40 mm 写成排水管最小管径。
  - 冲洗最小流量 `30 m3/h; 130 USgpm`（at 2 bar; 30 psi，p4）；p14 排气管设计流量 `20 m3/h; 88 US-gpm`，两者口径不同（最小冲洗流量 vs 排气管设计流量），不得混用。
  - 最大流量 `400 m3/h`（1760 USgpm）为系列最大值，手册明确要求按过滤度和水质咨询厂家确定最佳流量；**无分型号流量表**，B 不得给 M104XLP 等分型号流量数值。
  - 最大工作压力 `10 bar; 150 psi`；最高温度 `60°C; 140°F`；过滤度 `500–80 micron`；进出口 `100–250 mm`。均为手册引用值，不跨品牌套用。
- 传感器/仪表：压差开关（`differential pressure` 触发 0.5 bar）、控制器（电子控制，Amiad AMC 6&12 solenoids 910101-000499）、p14 建议三通阀装压力表、p15 首次运行要求检查进口和转子腔压力；手册未给压差变送器型号、压力测点接口图/压力表型号、控制器 I/O 清单、电磁阀型号/电压/功耗、PLC/通信协议。B 不得补写。
- A3 疑点清单：
  1. **章节无编号**：`Troubleshooting` 无章节号，`cause_key` 暂按印刷页 `16-r1`–`16-r8`，请主审确认。
  2. **压力口径不一致**：p4 最小工作压力 2.5 bar（38 psi），p14/p15 冲洗周期不低于 2 bar（30 psi），p16 r4 写“低于 2 bar—30 psi”；B 引用 r4 时保留 p16 原文，不统一成 2.5 bar，也不把 2 bar 写成全工况最小工作压力。
  3. **管径不一致**：p4 排气阀 40 mm（1.5"）vs p14 排气阀接最小 3"（75 mm）管、p15 排污管至少 3"（75 mm）；B 不得把 40 mm 写成排气管/排污管最小管径，也不得把 3" 写成排气阀阀口口径。
  4. **冲洗时间不一致**：p4 写 15 秒；p13 写 8–15 秒（随工作压力变化）；B 引用时注明页码/原文。
  5. **p16 r2 页码引用错误**：原文 `item 7, page 9`，但 p9 是 M106XLP 尺寸图，实际手动冲洗步骤在 p15 第 7 步；B 写处置时照录原文并加“手册页码引用有误，实际见 p15 第 7 步”的说明，不篡改 quote。
  6. **压缩空气/气动描述与机型不符（疑似模板残留）**：p6–7 安全/维护说明出现“Pneumatics/compressed air supply/压缩空气切断”要求，p17 Winterization 提到 `ADI-P controller`；但本机为 M100 电子控制版，p12 明确 `The M100 Series filters are hydraulically operated units. No external power source is required`（本电子控制版含电子控制器），p16 r8 指向 AMC 6&12 solenoids 控制器手册。B 不得因此把气动/压缩空气系统写成 M100 标配，也不得把 ADI-P 控制器写入本线。
  7. **控制器资料缺失**：本手册不含控制器内部故障码、接线图、电磁阀参数；r8 只写“参阅控制器手册 910101-000499”。B 不得编造控制器故障码/电路故障原因。
  8. **无分型号流量/过滤度**：手册只有系列最大流量 400 m3/h 与可选过滤度范围 500–80 micron，未给各型号流量表/固定过滤度；B 不得给分型号流量。
  9. **粗滤网不是自动清洗对象**：p12 明确粗滤网（coarse screen）保护清洗机构、不会大量积污、**不自动清洗**；p17 检查步骤要求拆出粗滤网/细滤网人工清理。B 应把 r5 的检查粗滤网写成人工检查/清理粗滤网，不写成自动反冲洗粗滤网。
  10. **故障表无以下独立原因行**：细滤网/滤芯堵塞、滤网破损/漏滤、吸嘴堵塞、集污器/活塞卡涩、排污阀/冲洗阀内漏、驱动电机/减速机故障、密封泄漏、筒体腐蚀、PLC/通信故障、轴承温度/振动高等。相关案例只能进 C3 边界或按原文最接近的 cause 行严格逐条核对，不得硬挂。
  11. **无预防性维护周期和报警代码表**：手册只有检查/拆装/冬季停用步骤，未给日/周/月/年维护周期或报警代码清单；B 不得补写固定维护周期或报警代码。

## 4. 改动文件（A4）

- 新增：`references/manuals/self-cleaning-filter-amiad-m100.md`（本文件）
- 更新：`子agent交接/共享施工单-内容扩充150-自清洗过滤器.md`（A 区）
- 未改：`references/faults`、`references/catalog.yaml`、`references/unknown-trees`、`tests`、`README.md`、`SKILL.md`、`docs`、其他系列与案例、施工单第 0 节/B 区/主审区；未运行 git。
