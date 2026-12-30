# World Water Works, Inc. RSP-6L 高负荷溶气气浮（DAF）装置 运行与维护手册摘录（英文原文）

> 来源说明：本文件摘自美国特拉华州自然资源与环境保护部（DNREC）公开听证档案 `2020-P-W-0014` 中的《Operation and Maintenance Manual — Dissolved Air Flotation (DAF)》，项目为 Mountaire Selbyville, DE 污水预处理工程，设备为 World Water Works, Inc. `RSP-6L` 高负荷溶气气浮装置。该 PDF 是法院/监管听证卷宗内公开的厂商完整 O&M 手册扫描件（带网页文本抽取层），不是厂商当前官网直链；抽取层存在 OCR 断词、列序错位和大小写错误，本文件引文按公开 PDF 文本抽取层照录/保守还原，关键处标注“[OCR]”。本文件只用于 A+C 岗交接与主审裁定，未改 catalog/tests。

- 文档：`Operation and Maintenance Manual — Dissolved Air Flotation (DAF)`
- 设备/工程：`RSP-6L High Rate Dissolved Air Flotation (DAF) Unit`，`Mountaire Selbyville, DE`，`2400 GPM MAX` 或 `2100 GPM MAX`（封面两处 OCR 并存）
- 编制：`World Water Works, Inc.`（Oklahoma City, OK）；`Prepared By: Matthew Burton, Operator`；`Approved By: Ryan McGovern, Director of Engineering`
- 文档号/合同号：Job # `WWW 11-225`；P.O. # `10-275-0001`
- 版本/日期：Manual revision `3.0`（正文声明）；封面签署日期 `05/25/2012`
- 页数：主手册印刷页码 `1–61`，另含未连续编号的启动检查表和图纸，以及嵌入的 `Nikuni` 泵手册（p.1–31）和 `Roots` 鼓风机手册等附件；DNREC 提供的是 `Part 1` 分卷 PDF，文本抽取未给出整卷 PDF 总页数，暂记“主手册 61 页 + 附件/嵌入手册”，待主审用原 PDF 复核总页数
- 语言：英文
- 主源 URL：https://documents.dnrec.delaware.gov/Admin/Documents/dnrec-hearings/2020-P-W-0014/operations/2012-Operation-and-Maintenance-Manual-Part-1.pdf
- 来源性质：`government_record_public_filing`（政府监管/听证公开卷宗中的厂商完整 O&M 手册，公开 PDF；非厂商官网直链、非第三方文库预览）
- 覆盖范围：`World Water Works, Inc.` `RSP-6L` 高负荷 DAF 成套装置（项目范围清单原文 `1 DAF unit (model RSP-6L) without flocculator`，即供货范围不含絮凝器）；包含斜板（Lamella）分离区、2 台运行 + 1 台安装备用 `Nikuni M80SP-1` 40 HP 溶气泵（另有 1 台货架备用）、3 台 `Boerger PL200` 5 HP 旋转凸轮污泥泵（VFD）、`Motovario CB123-160.23` 5 HP 刮渣减速电机（VFD）、链条刮板刮渣机、底部集泥锥/自动排泥阀/电磁阀、出水堰/集水、NEMA 4 控制柜 + PLC/HMI 及现场仪表。手册同时给出项目级化学加药/控制接口（3 台既有聚合物加药泵、进水流量计联动、化学加药系统 necessary to achieve goals），故障表含“Improper chemical dosage(s)”检查项；是否把化学加药配套纳入本条覆盖范围请主审裁定，本线不扩成独立加药装置条目。
- 边界：不并入隔油气浮/斜板隔油、旋流气浮、涡凹/诱导气浮（CAF）、电絮凝/电气浮、MBR/超滤/反渗透、沉淀池/澄清池、污泥浓缩机、独立加药装置/泵/空压机/控制柜、实验室小试气浮；不套用纤维转盘滤池、刮泥机、冷却塔、鼓风机或加药装置条目的阈值与原因。

## 1. 手册卡与候选对比（A1）

### 1.1 封面、目录与章节结构

- 封面可见：`Operation and Maintenance Manual`、`Dissolved Air Flotation (DAF)`、`Mountaire Selbyville, DE`、`RSP-6L`、`2400 GPM MAX`、`WWW 11-225`、`10-275-0001`、`World Water Works, Inc.`。
- 主手册目录（印刷页码）：
  1. `Safety`（p.1）；1.1 通用安全、1.2 电气锁定/挂牌、1.3 上锁/挂牌、1.4 设备安全、1.5 安全淋浴/洗眼器、1.6 防坠落、1.7 受限空间、1.8 电气安全
  2. `Equipment and Process Description`（p.1–4）；2.1 溶气气浮、2.2 混凝/絮凝、2.3 DAF 池、2.4 溶气系统、2.5 溶气机理、2.6 微气泡、2.7 化学加药
  3. `Controls`（p.11–22）；3.1–3.4 控制、3.5 PLC 输入/输出、3.6 控制描述、3.7 运行模式、3.8 报警、3.9 就地控制、3.10 控制面板
  4. `Operation`（p.23–32）；4.1 启动、4.2 停机、4.3 短时停机、4.4 长时停机、4.5 清洗、4.6–4.7 故障报警/排故、4.8 运行检查、4.9 运行图表、4.10 污泥控制、4.11 记录
  5. `Maintenance`（p.33–49）；5.1 日常维护（班次/每日/每周/每月/年度）、5.2–5.10 各部件维护、5.11 泵维护、5.12 螺栓扭矩、5.13 润滑、5.14–5.18 维护记录/维护建议/日常检查/启动检查/部件清册
  6. `Troubleshooting`（p.50–57）；6.1–6.3 启动/性能/机械故障排查，6.4 仪表与校准，6.5 污染物浓度，**6.E.c Troubleshooting 故障表（p.56–57）**
  7. `Reference`（p.58–61）；7.1 安装/操作/维护参考、7.2 计划维护、7.3 备件、7.4 参考文件
- 附件/附录：Appendix A 仪表清单、Appendix B 电气图、Appendix C 备件清单、Appendix D 排放限值、Appendix E 检查表与记录；嵌入 Nikuni 泵手册（p.1–31）、Roots 鼓风机手册等。

### 1.2 候选对比

1. **采用为主源：World Water Works, Inc.《Operation and Maintenance Manual — Dissolved Air Flotation (DAF)》（RSP-6L，Mountaire Selbyville, DE，2012-05-25，Manual revision 3.0，英文）** — 完整 O&M 手册结构，含安全、设备与工艺描述、控制、运行、维护、故障排查、附录；第 6.E.c 节有 3 张逐行可核对的 `PROBLEM / POSSIBLE CAUSE / SOLUTION` 表（Nikuni Air System、Sludge Removal、Water Quality），共 26 个“问题—原因—处置”行。保留点：来源为 DNREC 公开听证卷宗中的扫描 PDF（有 OCR 错字/列序问题），Part 1 总页数未确认，手册为 2012 年特定项目版。
2. **未采用为主源：KHN Water Treatment Equipment《Operation and Maintenance Manual of DAF》（8 页，英文，官网 PDF）** — 有官方 PDF 和 6.1–6.5“故障分析”，但只有“现象/原因”叙述，**没有逐行“原因—处置”表/处置栏**，且手册只有 8 页，安装、维护和仪表内容明显不足，不满足“完整 IOM + 故障/原因/处置表”门槛。URL：https://www.khnwatertreatment.com/Content/upload/PDF/2018343918/Operation-and-Maintenance-Manual-of-DAF.pdf。
3. **未采用：Krofta Sedicell SDC-22 O&M Manual（第三方文档站 pdfcoffee 预览）** — 第三方托管副本，来源稳定性与完整性未核；主候选已取得政府公开完整手册，不再采用第三方副本。
4. **未采用：Nijhuis i-DAF、Aerofloat、WPL、Parkson、Xylem/Evoqua、无锡工源 GY-DAF、山东中科、江苏海洲、上海中申等候选** — 本轮检索仅见产品页、样本、案例页、第三方摘要或需登录/付费文档，未取得同时满足“具名厂家完整 IOM + 逐行故障/原因/处置表”的公开 PDF；不作为主源，也不拼版。
5. **未采用：中国 HJ 2007-2010《污水气浮处理工程技术规范》等标准/规范** — 是工程设计/运行规范，不是具名厂家设备 IOM，不能替代主源故障表（可作外部背景，不写入本手册引用）。

### 1.3 结构、原理与成套组成（按手册第 2 节及附录）

- 工艺型式：矩形高负荷溶气气浮（DAF）成套装置，带斜板（Lamella）分离组件；气浮池外形 `46'-0" × 12'-0" × 12'-6"`；池体碳钢，内外表面喷砂后环氧涂层（`3-M Scotchkote 134` 熔结环氧等）；设计流量：平均 `1,800 gpm (2.592 MGD)`、最大 `2,400 gpm (3.456 MGD)`、最大额定 `3,000 gpm (4.320 MGD)`（封面另见 `2400 GPM MAX`/`2100 GPM MAX` 并存，OCR 未统一）。
- 成套组成（手册第 2 节/项目范围清单/附录）：
  - 项目范围清单（原文）：`DAF System 1 DAF unit (model RSP-6L) without flocculator`；`2 Nikuni pumps (model M80SP-1), 40 HP`；`1 Installed spare Nikuni pump (model M80SP-1), 40 HP`（Standard Equipment 另列 1 台 On-the-Shelf Spare）；`1 Motovario rake gear box and motor, 5 HP with VFD`；`1 Boerger sludge pump (model PL200), 5 HP with VFD`（标准设备清单为 3 台 Boerger PL200 5 HP w/VFD）。
  - 进水与化学加药接口：项目设计含 DAF、Controls 与 Chemical Feed Systems 以达到处理目标；进水来自既有调节池/Feed Forward 泵房，由既有控制柜手动调速；流量计在进水量 >50 gpm 时发信号启动 3 台既有聚合物加药泵与 Nikuni 泵；Sanitation Mode 期间化学泵停用。项目范围清单注明 DAF 供货不含絮凝器；手册中有关混凝/絮凝/化学加药的描述按项目接口和运行说明处理，不把化学加药装置扩成独立设备条目。
  - 分离区：DAF 池 + 斜板组件 + 出水集水/出水堰 + 液位控制；顶部浮渣由链条刮板（chain & flight，Motovario 5 HP 减速电机 + VFD + 定时器）刮入顶部污泥锥/污泥槽，再由 Boerger PL200 污泥泵（VFD，顶部污泥锥 4–20 mA 液位控制）排出。
  - 溶气系统：Nikuni `M80SP-1` 再生涡轮溶气泵（2 台运行 + 1 台安装备用，40 HP，附 1 台货架备用；标准设备型号 `M80 SP-1-S-V`）；白水压力/流量计、压力变送器 `PS-1/PS-2`（4–20 mA）、真空表/变送器、空气进口流量计/电磁阀、压力表；泵必须等 DAF 充满水并出水（出水液位传感器）后才允许启动；压力 <20 psi 持续 60 s 报警停机，>100 psi 持续 1 s 立即报警停机；设计白水压力 `60–80 psig`，真空 `5–10 inch Hg`。
  - 底部排泥：底部集泥锥/集泥管、6" Orbinox 自动阀 + SMC 电磁阀（由 PLC 定时器控制），排泥至污泥池/平衡池；手册正文提到 5 个底部集泥锥排放阀定期开启吹扫 5 s（见 4.1/运行图），具体周期见原文。
  - 控制：NEMA 4 控制柜，Allen-Bradley `CompactLogix L30ER` PLC，`C-More` 人机界面（HMI），`IFO` 系统；液位开关 `LSHH/LSH/LSL/LSLL`，液位变送器 `LIT-1001`，流量变送器 `FIT-1000`，pH 分析仪 `AIT-1000`，压力变送器 `PS-1/PS-2`，真空表/变送器；刮渣/排泥定时器；VFD（故障表 6.E.c 明确提到 VFD）。
- 运行/性能限值（附录 D，照录要点）：排放限值 `TSS max 30 mg/L`、`FOG max 15 mg/L`、`pH 6–10`、`Fecal Coliform 200 cfu/100 ml`（月几何平均/周最大值另有表，OCR 表头需复核）；设计进水为调节池出水，设计流量与污泥控制参数见 4.9/4.10。
- 安全门/联锁（第 1、3 节）：上锁/挂牌（LOTO）、受限空间、电气安全、防坠落、洗眼器；控制描述中有液位高/低报警、Nikuni 泵故障报警、PS-2 压力报警、化学加药/流量报警等；具体报警定值与延时以 PLC 画面/电气图为准，手册未逐项给数值，B 不得编造。

### 1.4 结论

- **建议主审有条件转 active**：World Water Works RSP-6L 手册为具名厂家完整 O&M 手册，第 6.E.c 节 3 张故障表共 26 行，逐行有 `PROBLEM / POSSIBLE CAUSE / SOLUTION`，满足“具名厂家完整 IOM + 逐行故障表”门槛；保留点：①来源为政府听证卷宗公开 PDF，OCR 有错字/列序错位；②主手册 61 页 + 嵌入手册/附录，Part 1 总页数未定；③手册是 2012 年 Mountaire Selbyville 项目版，非厂商当前通用版；④项目范围清单写明 DAF unit `without flocculator`，化学加药属项目配套/控制接口但故障表 r21 涉及加药检查，是否纳入本 type 覆盖边界请主审裁定；⑤无完整 PLC 报警代码表/定值、无轴承温度/振动阈值、无型号级多系列覆盖，B 不得补数或套用其他 DAF 厂家数值。
- 建议 line id：`dissolved-air-flotation-worldwaterworks-rsp6l`（A+C 不改 catalog；请主审确认）。
- 本文件只摘录项目会引用的条文、参数、安全门与故障表，非全文。

## 2. 故障表逐行清单（A2）

位置：第 6 节 `E Troubleshooting` 下 `c Troubleshooting`，印刷 p.56–57，共 3 张表、26 个“问题—原因—处置”行。`cause_key = 6.E.c-r1`–`6.E.c-r26`。**引文均按 DNREC 公开 PDF 文本抽取层照录；OCR 明显的列序错位/断词在“原表备注”说明，项目译文仅作理解，不替代原文。**

### 2.1 表 A：NIKUNI AIR SYSTEM（p.56，r1–r8）

| cause_key | 问题（quote） | 原因（quote） | 处置（quote） | 项目译文（非原文） | 原表备注 |
|---|---|---|---|---|---|
| 6.E.c-r1 | `Nikuni pump fail alarm` | `Low pressure` | `Check influent valve, make sure pump is getting enough flow volume and pump is primed properly.`；`Verify pressure transmitter is reading the same as the pressure gauge, if not check transmitter connections, replace transmitter if necessary.`；`Carefully throttle discharge (white water injection) valves closed while pump is in operation to increase discharge pressure.`；`Check mechanical seal, may require replacement` | Nikuni 泵故障报警—低压：检查进水阀、确认泵获得足够流量且已排气/灌注；核对压力变送器与就地表读数，检查接线或更换变送器；按原表操作说明调节白水注射阀；检查机械密封并视情更换 | 第 3 句 OCR 把 `closed...while pump is in operation` 列序打乱，疑为“缓慢开启/节流白水阀”；第 4 句在 OCR 中与上一句挤在一起，照录不补字 |
| 6.E.c-r2 | `Nikuni pump fail alarm` | `High pressure` | `Verify pressure transmitter is reading the same as the pressure gauge, if not check transmitter connections, replace transmitter if necessary.`；`Throttle discharge (white water injection) valves open` | Nikuni 泵故障报警—高压：核对压力变送器与压力表；节流/开启白水注射阀 | 第 2 句 OCR 为 `Throttle discharge (white water injection) valves open`，疑缺“to reduce pressure”，照录 |
| 6.E.c-r3 | `Nikuni pump fail alarm` | `PS-2 failure` | `Replace pressure transmitter` | Nikuni 泵故障报警—PS-2 故障：更换压力变送器 | OCR 将 `PS-2 failure` 排到问题/原因列边界，按语义归入原因列 |
| 6.E.c-r4 | `Nikuni pump fail alarm` | `Motor overload` | `Reset overload heater in panel. Check wiring. Monitor motor temperature during operation. Check amp draw of pump during operation.` | Nikuni 泵故障报警—电机过载：复位柜内过载热继电器；检查接线；运行中监视电机温度与泵电流 | — |
| 6.E.c-r5 | `Insufficient dissolved air` | `Insufficient air supply` | `Check roto meter, clean if necessary` | 溶气不足—供气不足：检查转子流量计，必要时清理 | OCR 写 `roto meter`，疑为 `rotometer`，照录 |
| 6.E.c-r6 | `Insufficient dissolved air` | `Insufficient vacuum` | `Adjust suction gate valve to achieve 5-10 inch Hg` | 溶气不足—真空不足：调节吸入侧闸阀，使真空达到 5–10 inch Hg | — |
| 6.E.c-r7 | `Insufficient dissolved air` | `Insufficient discharge pressure` | `Verify pressure gauge and transmitter are reading the same, if not check transmitter connections, replace transmitter if necessary.`；`Adjust injection valves to 60-80 psi` | 溶气不足—排出压力不足：核对压力表与变送器，检查接线或更换变送器；调节注射阀至 60–80 psi | OCR 前句略去 `pressure gauge and transmitter` 连读，已按原表词组还原 |
| 6.E.c-r8 | `Solenoid failure` | `Solenoid failure` | `Check solenoid at suction side of pump for its action. This is a delayed on when the pump is turned on.` | 电磁阀故障：检查泵吸入侧电磁阀动作；该阀在泵启动后延时开启 | 原表将 `Solenoid failure` 写在问题栏，原因栏空缺；本行按“问题=原因=电磁阀故障”记录，不补写新原因 |

### 2.2 表 B：SLUDGE REMOVAL（p.56，r9–r20）

| cause_key | 问题（quote） | 原因（quote） | 处置（quote） | 项目译文（非原文） | 原表备注 |
|---|---|---|---|---|---|
| 6.E.c-r9 | `Rake motor not running` | `VFD not functioning properly` | `Check VFD operation` | 刮渣电机不运行—VFD 工作异常：检查 VFD 运行 | OCR 题头为 `SLUDGE REMOVAL`，刮渣机属污泥排除段 |
| 6.E.c-r10 | `Rake motor not running` | `Output speed set too low` | `Change output speed >20 Hz` | 刮渣电机不运行—输出转速设定过低：调整输出转速至 >20 Hz | 原表用 `>` 号，照录；不是通用设定值 |
| 6.E.c-r11 | `Rake motor not running` | `Timers not set properly` | `Check timer settings` | 刮渣电机不运行—定时器设置不当：检查定时器设置 | — |
| 6.E.c-r12 | `Rake motor not running` | `No power to motor` | `Make sure disconnect is on` | 刮渣电机不运行—电机无电：确认隔离开关已合上 | — |
| 6.E.c-r13 | `Rake stalling out` | `Solids too thick` | `Adjust weir pipes for wetter solids. Increase on time of rakes. Lower polymer dosage.` | 刮渣机堵转/失速—固体过稠：调整堰管使固体更湿；延长刮渣机开启时间；降低聚合物投加量 | 原文三条处置并列，B 不得只取“降低聚合物”而省略排渣/刮渣调整 |
| 6.E.c-r14 | `Rake stalling out` | `Flight hung on beach` | `Tighten chain tension, remove link if necessary.` | 刮渣机堵转/失速—刮板卡在滩台：张紧链条，必要时拆去一节链节 | 本行仅指“刮板卡在滩台/链条松弛”，不涵盖链条断裂/刮板连接失效 |
| 6.E.c-r15 | `Bottom cone not opening` | `Timers not set properly` | `Check timer settings` | 底部集泥锥打不开—定时器设置不当：检查定时器设置 | — |
| 6.E.c-r16 | `Bottom cone not opening` | `Insufficient air supply` | `Check compressed air supply (60 psi min).` | 底部集泥锥打不开—供气不足：检查压缩空气供应（最低 60 psi） | 与 r5 的“溶气供气”区分：本行为排泥阀气动供气 |
| 6.E.c-r17 | `Bottom cone not opening` | `Malfunctioning solenoid` | `Check solenoid operation; replace if necessary.` | 底部集泥锥打不开—电磁阀故障：检查电磁阀动作，必要时更换 | — |
| 6.E.c-r18 | `Bottom cone not opening` | `Fouled valve` | `Service automatic valve.` | 底部集泥锥打不开—阀门堵塞/污堵：检修自动阀 | — |
| 6.E.c-r19 | `Water level in DAF rising` | `Increased flow` | `Check flow rate into DAF unit.` | DAF 池液位上升—进水量增大：检查进入 DAF 的流量 | — |
| 6.E.c-r20 | `Water level in DAF rising` | `Solids build up in DAF` | `Clean DAF unit and clean effluent laterals.` | DAF 池液位上升—池内积泥：清洗 DAF 池并清理出水支管/集水管 | OCR 写 `Solids build up`，照录 |

### 2.3 表 C：WATER QUALITY（p.57，r21–r26）

| cause_key | 问题（quote） | 原因（quote） | 处置（quote） | 项目译文（非原文） | 原表备注 |
|---|---|---|---|---|---|
| 6.E.c-r21 | `Solids carryover in effluent` | `Improper chemical dosage(s)` | `Check chemical supply; check pumps for prime; check desired dosage vs actual via drawdown; jar test adjust dosage if needed; consider different injection point for more or less mixing.` | 出水带泥/悬浮物—化学加药不当：检查药剂供应；检查加药泵是否灌注；通过液位下降法核对实际与目标投加量；做烧杯试验并视情调整投加量；考虑改变加药点以增减混合 | 原表提及 `chemical supply` 与加药泵，说明化学加药在成套运行范围内；不据此扩成独立加药装置条目 |
| 6.E.c-r22 | `Solids carryover in effluent` | `pH out of range` | `Check pH, calibrate if needed.` | 出水带泥—pH 超出范围：检查 pH，必要时校准 | — |
| 6.E.c-r23 | `Solids carryover in effluent` | `Solids mat too light on DAF` | `Decrease skimmer run times (about 6" thick mat in middle).` | 出水带泥—浮渣层过薄：缩短刮渣机运行时间（池中部浮渣层约 6 英寸厚） | 原表给的 6 英寸是定性参考，不是统一设定值 |
| 6.E.c-r24 | `Solids carryover in effluent` | `Solids mat too heavy on DAF` | `Increase skimmer run times.` | 出水带泥—浮渣层过厚：延长刮渣机运行时间 | — |
| 6.E.c-r25 | `Solids carryover in effluent` | `Solids build-up in DAF` | `Increase cone purge times. Shut down unit and clean.` | 出水带泥—池内积泥：延长集泥锥吹扫时间；停机清洗 | — |
| 6.E.c-r26 | `Solids carryover in effluent` | `Overload condition` | `Compare actual loading with design loading.` | 出水带泥—超负荷：将实际负荷与设计负荷对比 | 与 r19“流量增大”不同：本条是负荷/固体负荷对比，不写成液位报警 |

### 2.4 读表规则与异常

1. 故障表是 3 张表按印刷行排列，本文件保留 26 个 `cause_key`，不把一行拆成多行，也不把“问题—原因—处置”合并成一段。
2. `6.E.c-r8` 的 `Solenoid failure` 在原表问题/原因栏边界；本文件只记“电磁阀故障/检查泵吸入侧电磁阀、延时开启”，不把它与 `6.E.c-r17` 的“底部集泥锥电磁阀故障”混用。
3. `6.E.c-r5`（溶气供气/转子流量计）与 `6.E.c-r16`（排泥气动压缩空气最低 60 psi）是两套不同气路，前者不能套用 60 psi，后者不能套用转子流量计。
4. `6.E.c-r14` 只是“刮板卡在滩台/链条松弛”，不能拿链条断裂、刮板连接失效、驱动轴应力裂纹案例硬挂本行；本手册故障表没有“链条断裂/驱动轴断裂”原因行。
5. `6.E.c-r23` 的 6 英寸是原表括注的定性观察值；`6.E.c-r10` 的 `>20 Hz` 是原表处置建议；`6.E.c-r6` 的 `5–10 inch Hg`、`6.E.c-r7` 的 `60–80 psi`、`6.E.c-r16` 的 `60 psi min` 均为手册原文给定值，B 不得改成其他厂家值或写成通用报警定值。
6. 本手册故障表没有“溶气释放器堵塞”“饱和罐/溶气罐液位过低”“驱动轴应力裂纹”“PLC 故障”“控制柜烧线”“箱体腐蚀穿孔”等独立原因行；相关案例只能进 C3 近失/边界，不能硬挂到相邻行。

## 3. 与现有条目的差异、阈值、传感器、疑点（A3）

- 与 `fiber-disc-filter`（纤维转盘滤池）：滤池是滤布/转盘过滤悬浮物，故障围绕减速机/链条、反抽吸泵、滤布、浮球、电动阀；本机是压力溶气微气泡浮选 + 斜板分离 + 顶部链条刮渣 + 底部集泥锥排泥，故障围绕 Nikuni 溶气泵/压力/真空、刮渣电机/刮板、底部集泥锥、液位与出水带泥。不得把滤布破损、反洗负压、滤盘不转案例搬入本线，也不得把本线 DAF 浮渣/出水带泥案例搬到滤池。
- 与 `scraper`（中心/周边传动刮泥机）：刮泥机是沉淀池底部污泥刮集，本机的刮渣机是气浮池顶部浮渣刮除；`scraper` 的周边传动/中心传动、扭矩保护、刮泥板/链条案例不等于本机顶部刮渣机；不得把刮泥机“池底积泥/刮板过载”阈值套到 DAF 顶部刮渣。
- 与 `suction-dredger`（吸泥机）、`cooling-tower`（冷却塔）、`centrifugal-blower`（离心鼓风机）：分别为池底吸泥、循环水冷却、曝气/供气设备；本机即使含 Nikuni 泵、压缩空气/鼓风机配套，也作为 DAF 成套的溶气/排泥气路部位，不扩成独立泵/鼓风机条目。
- 与 `integrated-dosing-system`（一体化加药装置）：本机第 2.7/4.7 与故障表 r21 涉及化学加药和烧杯试验，但装置本体是 DAF 成套；不得把 PAC/PAM 加药泵/加药罐故障单独拆成加药装置条目。若主审认为成套边界不应包含化学加药，B 阶段应把 r21 限定为“检查/调整本机配套加药”，不写药液配制/储罐系统。
- 与隔油气浮/斜板隔油、涡凹/诱导气浮（CAF）、电絮凝/电气浮、MBR/超滤/反渗透、沉淀池/澄清池、污泥浓缩机、实验室小试气浮：工艺原理/设备边界不同；隔油/CAF/电絮凝/膜过滤/沉淀浓缩案例只作外部边界或低置信跨机理弱旁证，不计本 type 型号级覆盖。
- 阈值（手册原文给出，均是该 RSP-6L 项目参数/处置建议，不是全行业通用报警值）：设计平均 1,800 gpm（2.592 MGD）、最大 2,400 gpm（3.456 MGD）、最大额定 3,000 gpm（4.320 MGD）；封面另见 2400/2100 GPM MAX 并存；池体 46'-0"×12'-0"×12'-6"；Nikuni 泵压力 <20 psi 持续 60 s 报警停机、>100 psi 持续 1 s 立即报警停机；PS-2 控制/白水压力 60–80 psig；真空 5–10 inch Hg；集泥锥气动压缩空气最低 60 psi；刮渣 5 HP 电机 + VFD，故障表处置建议输出速度 >20 Hz；刮渣定时器可设运行 1–10 min、停 0–10 min（0 停可连续运行）；顶部污泥锥 4–20 mA 液位控制；顶部浮渣层正文另见 `a small solids blanket of 1-2"`，故障表 r23 写 `about 6" thick mat in middle`（并存，不统一）；排放限值 TSS max 30 mg/L、FOG max 15 mg/L、pH 6–10、Fecal Coliform 200 cfu/100 ml（附录 D）。B 不得把上述数值写成所有 DAF 的通用阈值。
- 传感器/执行机构（仅按手册）：Nikuni 泵出口 4–20 mA 压力变送器 PS-1/PS-2、真空表/变送器、空气进口流量计（RMB-55-SSV）/电磁阀（VX2240-03N-3D1）、白水压力表、液位开关 LSHH/LSH/LSL/LSLL、出水液位传感器（Nikuni 泵启动许可）、液位变送器 LIT-1001、流量变送器 FIT-1000、pH 分析仪 AIT-1000、顶部污泥锥液位变送器（4–20 mA）、底部集泥锥电磁阀（SMC NVFS2100-5FZ）与 6" Orbinox 自动阀、PLC（Allen-Bradley CompactLogix L30ER）、HMI（C-More）、VFD、刮渣/排泥定时器、化学加药泵。手册未见轴承温度、振动、油位在线传感器和完整 PLC 报警代码表；B 不得补写。
- 未给阈值/定值：PLC 报警具体代码/延时（除上述 <20 psi/60 s、>100 psi/1 s 外）、溶气罐液位具体报警值、PS-1/PS-2 内部设定细则、刮渣/排泥定时器整定值、底部集泥锥吹扫周期（正文只见 `five bottom collection cone purge valves open for five seconds`，未给周期）、VFD 下限（r10 只给处置建议 >20 Hz）、聚合氯化铝/铁盐/聚合物投加量、污泥浓度/含水率、轴承温度/振动阈值、箱体腐蚀减薄限值。B 不得编造。
- 疑点：①DNREC PDF 是扫描件 + OCR 层，典型错字：`roto meter`（疑 rotometer）、`Solids build up`、`5-10 inch Hg`/`60-80 psi` 单位大小写、`Change output speed >20 Hz`、r1 处置列序错位；本文件已照录/标注，待主审用原 PDF 页面图复核。②封面 `2400 GPM MAX` 与 `2100 GPM MAX` 并存，正文设计流量为平均 1,800/最大 2,400/最大额定 3,000 gpm；不自行统一。③主手册 61 页 + 未编号表单/图纸 + 嵌入 Nikuni 手册 31 页 + Roots 鼓风机手册，DNREC 为 Part 1 分卷，整卷 PDF 总页数未确认。④手册为 2012 年 Mountaire Selbyville 特定项目版，非厂商当前全系列 IOM；只能用 `RSP-6L` 本项目手册覆盖，不代表 World Water Works 全部 DAF 系列。⑤项目范围清单写 `DAF unit (model RSP-6L) without flocculator`，但手册正文/故障表又涉及混凝絮凝与化学加药检查；是否把化学加药配套纳入本 type 覆盖边界请主审裁定，B 不得写成 RSP-6L 自带完整混凝絮凝成套。⑥顶部浮渣层厚度正文写 `1-2"`、故障表 r23 写 `6" thick mat in middle`，两处并存，照录不统一。⑦Nikuni 泵台数：项目范围清单写 2 台 + 1 台安装备用，标准设备清单写 2 台运行 + 1 台安装备用 + 1 台货架备用，备件页写 `3 x 80SP1`，以原 PDF 复核，不自行统一。

## 4. 改动文件（A4）

- 新增：`references/manuals/dissolved-air-flotation-worldwaterworks-rsp6l.md`。
- 修改：`子agent交接/共享施工单-内容扩充148-溶气气浮设备.md` 的 A 区、C 区。
- 未改：`references/faults`、`references/catalog.yaml`、`references/unknown-trees`、`tests`、`README.md`、`SKILL.md`、`docs`、已有手册与案例；未运行 git。
