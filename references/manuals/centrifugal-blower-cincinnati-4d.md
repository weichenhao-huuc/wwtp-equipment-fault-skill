# Cincinnati Fan Arrangement 4D 离心鼓风机（PB / PBS / SPB / LM）使用手册（CF-23-IOM-24）摘录

- 文档：《Arrangement 4D centrifugal blower — Models PB - PBS - SPB - LM — INSTALLATION - OPERATION - MAINTENANCE》
- 厂家/落款：Cincinnati Fan；封底署 `SPX ENGINEERED AIR MOVEMENT`，`7697 SNIDER ROAD`，`MASON, OH 45040 USA`，`513 573 1000`，`spxairmovement.com`
- 文档号/日期：`CF-23-IOM-24`，`ISSUED 05/2024`（原 URL 文件名为 `CF-23-IOM-2490.pdf`，文内封面/页眉/封底均为 `CF-23-IOM-24`）
- 页数：28 个 PDF 页（p26–27 空白；p25 说明官网维护手册不含零件图及第 2 页完整规格）
- 原文链接：https://www.cincinnatifan.com/wp-content/uploads/2024/05/CF-23-IOM-2490.pdf
- 抓取日期：2026-12-29
- 来源性质：Cincinnati Fan 官网 `cincinnatifan.com` 直链公开原版英文 PDF（官方原件）
- 语言：英文
- 适用：Arrangement 4D 直联离心鼓风机，Models `PB - PBS - SPB - LM`；具体型号、叶轮直径、转速、功率、电压、频率、CFM、SP、最大安全转速以铭牌和第 2 页随机数据表/订货资料为准。不覆盖 Arrangement 1/2/4/4HM/8/9 等其他安装型式，不覆盖 LMF、HP I、HP II、RBE、RTE、HDBC、HDBI、HDAF、HPBC、SQBI、SQAF、CPF、CPAF、PMC/CIM/AC，也不并入现有 `centrifugal-blower-zturbo-b`（智拓博 B 系列气悬浮）或罗茨鼓风机。
- 说明：仅摘录本项目用到的安全、安装、结构、操作、维护、故障表等，非全文；原文疑似笔误、拼写/标点、表格抽取顺序均照录并标注 `[原文如此]`；“项目补充”均为非原文安全提示。

## A1 手册卡

### 1. 厂家、系列与建议登记字段

| 字段 | 建议值 | 依据/说明 |
|---|---|---|
| 建议 line id | `centrifugal-blower-cincinnati-4d` | 按 `centrifugal-blower-<brand>-<series>`，最终由主审确认 |
| 建议 brand | Cincinnati Fan（SPX Engineered Air Movement） | 封面 `CINCINNATI FAN`；封底 `SPX ENGINEERED AIR MOVEMENT` |
| 建议 series | Arrangement 4D 离心鼓风机（Models PB - PBS - SPB - LM，CF-23-IOM-24） | 封面标题；Arrangement 4D 直联 |
| 建议设备名称 | 离心鼓风机（直联式工业/商用离心鼓风机） | 封面标题；手册未称“曝气专用”或“污水处理专用” |
| 覆盖型号 | `PB`、`PBS`、`SPB`、`LM` | 封面及各级页眉；本手册只覆盖 Arrangement 4D 的这 4 类叶轮/机型族 |
| 文档号 | `CF-23-IOM-24`，`ISSUED 05/2024` | 封面/封底；URL 文件名 `CF-23-IOM-2490.pdf` 与文内号不一致，见 A3 |
| 技术类型 | Arrangement 4D 直联离心鼓风机；电机轴端直装叶轮/壳体，无独立风机轴、轴承座、皮带/皮带轮 | p3 Note：“This unique blower design has a blower housing and wheel assembly mounted to both ends of the motor. The instructions contained in this manual pertain to both blowers.”；p13 写 “Vibration readings for direct drive blowers…”；p19 故障表只列 motor shaft/motor bearings，不列 blower shaft/bearings、sheaves、belts |
| 不覆盖 | Arrangement 1/2/4/4HM/8/9 等；LMF/HP/RBE/RTE/HDBC/HDBI/HDAF/HPBC 等；智拓博 ZTURBO B、罗茨、空气悬浮/磁悬浮、多级离心及其他厂家 | 本 line 只登记本 PDF 的 Arrangement 4D PB/PBS/SPB/LM |
| 适用介质/场景 | 手册按工业/商用鼓风机编写；未声明污水厂曝气专用，未给曝气池/生化池配套参数；不得写成空气悬浮/磁悬浮/曝气专用鼓风机 | p4 “AMCA Publication 410-96, Recommended Safety Practices for Users and Installers of Industrial and Commercial Fans”；p25 无工艺配套说明 |

### 2. 结构组成（按手册原文）

- 原文：“This unique blower design has a blower housing and wheel assembly mounted to both ends of the motor. The instructions contained in this manual pertain to both blowers. The blower housings, wheels, inlets and discharges can be the same or different as required by the application. Follow all instructions for both blower assemblies.”（p3）
- 按手册正文出现的部件：blower housing、wheel、inlet bell（LM 的故障表提到 wheel relative to inlet bell）、inlet/discharge（可接风管或加防护罩）、motor（直联）、base/foundation（地脚螺栓/垫片/灌浆）、inspection doors（检修门）、guards（进出口防护罩/高温 heat slinger guard 等）、flexible connectors、dampers/valves、filters、vibration isolators/vibration bases、shaft seals 等附件。
- 叶轮固定：wheel set screws 或 taper-lock hubs/split taper-lock bushings；所有叶轮 set screws 出厂已按 Table 1/2 拧紧，运输、搬运、吊装和温度可能影响预紧，须检查。
- 电机：手册不指定唯一电机厂家；电机可有密封轴承（终身润滑）或带 grease fittings 的可再润滑轴承；热保护分 Automatic / Manual / Thermostats 三类；可配爆炸性环境用电动机（EXP），但手册强调“No motor is explosion proof.”并须按 Class/Group/T Code 选型。
- **4D 直联边界**：p19–20 故障表只出现 `Bent motor shaft`、`Worn motor bearings`、`Motor out of balance`，未出现 blower shaft / blower bearings / sheaves / belts / coupling；不得把 Arrangement 1/2/8 的“风机轴/轴承/皮带/联轴器”条目套到本系列。p13 正文有一句通用表述 “misalignment of the belts and/or sheaves may cause a vibration problem after installation”，且 Figure 2 下注 `BLOWER SHEAVE`，与本手册 Arrangement 4D 直联结构及故障表不一致，见 A3 疑点。
- 官网手册 p25 明确：因型号/布置变化多，官网维护手册不含零件图，也不含第 2 页完整规格；需要零件图/具体规格时凭铭牌序列号联系当地销售办。故本摘录不列零件号、叶轮直径、轴承型号、间隙、皮带轮等具体配置。

### 3. 主要技术参数与限值（按手册原文）

| 项目 | 手册原文/数值 | 备注 |
|---|---|---|
| 第 2 页数据表字段 | `Blower Serial Number`、`Mfg Date`；`Model`、`Arrangement`；`CFM`、`SP`、`Motor bhp`、`Density`、`Altitude ft`、`Airstream Temperature °F`、`Fan RPM`、`Maximum Safe Fan RPM — Do Not Exceed this RPM`；电机厂家自备时本节不填 | p2；数据表在 PDF 中为空白，序列号压印在下部铭牌上；手册要求丢失数据表时凭序列号联系 Cincinnati Fan 或销售办 |
| 最大安全转速 | “The maximum safe blower speed is shown on the data sheet shipped with the blower.”；配调速器时“do not exceed the maximum safe blower speed”；可能需 “block out” 某些转速避开共振；电机铭牌须标 `Inverter Duty` 才延伸电机保修 | p11；不得从其他型号/其他 Arrangement 推算 |
| 基础（落地） | 平地、水平混凝土基础；“weighing 2-3 times the weight of the complete blower/motor assembly”；基础至少比 blower base 大 `6 inches`；地脚螺栓、垫片调平、底座与基础间隙灌浆；减振垫/弹簧/底座按减振设备厂家安装 | p6；不得把基础重量要求写成设备重量 |
| 基础（高架） | 支撑结构须能承受整个 blower/motor assembly 重量的至少 `three times`；连接节点满焊、充分支撑防止 “side sway”；不当高架平台可能共振并导致 “life threatening, catastrophic, structural failure” | p7 |
| 风管 | 进出口须用 flexible connectors；用户新增风管/附件独立支撑，不得让风机承受附加重量；进出口弯头距风机至少 `2 blower wheel diameters`；靠近出口的弯头应与叶轮旋转方向一致；无风管入口须装 inlet guard，入口距墙/隔墙至少 `one wheel diameter`；无风管出口须装 discharge guard | p7 |
| 电机防雨罩 | 室外建议装防雨罩；“No motors are guaranteed to be ‘watertight’”；罩与电机后端至少留 `3"` 间隙保证通风 | p10 |
| 启动时间/保护 | 堵转/启动时间极少可达 `10 seconds`，应按 NEC/当地规范选 “Slow blow” 或 “time delay” 熔断器/断路器；电机热保护按接线图接入 | p9–10 |
| 正常电机温度 | “The normal operating temperature of a fully loaded, open type, electric motor operating in a 70°F (21°C) ambient temperature is 174°F (79° C).”；故障表页脚复写 “Note — a normal motor will operate at 174°F” | p11、p19；**不是报警/停机阈值**，不能改写为“超过 79℃ 即故障” |
| 热风/高温气体 | 若处理 `greater than 150°F (65°C)` 的热气体，须缓慢升温，“not to exceed 15°F/minute (8°C/minute)”；降温到 `150°F (65°C)` 同样限速；仅在整机达到 `150°F (65°C)` 或更低平衡温度后才能断电；严禁冷风机直接通热风 | p12；Airstream Temperature 以数据表/铭牌为准 |
| 振动限值（正文） | 出厂按 `ANSI/AMCA Standard 204-05, Category BV-3` 平衡；刚性安装：振动速度不得超过 `0.40 inches per second, filter out`；隔振器/隔振底座安装：不得超过 `0.65 inches per second, filter out`；突然振动增大应立即停机；振动读数最多每 12 个月复测 | p13–14、p17；测点按 Figure 3，直联机在电机 top/sides/end 测 |
| Figure 4 图面标注 | 抽取文本见 `Alarm, vibration isolator mount (.75)`、`Normal (.40)`、`Normal, rigid mount (.50)` | 与正文 0.40/0.65 限值不一致，见 A3；B 条目以正文 0.40/0.65 为依据，Figure 4 只作参考并注明需原件核对 |
| 例行检查周期 | 所有检查频次由用户按工况确定，“but, it should never exceed a 12 month period”；振动读数 “maximum every 12 months”；输送物料时叶轮积料/磨损检查频次由用户定，但振动检查 “Never exceed a 12 month period” | p14、p16–17 |
| 电机轴承润滑 | 多数小电机为密封终身润滑；有 grease fittings 的按电机制造厂要求；不要过量，“Generally, 1-2 shots should be enough. Use a hand operated grease gun at no more than 40 PSI.”；若可能可在运行中加脂；须用相容润滑脂 | p16；本手册只有 `Motor Bearing Lubrication`，无独立风机轴承润滑表；4D 不得套用皮带机型的 blower bearing 润滑周期表 |
| 叶轮紧固扭矩 | Table 1：1/4-20 用 1/8" 内六角，`65 in·lbƒ`；5/16-18 用 5/32"，`165`；3/8-16 用 3/16"，`228`；7/16-14 用 7/32"，`348`；1/2-13 用 1/4"，`504`；5/8-11 用 5/16"，`1104`。Table 2（Taper-Lock Bushing）：H `95`、B `192`、P `192`、Q `350`、R `350 in·lbƒ` | p8；原表单位写 `in·lbƒ`，照录；set screws 不得重复使用，拆松即换 knurled, cup-point, nylon locking patch 新螺钉 |
| 材料/介质腐蚀 | 气流中的物料/化学品会造成叶轮磨损或腐蚀；积料须清除，腐蚀/磨损件须更换；叶轮清洁/更换后须平衡并在电机轴上 “trim balanced” | p16–17；手册未给叶轮材质、厚度、间隙、腐蚀速率 |
| 长期存放（>30 天） | 最低温度 `50°F (10°C)`，清洁、干燥、温暖；底座四角垫木方使底部透气；超过 3 个月用塑料布松盖（不得紧包）；每月把叶轮旋转至少 `10 full revolutions` 防轴承脂分离干涸；电机每月用 “Megger” 测绕组绝缘并记录，明显下降立即检查；存放期间不得给电机轴承加脂；潮湿环境使用空间加热器；每月转电机轴至少 `10 full turns` | p20–21；原文把 motor 拼成 `moor`（“to keep the moor bearing grease…”），照录 |
| 备件/保修 | 正常条件下至少 `24 months` 不需备件（不含磨损、腐蚀、超温、滥用、误用、事故或超工况）；保修 18 个月自发货或 12 个月自安装，以先到为准；不完整记录预启动/启动后检查或未做例行维护可能使保修失效 | p18、p22；仅作边界，不进故障原因 |

### 4. 安装、操作与维护要点（按手册）

- 吊装：只能由受训人员按安全吊装规程操作；确认吊具状态与额定载荷；用带护垫的链条/钢丝绳/吊带并配扁担梁；使用底座上的 lifting eye；**严禁**吊进口/出口法兰、风机或电机轴、电机吊环或其他可能导致组件变形的部位（p4）。
- 安装前检查：核对叶轮手转是否自由、有无摩擦/咔嗒声；检查所有风机、基础、风管紧固件；按 Table 1/2 检查叶轮 set screws/taper-lock 螺栓；确认壳体（可选检修口）内无杂物；检修门螺栓/锁紧；电气元件与系统匹配；所有 required guards 固定；阻尼器/阀门全开全关无卡阻；高架支撑焊缝无裂纹、有防侧摆支撑；冷机不得直接通热风；启动前叶轮必须静止（p12–13）。
- 启动/转向：预启动检查前必须断电挂牌上锁；点动（bump start）确认叶轮转向；“Blower rotation is determined by viewing the blower from the motor side of the blower, NOT from the inlet side.”；反转则按电机接线图改接电机线并重复点动；叶轮未停稳/反转过会损伤叶轮（p12–13，Figure 2）。
- 试运行听诊：让电机升到全速后断电，在叶轮仍在旋转时听/看有无异常噪声或机械异常；发现异常必须锁电、等叶轮完全停稳、查明并纠正后再启动；随后解锁启动（p13）。
- 运行数据记录：分别记录 L1/L2/L3 电流（不应超过该电压下电机铭牌电流）和 L1/L2/L3 电压（各相输入电压应大致相同）；记录初始振动留作比较（p13–14）。
- 运行中注意：突然振动增大立即停机；振动读数由有振动分析经验的人员/设备检测；4D 测点为电机顶部、侧面、端部（p6、p13–14、Figure 3）。
- 风量/压力调整：如配气流控制阻尼器/阀门，初始启动前应关闭以减小电机过载；带轴承/自动执行机构的按厂家说明维护；所有阻尼器/阀门须能全行程动作、无卡阻，轴承/密封功能正常；检修时断电挂牌（p8、p18）。
- 维护前：停机、断电挂牌上锁，并“carefully secured to prevent wind milling”（p16）；维护后复测振动并与初始值比较，明显差异须查明并纠正后再运行（p17）。
- 叶轮清理/更换：积料清除；腐蚀/磨损严重则更换；清洁后平衡并在电机轴上 trim balanced；平衡方式（原文三种）： fabricated aluminum/steel/stainless 焊接配重（焊机地线必须直接接叶轮，避免电流经过轴/轴承）、cast aluminum 打磨去重（仅部分型号，防止局部过度打磨）、LM 前弯叶轮用叶片配重夹；拆下前弯/后弯/机翼叶轮重装时须保持 proper wheel-to-inlet clearance（手册未给具体间隙值，须联系厂家）；不得在手册无依据时给间隙数值（p16–17）。
- 长期存放后复用：按 p20–21 存放维护；复用前检查绝缘、转动、轴承脂、防护罩、紧固件与振动；具体电机/附件按各自厂家说明。

### 5. 安全门（区分原文与项目补充）

**原文明示：**

- 吊装：受训人员操作；吊具状态良好且能力匹配；用带护垫链条/钢丝绳/吊带和扁担梁；使用底座 lifting eye；不得吊进出口法兰、风机/电机轴、电机吊环或可能使组件变形的部位（p4）。
- 噪声：“Some blowers can generate sound that could be hazardous to personnel.” 用户须测量噪声/暴露并遵守法规、保护人员（p4）。
- 进出口压力/吸力：入口吸力会把物料吸入风机形成高速抛射物，造成严重伤害或死亡；靠近进出口的吸力/压力可超过多数人的体力；**严禁**在无管道入口/出口下运行；无管道时必须安装 inlet/discharge guard（p4–5）。
- 高温：“Many blowers, blower components and all motors operate at temperatures that could burn someone if they come in contact with them.” 有接触风险时须隔离/防护（p5）。
- 火花：“No guarantee of any level of spark resistance is implied by spark resistant construction.” 铝叶轮摩擦生锈钢件可产生高强度火花；气流物料/杂物也可产生火花（p5）。
- 防护罩：“All moving parts must be guarded”；“Never start any blower without having all required safety guards properly installed.”；缺失/损坏时立即断电并按 OSHA lock out；修复/更换前不得重新上电（p5）。
- 风车效应：“This blower can become dangerous due to a potential ‘windmill’ effect, even though all electrical power has been turned off or disconnected. The blower wheel should be carefully secured to prevent any rotational turning before working on any parts of the blower/motor assembly that could move.”（p5）
- 检修门：“Never open any access or inspection doors while the blower is operating.” 气流压力/吸力或输送物料可造成严重伤害或死亡；必须断电/挂牌，等叶轮完全停止后再打开（p5）。
- 电气：每台电机应有就近可见的独立隔离开关；任何检查/维护须按 OSHA “lock out-tag out” 程序由持证电工或授权人员执行；所有接线/检查/维护须持证电工作业，违反可致电机故障、财产损失、爆炸、触电和死亡（p9）。
- 自动热保护：带 Automatic thermal overload 的电机在热保护冷却后会自动重启，“unless you have locked out the power to the motor.”（p10）
- 防爆： “No motor is explosion proof.” 防爆电机只是把内部爆炸限制在电机壳内；必须按气氛/环境选择 Class/Group/T Code；在未设计适用的易燃液体/气体/蒸气/粉尘区域使用可能爆炸/起火（p10–11）。
- 旋转/挤压/风管：所有旋转件、皮带/联轴器（若有）必须防护；进出口防护罩、检修门、轴封、减振器、阻尼器/阀门、过滤器等附件须在许可范围内运行（p5、p7、p18）。
- 高温气体：热风 >150°F（65°C）须按 ≤15°F/min（8°C/min）速率升降，降至 150°F 或以下平衡后才能断电；冷风机不得直接通热风（p12）。

**项目补充（非原文，现场作业安全门，交主审/B 条目光核）：**

- 检修前必须停机、按规程断电、验电并执行挂牌上锁（LOTO）；即使断电也必须确认叶轮完全停转并采取防“风车”转动措施（如机械止转/楔垫），再碰触任何可能转动部件；急停/现场按钮不能替代电气隔离。
- 严禁在运行中打开检修门、拆防护罩、伸手进入进出口或清理叶轮积料/卡涩；清堵/清积料必须停机、断电挂牌、等叶轮停稳并确认无残余气流驱动。
- 4D 为直联机，现场不要把 Arrangement 1/2/8 的“查风机轴承/皮带/皮带轮/联轴器”作为本系列必检项；也不得因手册含通用皮带字样就按皮带机拆装。先核对铭牌 Arrangement 与随机数据表。
- 现场不得以“润滑电机轴承”为由在无风险评估/无防护情况下对运行中旋转部件加脂；如按厂家要求运行中加脂，必须保持防护罩/间距并遵守现场作业许可，优先在停机断电状态下按电机厂家说明实施。
- 电气测试、电机绝缘（Megger）、拆接线、换保险/断路器须由持证电工执行；自动热保护电机冷却后可能自启，检修前必须先 LOTO。
- 噪声区域佩戴护耳器；高温壳体/排风管隔离、警示并防烫；吊装由合格起重人员按吊装方案执行，不得吊法兰、轴或电机吊环。
- 若处理含尘、腐蚀、易燃易爆或高温气体，须先核对随机数据表、电机防爆等级（Class/Group/T Code）和现场通风/防爆分区；手册未给防爆选型结论，不得自行降低防爆等级。
- 污水厂/风机房内作业按受限空间、临时用电、高处作业、动火等本单位许可制度执行；高架平台作业按防坠落要求执行；不得在机组未固定/基础未灌浆时启动。

### 6. 故障章节位置、表题、行数与结论

- 故障章节：`Troubleshooting`，位于 PDF 第 19–20 页（目录标第 19 页；正文 p19 开始，p20 续完）；原文章节无编号。
- 表格结构：两列 `Trouble` / `Cause`，共 6 组现象、46 条原因；**原表无 “Cure / Remedy / 处置” 列**。表前警告：原因不分先后/优先级；找到某一原因不等于它一定是唯一原因；不同现象可有相同原因；只能由受训人员排故；电气问题只能由持证电工检查；遵守全部安全规程。
- 分组：`Excessive Vibration` 10 条、`Airflow (CFM) Too Low` 10 条、`Airflow (CFM) Too High` 4 条、`Motor Overheating` 5 条、`Excessive Noise` 12 条、`Fan Doesn’t Operate` 5 条，合计 46 条。
- `cause_key`：按任务单第 91 号，因原章节无编号，采用表起始页连续编号 `19-r1`～`19-r46`（p19 为 r1–r29，p20 为 r30–r46），逐行照录原文，不合并重复原因（如 `Motor speed (RPM) to low` 在 Too Low / Too High 两处均出现，仍分别保留）、不补写处置、不改原文拼写。
- 结论：**建议作为 `centrifugal-blower` 子类第二条 active 系列候选**（`centrifugal-blower-cincinnati-4d`）。理由：官方直链原版完整 IOM，28 页，覆盖 Arrangement 4D PB/PBS/SPB/LM，有独立 6 组 46 条故障表，安全/安装/维护/振动限值齐全。**须主审确认**：①该手册为工业/商用通用 IOM，未声明污水厂曝气专用，是否接受作为污水厂鼓风机房设备本体故障条目；②p13 的 belts/sheaves 通用句及 Figure 2 的 `BLOWER SHEAVE` 标注与 4D 直联口径冲突，按哪种口径登记（本摘录按封面/目录/故障表判为直联，通用句仅作疑点）；③原 URL 文件名 `...2490.pdf` 与文内 `CF-23-IOM-24` 不一致，是否接受该官方链接。

### 7. 候选对比（为什么选它 / 其他候选缺什么）

| 候选 | 官方性/完整性 | 故障表 | 与 Arrangement 4D / 本子类匹配 | 结论 |
|---|---|---|---|---|
| **Cincinnati Fan Arrangement 4D PB/PBS/SPB/LM（CF-23-IOM-24）** | 官网 `cincinnatifan.com` 直链原版 PDF，28 页，封面/封底落款完整；文件名与文内号有差异、26–27 空白 | 6 组 46 条 `Trouble/Cause`，无处置列；p19–20 | 正是任务 91 指定 Arrangement 4D、PB/PBS/SPB/LM；直联常规离心鼓风机，不是气悬浮/罗茨 | **首选，报主审确认应用范围与直联/通用句冲突** |
| Cincinnati Fan Arrangement 2 / 1 / 8 / 4HM 同型号手册 | 均为官网/代理公开 PDF，完整；但布置含独立风机轴/轴承座/皮带或联轴器 | 在 4D 基础上多出 blower shaft/bearings/sheaves/coupling/alignment 等条目 | 同品牌同 PB/PBS/SPB/LM，但 Arrangement 不同，结构和故障原因不能并入 4D | 不选；只作对照，证明 4D 故障表删去独立风机轴/皮带项 |
| Cincinnati Fan Arrangement 4（CF-01-IOM-10-24） | 官网 PDF；型号含 LMF，覆盖范围更宽 | 表内 LM/其他型号对应关系不同（如 inlet bell 行注 HDBI/HDAF/SQBI/SQAF） | 非 Arrangement 4D，不并入 | 不选 |
| AST Canada 托管的 4D 同名 PDF | 第三方镜像，内容与官方 4D 基本同文 | 同 4D 表 | 第三方镜像，非厂家官网直链；可作交叉核对，不作主源 | 不作主源 |
| Continental Blower / Kruger 等其他离心鼓风机手册 | 官方/第三方公开，完整度不一 | 有故障表但型号/结构不同 | 其他厂家/系列，不属本 line，且部分为离心风机/多级/不同轴承结构 | 不选，避免跨品牌拼装 |

## A2 故障表逐行清单（原文）

> cause_key 按表起始页连续编号 `19-r1`～`19-r46`。原表为 `Trouble` / `Cause` 两列，无独立处置列；原文无章节号，以下页码为 PDF 页。原文拼写（如 `to low`、`turned of`）、大小写、句点照录。

### p19–p20 Troubleshooting（共 46 条）

| cause_key | 所属现象 / 原文页码 | 故障现象（Trouble 原文） | 原因（Cause 原文） | 处置/排查（原表无） | 原文行数 |
|---|---|---|---|---|---|
| `19-r1` | Excessive Vibration / p19 | Excessive Vibration | Loose mounting bolts, wheel set screws or taper-lock hubs | — | p19 第1行 |
| `19-r2` | Excessive Vibration / p19 | Excessive Vibration | Worn or corroded blower wheel | — | p19 第2行 |
| `19-r3` | Excessive Vibration / p19 | Excessive Vibration | Accumulation of foreign material on blower wheel | — | p19 第3行 |
| `19-r4` | Excessive Vibration / p19 | Excessive Vibration | Bent motor shaft | — | p19 第4行 |
| `19-r5` | Excessive Vibration / p19 | Excessive Vibration | Worn motor bearings | — | p19 第5行 |
| `19-r6` | Excessive Vibration / p19 | Excessive Vibration | Motor out of balance | — | p19 第6行 |
| `19-r7` | Excessive Vibration / p19 | Excessive Vibration | Inadequate structural support | — | p19 第7行 |
| `19-r8` | Excessive Vibration / p19 | Excessive Vibration | Support structure not sufficiently cross braced | — | p19 第8行 |
| `19-r9` | Excessive Vibration / p19 | Excessive Vibration | Weak or resonant foundation | — | p19 第9行 |
| `19-r10` | Excessive Vibration / p19 | Excessive Vibration | Foundation not flat and level | — | p19 第10行 |
| `19-r11` | Airflow (CFM) Too Low / p19 | Airflow (CFM) Too Low | Blower wheel turning in wrong direction (rotation) | — | p19 第11行 |
| `19-r12` | Airflow (CFM) Too Low / p19 | Airflow (CFM) Too Low | Actual system static pressure (SP) is higher than expected | — | p19 第12行 |
| `19-r13` | Airflow (CFM) Too Low / p19 | Airflow (CFM) Too Low | Motor speed (RPM) to low | — | p19 第13行 |
| `19-r14` | Airflow (CFM) Too Low / p19 | Airflow (CFM) Too Low | Dampers or valves not adjusted properly | — | p19 第14行 |
| `19-r15` | Airflow (CFM) Too Low / p19 | Airflow (CFM) Too Low | Leaks or obstructions in duct work. | — | p19 第15行 |
| `19-r16` | Airflow (CFM) Too Low / p19 | Airflow (CFM) Too Low | Filters dirty | — | p19 第16行 |
| `19-r17` | Airflow (CFM) Too Low / p19 | Airflow (CFM) Too Low | Inlet and/or discharge guards are clogged | — | p19 第17行 |
| `19-r18` | Airflow (CFM) Too Low / p19 | Airflow (CFM) Too Low | Duct elbow too close to blower inlet and/or discharge | — | p19 第18行 |
| `19-r19` | Airflow (CFM) Too Low / p19 | Airflow (CFM) Too Low | Improperly designed duct work | — | p19 第19行 |
| `19-r20` | Airflow (CFM) Too Low / p19 | Airflow (CFM) Too Low | Blower wheel not properly located relative to the inlet bell (LM models) | — | p19 第20行 |
| `19-r21` | Airflow (CFM) Too High / p19 | Airflow (CFM) Too High | Actual system static pressure (SP) is lower than expected | — | p19 第21行 |
| `19-r22` | Airflow (CFM) Too High / p19 | Airflow (CFM) Too High | Motor speed (RPM) to low | — | p19 第22行 |
| `19-r23` | Airflow (CFM) Too High / p19 | Airflow (CFM) Too High | Filter not in place | — | p19 第23行 |
| `19-r24` | Airflow (CFM) Too High / p19 | Airflow (CFM) Too High | Dampers or valves not adjusted properly | — | p19 第24行 |
| `19-r25` | Motor Overheating / p19 | Motor Overheating | Actual system static pressure (SP) is lower than expected | — | p19 第25行 |
| `19-r26` | Motor Overheating / p19 | Motor Overheating | Voltage supplied to motor is too high or too low | — | p19 第26行 |
| `19-r27` | Motor Overheating / p19 | Motor Overheating | Motor speed (RPM) too high or defective motor | — | p19 第27行 |
| `19-r28` | Motor Overheating / p19 | Motor Overheating | Air density higher than expected | — | p19 第28行 |
| `19-r29` | Motor Overheating / p19 | Motor Overheating | Motor wired incorrectly and/or loose wiring connections | — | p19 第29行 |
| `19-r30` | Excessive Noise / p20 | Excessive Noise | Wheel rubbing inside of housing | — | p20 第1行 |
| `19-r31` | Excessive Noise / p20 | Excessive Noise | Worn or corroded blower wheel | — | p20 第2行 |
| `19-r32` | Excessive Noise / p20 | Excessive Noise | Accumulation of foreign material on blower wheel | — | p20 第3行 |
| `19-r33` | Excessive Noise / p20 | Excessive Noise | Loose mounting bolts, set screws or taper-lock hubs | — | p20 第4行 |
| `19-r34` | Excessive Noise / p20 | Excessive Noise | Bent motor shaft | — | p20 第5行 |
| `19-r35` | Excessive Noise / p20 | Excessive Noise | Worn motor bearings | — | p20 第6行 |
| `19-r36` | Excessive Noise / p20 | Excessive Noise | Motor out of balance | — | p20 第7行 |
| `19-r37` | Excessive Noise / p20 | Excessive Noise | Motor bearings need lubrication | — | p20 第8行 |
| `19-r38` | Excessive Noise / p20 | Excessive Noise | Vibration originating elsewhere in system | — | p20 第9行 |
| `19-r39` | Excessive Noise / p20 | Excessive Noise | System resonance or pulsation | — | p20 第10行 |
| `19-r40` | Excessive Noise / p20 | Excessive Noise | Inadequate or faulty design of blower support structure | — | p20 第11行 |
| `19-r41` | Excessive Noise / p20 | Excessive Noise | Blower operating near stall condition due to incorrect system design or installation | — | p20 第12行 |
| `19-r42` | Fan Doesn’t Operate / p20 | Fan Doesn’t Operate | Motor wired incorrectly or loose wiring connections | — | p20 第13行 |
| `19-r43` | Fan Doesn’t Operate / p20 | Fan Doesn’t Operate | Incorrect voltage supply | — | p20 第14行 |
| `19-r44` | Fan Doesn’t Operate / p20 | Fan Doesn’t Operate | Defective fuses or circuit breakers | — | p20 第15行 |
| `19-r45` | Fan Doesn’t Operate / p20 | Fan Doesn’t Operate | Power turned of elsewhere | — | p20 第16行 |
| `19-r46` | Fan Doesn’t Operate / p20 | Fan Doesn’t Operate | Defective motor | — | p20 第17行 |

## A3 与现有设备差异/阈值/传感器/安全门/疑点

### 1. 与现有 `centrifugal-blower-zturbo-b` 及相邻设备的边界

- **与智拓博 ZTURBO B 气悬浮离心鼓风机（`centrifugal-blower-zturbo-b`）**：ZTURBO B 为气悬浮（空气悬浮）高速离心鼓风机，箱式一体化，无油，手册含触摸屏/变频器/传感器自检与超限报警、喘振边界、过滤棉周期、温度/电流/振动等报警名，但无具体整定数值；本 Cincinnati 4D 为常规直联离心鼓风机，无变频器/PLC/传感器故障代码表，故障表全是机械、安装基础、风管、电气供电/接线、电机过载、叶轮积料/磨损等 `Trouble/Cause` 项，且无处置列。两者不得互套故障代码、喘振阈值、轴承/变频器处置、报警名或维护周期。
- **与 Arrangement 1/2/8/4HM 同型号（PB/PBS/SPB/LM）**：其他布置为皮带/联轴器/独立风机轴与轴承座，故障表含 `Bent motor or blower shaft`、`Worn motor and/or blower bearings`、`Worn sheaves and/or belts`、`Worn coupling`、`Misalignment ...` 等；本 4D 表无这些行，只有 `Bent motor shaft` / `Worn motor bearings` / `Motor out of balance`，不得把其他 Arrangement 的故障行或皮带/联轴器检查并入 4D。
- **与罗茨鼓风机**：子类已排除罗茨（容积式、皮带传动）；本手册无齿轮、同步齿轮、安全阀、油位/油压、皮带传动内容，不并入。
- **与磁悬浮/空气悬浮/多级离心**：本手册无磁轴承/空气轴承、无级间冷却器、无齿轮增速/润滑油站，不套用。
- **与轴流风机、屋顶风机、引风机、除尘风机**：本 line 只收 Arrangement 4D PB/PBS/SPB/LM；其他型式/叶轮系列不并入；手册虽然提“工业/商用风机”通用安全规范，不等于可以合并其他风机。
- **型号边界**：仅本手册 Arrangement 4D 的 PB/PBS/SPB/LM；具体叶轮直径/转速/功率/电压/频率按铭牌及随机数据表。不得把 Arrangement 4、4HM 或 LMF 及 HP/RBE/RTE 等系列写进该 line。

### 2. 常见误判

- 把 p13 通用句 “misalignment of the belts and/or sheaves” 和 Figure 2 `BLOWER SHEAVE` 当作 4D 有皮带/皮带轮：本手册封面/目录/故障表/测点（电机 top/sides/end）均为直联布置，p19 故障表无 sheaves/belts/blower shaft/blower bearings；应先核对铭牌 Arrangement，必要时向厂家确认，不按皮带机检查/紧固皮带轮。
- 把 `174°F (79°C)` 当报警/停机阈值：原文是满载、开启式电机在 70°F 环境下的正常温度说明，且故障表页脚重复；不能写成“超过 79℃ 停机/报警”，也不能把它当轴承温度或绕组温度限值。
- 把 `0.40 / 0.65 in/s` 当所有安装/所有测点通用的唯一整定值：正文按刚性安装 0.40、隔振安装 0.65（filter out），Figure 4 图面文字又有 0.50/0.75 等标注，存在图面与正文差异；现场应以正文限值和厂家数据表/振动分析为准，并注明图面待核。
- 把 `Motor Overheating` 只归因于电机坏：故障表列系统静压低于预期（流量偏大）、电压过高/过低、转速过高或电机故障、空气密度高于预期、接线错误/接线松动；应先查供电电压/接线、系统阻力/风量、空气密度/温度，再判电机/轴承。
- 把 `Excessive Vibration` 只归因于轴承：还有地脚/叶轮 set screws/taper-lock 轮毂松动、叶轮磨损腐蚀、叶轮积料、电机轴弯、电机不平衡、支撑不足/无交叉支撑、基础薄弱/共振、基础不平；应按先外后内检查，不能直接下“换轴承”结论。
- 把 `Airflow (CFM) Too High` 中的 `Motor speed (RPM) to low` 当成笔误删掉：原文两处都写 `to low`（Too Low 和 Too High 组各一条），照录；B 条目引用时保留原文，中文解释可注明“原文如此”。
- 把 `Fan Doesn’t Operate` 的 `Power turned of elsewhere` 改成 `off`：原文是 `of`，照录。
- 把 `Airflow Too Low` 的 `Filters dirty` 当成本机自带过滤器：手册安全附件清单列 filters 为附件之一，具体是否配过滤器和型式按项目/随机资料；B 条目应写“检查/清理系统/附件过滤器（如配置）”，不假设 4D 标配过滤器或给过滤面积/压差数值。
- 把 `Blower wheel not properly located relative to the inlet bell (LM models)` 套到 PB/PBS/SPB：原表只标注 `(LM models)`；LM 为前弯多翼叶轮，其他型号不得套用该行，也不能补造 wheel-to-inlet clearance 数值。
- 把 `Motor bearings need lubrication` 理解为所有电机都要定期加脂：手册明确多数小电机为密封终身润滑；只有带 grease fittings 的电机才按电机制造厂要求加脂，且不得过量（一般 1–2 shots，手动枪 ≤40 PSI）。
- 把 `Wheel rubbing inside of housing` 当叶轮间隙问题并给间隙值：手册只在重装时要求保持 proper wheel-to-inlet clearance 并咨询厂家，未给数值；只能建议检查是否摩擦/变形/松动/积料，按厂家确认间隙/维修，不得输出型号级间隙。
- 把 `System resonance or pulsation` / `Blower operating near stall condition...` 当可现场自解的运行点：手册要求咨询 Cincinnati Fan 或销售办确认改变转速/压力/温度后的安全运行，现场不得擅自超最大安全转速或改系统曲线；不编造喘振压力/流量阈值。
- 把 `Troubleshooting` 原因当“已确诊根因”：表前明确原因不分先后，找到一条不等于唯一原因，不同现象可共享原因；只能作为检查清单，逐项排查后再判定。

### 3. 手册列出的传感器/测点与阈值（仅原文）

- 测点/仪表：无 PLC/传感器故障代码；有电机各相电流 L1/L2/L3（对比铭牌电流）、各相电压 L1/L2/L3（应大致相同）、振动速度（测点：电机顶部/侧面/端部，Figure 3；对比初始值及 Figure 4/正文限值）、温度（电机正常温度说明 174°F、热风温度 150°F、升温速率 15°F/min）、转速（不超过数据表 Maximum Safe Fan RPM）、风量 CFM/静压 SP/空气密度/海拔/气流温度（数据表字段）、噪声（用户自测暴露）、扭矩（Table 1/2）、基础重量比、管道间距（2 倍叶轮直径/1 倍叶轮直径/3 英寸罩间距）、润滑脂压力（≤40 PSI，1–2 shots）、检查周期（≤12 个月）、存放温度（≥50°F/10°C）与每月盘车 10 转。
- 未列数值/不得补造：无振动报警整定表（除正文 0.40/0.65 in/s 外）、无电机电流/电压具体整定值或允许不平衡度（仅要求不超过铭牌电流、各相约略相同）、无绝缘电阻限值（仅存放时 Megger 监测“明显下降”即查）、无轴承温度限值、无油压/油量、无风量/静压具体数值（数据表空白）、无喘振压力/流量阈值、无叶轮间隙/材质/厚度、无皮带/皮带轮参数（4D 直联）、无噪声 dB(A) 限值、无防爆 Class/Group/T 具体值（须按电机铭牌/现场分区）。
- 传感器缺失：本手册不涉及振动传感器、温度传感器、压力传感器、流量传感器、PLC、变频器、报警代码；不得从 ZTURBO B 或其他离心鼓风机借“传感器故障/报警代码/喘振边界”等条目。

### 4. 安全门与维护要点（交 B 条目光核）

- 所有检修前：停机 → 断电 → 验电 → LOTO → 等叶轮完全停转 → 防“风车”转动（manual p5、p16）；电气作业须持证电工；自动热保护电机可能自启，LOTO 前不得检查；防爆电机不是“不会爆炸”，须核对 Class/Group/T Code。
- 运行前：所有防护罩（进出口、旋转件、高温 heat slinger guard 等）必须齐全并固定；不得无管道/无防护罩运行；检查叶轮手转自由、无异物、检修门锁紧、地脚/支撑/风管紧固、阻尼器全行程无卡阻；高点动确认转向，观察方向为电机侧而非入口侧；热气体按 15°F/min 升降温，避免冷机热冲击。
- 运行中：突然振动增大立即停机；不要开检修门；不要触碰旋转件/高温壳体/排烟管；噪声区域护耳；风管/附件独立支撑；不超最大安全转速；改变转速/压力/温度前咨询厂家。
- 维护：检查叶轮积料/磨损腐蚀，清理后重新平衡/trim balance；set screws 不得复用，换新尼龙锁紧 knurled cup-point；按 Table 1/2 扭矩；电机轴承按电机厂家，密封轴承不加油；加脂不过量（1–2 shots、≤40 PSI）；润滑脂相容；4D 无独立风机轴承/皮带，不要照 Arrangement 1/2 的维护表做。
- 现场作业：高架/平台按防坠落；受限空间/风机房按许可；吊装按方案，不得吊法兰/轴/电机吊环；动火（叶轮补焊配重）须动火许可，焊机地线直接接叶轮并防轴承电流；清洁/吹扫避免粉尘飞扬与吸入；检修后恢复所有防护罩、风管连接、接地并测振动/电流/电压。

### 5. 疑点（交主审）

1. **应用范围**：手册是工业/商用离心鼓风机通用 IOM，未声明污水厂曝气专用，也无曝气池/生化池配套内容；作为 `centrifugal-blower` 第二条 active 系列，需主审确认是否接受“设备本体通用工业离心鼓风机”入库，且 B 条目不得写“曝气专用/污水厂专用”。
2. **Arrangement 4D 直联 vs 通用皮带句**：p13 有 `misalignment of the belts and/or sheaves`，Figure 2 写 `BLOWER SHEAVE`，但封面/目录/故障表/测点均为直联，且 p19–20 故障表无 fan shaft/bearings/sheaves/belts；本摘录按直联登记，建议 B 条目不写皮带/皮带轮/独立风机轴承项；请主审裁定是否在条目 note 注明“手册通用句有皮带字样，4D 为直联，按铭牌确认”。
3. **Figure 4 与正文振动限值不一致**：正文 0.40 in/s（刚性）/0.65 in/s（隔振），Figure 4 抽取文字含 `Alarm, vibration isolator mount (.75)`、`Normal (.40)`、`Normal, rigid mount (.50)`；数值可能因图面/单位/排版抽取错位，需主审/B 以正文为准并在 entry 注明 Figure 4 需原件核对，不能写成全系列统一 0.75/0.50。
4. **文档号与文件名差异**：官方 URL 文件名 `CF-23-IOM-2490.pdf`，文内封面/页眉/封底为 `CF-23-IOM-24`，ISSUED 05/2024；以文内号为主，来源仍为官方直链，请主审确认接受。
5. **p26–27 空白 / 无零件图与规格**：p25 明确官网维护手册不含零件图，也不含第 2 页完整规格；因此无法从本手册获得叶轮直径、轴承型号、间隙、电机功率/转速、最大安全转速等，B 条目不得输出这些型号级数据；需现场凭铭牌/随机数据表/厂家确认。
6. **故障表无处置列**：`Troubleshooting` 仅 `Trouble` / `Cause`，无 `Cure/Fix`；B 条目 `fix` 只能按手册维护/安装/安全章节做“检查/纠正方向”，必须标明非原表处置，不得编造拆装步骤/数值；例如原因“Worn motor bearings”只能建议检查电机轴承/联系厂家，不得给轴承型号或更换扭矩。
7. **原表重复/拼写**：`Motor speed (RPM) to low` 在 Too Low 与 Too High 各出现一次；`Power turned of elsewhere` 拼写 `of`；`Loose mounting bolts, wheel set screws or taper-lock hubs` 与噪声组 `... set screws or taper-lock hubs` 略有差异（噪声组无 `wheel`）；`Fan Doesn’t Operate` 用弯引号；均照录，不合并、不改写。
8. **部分原因跨现象重复**：Actual system static pressure lower/higher、motor speed too low、dampers/valves not adjusted、motor wired incorrectly、motor out of balance、worn/corroded wheel、foreign material、loose bolts、bent motor shaft、worn motor bearings 在多个现象组重复；B 条目按现象分别建 cause，但可 `see` 互指，不删重复、不跨现象合并原因文本。
9. **安全文本冲突**：p16 允许“If possible carefully lubricate the motor bearings while the motor is running”，同时 p5/p16 要求断电 LOTO、防护罩齐全、防 windmill；B 条目安全门应按“停机断电挂牌优先；运行中加脂仅限厂家允许且有风险评估/防护”处理，不把运行中加脂写成通用步骤。
10. **高温/防爆仅按铭牌/现场**：手册未给具体允许气流温度上限（数据表空白），只给 >150°F 的升降温速率；防爆只给原则，不给具体 Class/Group/T 代码；B 条目不得输出具体允许温度、防爆等级或自行判定现场分区。
11. **无污水厂案例/无型号级案例**：同品牌同型号四要素公开案例未检索到（见 C 区）；B 条目 46 条原因均只能挂 manual，不得挂跨品牌/跨系列弱案例充型号级证据。
12. **与 unknown-tree 关系**：`references/unknown-trees/centrifugal-blower.yaml` 为只读，本岗未修改；若其中含 ZTURBO 专用报警/油/变频/传感器分支，B 条目不得直接套到本系列；需主审/B 按本手册 6 组 46 条另行适配。

## A4 实际改动文件

- 新增：`C:\Users\31315\Doubao\chats\2026-12-24\new-chat-3\wwtp-equipment-fault-skill\references\manuals\centrifugal-blower-cincinnati-4d.md`
- 修改：`C:\Users\31315\Doubao\chats\2026-12-24\new-chat-3\子agent交接\共享施工单-内容扩充91-离心鼓风机第二系列.md`（仅 A 区与 C 区）
- 临时下载核对（未纳入仓库）：`C:\Users\31315\AppData\Local\Temp\cinc.pdf`（官方 PDF，28 页，用于逐页抽取原文；未入库）
- 未改：`references/faults`、`references/catalog.yaml`、`references/unknown-trees`、`tests`、`README.md`、`SKILL.md`、`docs`、其他手册/案例；未运行 git。