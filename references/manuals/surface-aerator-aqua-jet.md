# Aqua-Aerobic Systems Aqua-Jet® Surface Mechanical Aerator 官方 O&M 手册摘录（EP-10452 + EP-10181-001）

- 厂家：Aqua-Aerobic Systems, Inc.（AASI，A Metawater Company），6306 N. Alpine Rd., Loves Park, IL 61111-7655
- 系列：Aqua-Jet® Surface Mechanical Aerator（浮筒式机械表面曝气机）
- 主源文档 1：**EP-10452 STD AquaJet AERATOR O-M Manual.doc**，*Aqua-Jet® Surface Mechanical Aerator — Operation & Maintenance Instruction Manual*，22 页，© 2017 Aqua-Aerobic Systems, Inc.，封面日期 2017-12-11
- 主源文档 2（故障表）：**EP-10181-001 Aqua-Jet Aerator Trouble Shooting Guide.doc**，*Aqua-Jet® Surface Mechanical Aerator — Troubleshooting Guide*，1 页（1 of 1），© 2017 Aqua-Aerobic Systems, Inc.，日期 2017-01-30
- 完整手册包：Section 1 General Information（PDF 49 页）、Section 2 Assembly, Installation and Start-Up（PDF 27 页）、Section 3 Maintenance and Troubleshooting（PDF 55 页）、Section 4 Component Information（PDF 25 页），共 4 节 156 个 PDF 页
- 语言：英文
- 抓取日期：2026-12-29
- 来源 URL（美国特拉华州 DNREC 公开许可听证档案，2019-07-18 ANSRWRF O&M Plan Appendix F.1 Equipment O&M Manuals）：
  - Section 1：https://documents.dnrec.delaware.gov/Admin/Documents/dnrec-hearings/2019-P-W-0016/2019%2007%2018%2020190717%20ANSRWRF%20OM%20Plan%20Section%201.pdf
  - Section 2：https://documents.dnrec.delaware.gov/Admin/Documents/dnrec-hearings/2019-P-W-0016/2019%2007%2018%2020190717%20ANSRWRF%20OM%20Plan%20Section%202.pdf
  - Section 3（含故障表）：https://documents.dnrec.delaware.gov/Admin/Documents/dnrec-hearings/2019-P-W-0016/2019%2007%2018%2020190717%20ANSRWRF%20OM%20Plan%20Section%203.pdf
  - Section 4：https://documents.dnrec.delaware.gov/Admin/Documents/dnrec-hearings/2019-P-W-0016/2019%2007%2018%2020190717%20ANSRWRF%20OM%20Plan%20Section%204.pdf
  - 所属 O&M Plan：https://documents.dnrec.delaware.gov/Admin/Documents/dnrec-hearings/2019-P-W-0016/2019%2007%2018%2020190717%20ANSRWRF%20OM%20Plan.pdf
- 来源性质：**政府公开许可听证档案（DNREC）中托管的厂家原版 O&M 手册包**，不是 aqua-aerobic.com 官网直链；文档自带 Aqua-Aerobic 版权页、文档号、日期与页码，Section 3 PDF p33–p54 为 EP-10452 完整 22 页，PDF p55 为 EP-10181-001 完整 1 页。检索 aqua-aerobic.com 仅见产品样本/宣传页，未见公开 O&M 手册直链；本手册包是本次能找到的完整、可逐页核对的公开原版。
- 说明：本文件是 A 岗手册摘录，不替代原文件。PDF 文本层为特殊偏移编码，已用页面渲染逐页核对表面文字与页码；故障表用页面图像逐格核对。

## A1 手册卡

| 字段 | 建议值 | 依据/说明 |
|---|---|---|
| 建议 line id | `surface-aerator-aqua-jet` | `surface-aerator-<brand/series>`；与原任务 94 候选 DSB 不同，改为 Aqua-Jet |
| 建议 brand | Aqua-Aerobic Systems, Inc.（AASI，A Metawater Company） | 手册封面、各文件页脚版权 |
| 建议 series | Aqua-Jet® Surface Mechanical Aerator | EP-10452 封面 |
| 建议设备名称 | 浮筒式机械表面曝气机（电机直接驱动、单轴、双叶非堵塞螺旋桨） | EP-10452、公司样本；不是倒伞齿轮减速、不是转刷/转碟、不是潜水曝气机 |
| 覆盖范围 | Aqua-Jet 系列：手册按 ≤25 HP（18.5 kW）整机预装、≥30 HP（22 kW）三大部件分装描述；手册无固定型号/功率表，具体功率、电压、频率、叶轮/电机/浮筒配置按铭牌与随机资料 | EP-10452 p1（PDF p34）Assembly and Installation General；不得把 25/30 HP 当故障阈值 |
| 结构组成 | 电机/动力段（Power Section）—一体式电机轴与双叶 316 不锈钢螺旋桨—不锈钢扩散头/导流罩—玻璃钢或 304 不锈钢浮筒—进水锥/防涡旋十字架；可选防侵蚀板、导流筒、低弹道扩散器、Arctic Pak 等 | EP-10452、Section 2 组件装配与扭矩表、Section 4 组件信息；无齿轮箱、无联轴器、无水下轴承 |
| 文档号/版本/日期 | EP-10452（O&M Manual，22 页，2017-12-11）；EP-10181-001（Troubleshooting Guide，1 页，2017-01-30）；维护/润滑/螺旋桨/清洗等支撑文件与 Section 1/2/4 同包 | 各页页脚；无版本号，以文档号和页脚日期登记 |
| 故障章节 | Section 3 PDF p55：*Aqua-Jet® Surface Mechanical Aerator Troubleshooting Guide*，EP-10181-001，1 of 1 | 全文唯一故障表；EP-10452 正文无故障表 |
| 故障规模 | 5 个 PROBLEM / 14 条 POSSIBLE CAUSE：无法启动 3、启动但喷雾减小或无喷雾 3、电机热保护跳闸 5、浮筒不水平 2、机组位置漂移 1 | 见 A2；原表每条原因有独立 SUGGESTED PROCEDURE |
| 结论 | **建议作为 `surface-aerator` 第 2 条 active 系列 `surface-aerator-aqua-jet`**；来源性质为 DNREC 公开许可档案托管的厂家原版手册，需主审确认接受该来源性质并如实标注 | 满足“原厂完整 O&M 手册 + 独立故障表 + 逐行可摘录”；不使用 DSB/匿名培训表/标准文本 |

### 结构、安装与关键维护要点（按原文，不是阈值）

- **装配/安装**：≤25 HP 整机预装；≥30 HP 分 Power Section、Float Assembly、Intake Cone / Anti-Vortex Cross Assembly 三大部件。进水锥/防涡旋十字架与浮筒底部螺栓连接并加防松螺母；动力段缓慢落座、机加工止口与扩散头法兰内径对中，拧紧并安全丝保险；整机只允许通过电机吊环起吊/入水（EP-10452 p1–p2，PDF p34–p35；Section 2 组件装配、扭矩及电缆浮子/系泊安装文件）。
- **电气/接线**：动力电缆由电机接线盒密封引入，湿区用耐湿电缆并密封接头；电压降会缩短电机寿命；接线错误会造成早期损坏；转向反时可交换三相中任意两相、不得交换地线（EP-10452 Wiring Instructions；EP-10181-001 Problem 2）。
- **运行/维护**：手册 Maintenance 节列电机润滑（Chevron Black Pearl EP 2 或批准等效脂、Endura 系列前 3 年免润滑、之后按 1–2 HP/3–25 HP/≥30 HP 分档 6 个月/6 个月/4 个月）、系泊/硬件检查、电机电流读数检查、电缆检查、外来杂物导致跳闸后检查所有紧固件；具体以随机维护表与铭牌为准，**这些周期不是故障报警阈值**。
- **清洗**：可用高压水冲洗；不得将整机浸没、不得用盐水清洗电机；TSP 有腐蚀/灼伤风险，按手册 PPE 要求（Section 3 Cleaning and Maintenance of Aqua-Jet® Aerators）。
- **拆装/维修**：拆螺旋桨每次必须更换新的 316 不锈钢 propeller pin；重装用规定扭矩与安全丝；电机轴承磨损/损坏交厂家授权电机维修；不得擅自改电机功率、电压、螺旋桨直径/螺距/材质、浮筒或系泊方式（EP-10452 Repair and Service；Section 3 Propeller Removal, Installation and Balancing Manual）。

### 安全门（区分原文与项目补充）

**原文明示：**

- Troubleshooting Guide CAUTION：“The Aqua-Jet® Aerator motor contains devices for high voltage equipment. All electrical service should be performed by an experienced and certified electrician. Before proceeding with any repair work, all power must be removed from the equipment under repair and tagged or locked out.”（EP-10181-001 p1）
- Section 1 Safety Precautions：`Disconnect and lockout all power sources to equipment before performing maintenance.`；`Personal flotation devices may not be effective in aerated basins`；`Wear Coast Guard approved personal flotation devices when servicing units in a liquid basin`；`No persons should work on aerators while alone.`；`Aerators are not made for the purpose of supporting persons...`（Section 1 p20，PDF p20）
- Section 3 Preventive Maintenance Schedule：`any work done on these type units when they are in or near a basin should be done only by persons wearing Coast Guard approved personal flotation devices. No person should work on this type of equipment while alone. The floating equipment is not made for the purpose of supporting persons to carry out maintenance work.`；在池内就地润滑时须 `lock out tag out the electrical power from all sources and use adequate personal flotation devices and safety lines and working groups of two or more`（PDF p4、p9）。
- Section 3 注脂 WARNING：就地再润滑应使用足够稳定的浮台、所有电源执行 lockout/tagout、使用救生衣和安全绳并两人以上作业。
- 安全丝：所有有孔螺栓/防松螺母必须按手册安全丝保险；任何拆下的安全丝必须在回装时更换（EP-10452 p12/p17 等 Safety Wiring 章节）。

**项目补充（非原文，B 条目安全门）：**

- 电气检查、接线、熔断器/热继电器/启动器检查必须由持证电工执行；停机、验电、挂牌上锁（LOTO）并释放残留电能后方可开接线盒/控制柜，禁止带电开柜或湿手操作。
- 池边/水上作业按临水临边防坠要求执行，穿救生衣、设安全绳、两人以上作业；不得把浮筒当工作平台或踩踏浮筒/抓电缆攀爬，检修船只/平台须稳定。
- 需要吊出/吊装整机时仅使用电机吊环和合格吊具，吊装区域清场、专人指挥；拆装螺旋桨/动力段时确认已断电并固定浮筒。
- 有限空间/气体检测仅在进入池体、集水井或密闭空间时按许可执行；废水接触按生物/化学防护和洗手消毒要求。
- 手册与故障表均未给振动烈度、轴承温度、油温、电流/热继电器整定值、振动报警值；样本中的 0.3 in/s 等宣传数值不是本故障表阈值，不得写入条目阈值。

## A2 故障表逐行摘录（EP-10181-001 p1，1 of 1）

> 原表三列：PROBLEM | POSSIBLE CAUSE | SUGGESTED PROCEDURE。原因按原表问题内编号 1–5，非全局编号；本摘录按出现顺序统一编号 `10181-r1`–`10181-r14`。

### Problem 1：Unit fails to start.（3 条）

| cause_key | POSSIBLE CAUSE（原文） | SUGGESTED PROCEDURE（原文） |
|---|---|---|
| 10181-r1 | Faulty wiring at motor junction box or loose connections. | Check wiring diagram on motor nameplate against connection in junction box and connectors. |
| 10181-r2 | Faulty wiring at control panel or loose connections. | Check wiring in control panel. |
| 10181-r3 | Improper fuses or heaters. | Check fuses and heater for proper sizes. |

### Problem 2：Motor starts but appears to have reduced or no spray pattern affect.（3 条）

| cause_key | POSSIBLE CAUSE（原文） | SUGGESTED PROCEDURE（原文） |
|---|---|---|
| 10181-r4 | Wired incorrectly, either at panel or most likely at motor. | Check wiring at motor and panel. |
| 10181-r5 | Wrong direction of rotation. | Reverse any two of the three phases—not ground. |
| 10181-r6 | Something affecting propeller, such as debris; or possibly inlet or outlet obstructions. | Check unit physically and remove any debris. KEEP BASIN CLEAN AND FREE FROM DEBRIS. |

### Problem 3：Motor heater trips out.（5 条）

| cause_key | POSSIBLE CAUSE（原文） | SUGGESTED PROCEDURE（原文） |
|---|---|---|
| 10181-r7 | Faulty wiring. | Check all wiring for shorts and loose connections. |
| 10181-r8 | Wrong heaters in starter. | Check for proper sizing. |
| 10181-r9 | Debris affecting propeller. | Proceed as in above section. |
| 10181-r10 | Overheated control panel. | Apply ambient compensating heaters and ventilate panels. Protect panel from direct sunlight in non-ventilated area. |
| 10181-r11 | Bearing going bad. | Check motor bearings. |

### Problem 4：Unit not floating level.（2 条）

| cause_key | POSSIBLE CAUSE（原文） | SUGGESTED PROCEDURE（原文） |
|---|---|---|
| 10181-r12 | Uneven tension on mooring cables. | Adjust mooring cables so that all cables are evenly tensioned. |
| 10181-r13 | Unnecessary pull on power cable. | Reduce pull by adjusting cable location as required. Install cable floats to relieve excess pull due to weight of cable. |

### Problem 5：Unit moving around in its location.（1 条）

| cause_key | POSSIBLE CAUSE（原文） | SUGGESTED PROCEDURE（原文） |
|---|---|---|
| 10181-r14 | Mooring line too loose. | Adjust mooring lines to proper tension (just snug—not taut). |

### 故障条目拆分口径

- Unit fails to start：10181-r1–r3 → 1 条条目 / 3 原因
- Motor starts but appears to have reduced or no spray pattern affect：10181-r4–r6 → 1 条条目 / 3 原因
- Motor heater trips out：10181-r7–r11 → 1 条条目 / 5 原因
- Unit not floating level：10181-r12–r13 → 1 条条目 / 2 原因
- Unit moving around in its location：10181-r14 → 1 条条目 / 1 原因
- 每个现象条目本地 cause id 为 c1–c5，`cause_key` 保留 `10181-r1`–`10181-r14`；跨问题不合并（如 r7 “Faulty wiring” 与 r1/r2 触点不同，分属不同现象）。

## A3 与现有 `surface-aerator-gsd` 的差异、阈值、疑点

- **同结构大类、不同厂家/结构细节**：GSD SAR 为高速轴流表面曝气机（电机上置、浮筒、进水导管/水流导板、机械密封油室），主源是企业标准 Q/CY 003-2021；Aqua-Jet 为直驱机械表面曝气机（一体化动力段、单根一体轴、双叶 316 SS 螺旋桨、扩散头、浮筒、进水锥/防涡旋十字架），主源是厂家完整 O&M 手册（EP-10452）+ 独立故障表（EP-10181-001）。两者均属 `surface-aerator` 浮筒式但不可互套故障、维护周期、轴承/密封、功率、电压、振动/绝缘数值。
- **故障表差异**：GSD 3 现象 / 14 原因（不能启动、过电流、振动/噪音）；Aqua-Jet 5 现象 / 14 原因，多出“浮筒不水平”“机组位置漂移/移动”“控制柜过热”“电机热保护跳闸”等系泊/电缆拖拽/控制柜/热保护原因；GSD 无浮筒水平/系泊位移项，Aqua-Jet 无 GSD 的“介质比重大”项。不得把 GSD 的 10.3.1 条目或 5000 h/绝缘 0–500V 当 Aqua-Jet 结论。
- **阈值/保护**：故障表本身无数值阈值；EP-10452 的润滑油品牌/周期、螺栓扭矩、安全丝、清洗剂、螺旋桨更换 pin、起吊吊环等为维护/安装要求，不是报警/停机整定；手册未给振动烈度、轴承温度、油温、热继电器/熔断器规格或电流整定值，B 不得推算或套用 GSD/样本 0.3 in/s。热继电器/熔断器检查仅写“Check fuses and heater for proper sizes”“Wrong heaters in starter → Check for proper sizing”，具体规格按铭牌/控制柜设计/随机资料。
- **电气安全边界**：本表只覆盖表面曝气机本体与随机控制回路（熔断器/加热器/启动器/控制柜）；不展开独立控制柜内部元件、变频器、PLC 程序、上游配电，条目中仅按故障表列检查项，不编造整定参数。
- **疑点/需主审裁定**：主源为 DNREC 公开许可听证档案（政府档案）托管的 Aqua-Aerobic 原版 PDF 包，非 aqua-aerobic.com 官网直链；文档有厂家版权页/文档号/日期/完整页码，建议接受并如实标注“政府许可档案托管的厂家原版手册包”。任务 94 原定 DSB 倒伞候选因无故障表未通过，本轮改立 Aqua-Jet 第 2 active 系列。

## A4 改动文件

- 新增 `references/manuals/surface-aerator-aqua-jet.md`
- 新增 `references/faults/surface-aerator-aqua-jet-*.yaml`（5 条）
- 更新 `references/catalog.yaml`、`tests/identify.jsonl`、`tests/cases.jsonl`、`tests/triage_paths.jsonl`、`README.md`、`SKILL.md`
- 未新增/修改 `references/cases/`（同品牌同型号四要素公开案例 0 篇）
- 共享施工单：`C:\Users\31315\Doubao\chats\2026-12-24\new-chat-3\子agent交接\共享施工单-内容扩充94-表面曝气机第二系列.md`