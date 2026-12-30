# Graco Husky 1050 气动隔膜泵安装、操作、维护与故障排查手册摘录（官方英文版）

- 主源文档 1（安装/操作/维护）：`Operation — Husky® 1050 Air-Operated Diaphragm Pump`，文档号 `312877ZAG`，`EN`，**28 页**，封面标 `125 psi (0.86 MPa, 8.6 bar) Maximum Fluid Working Pressure`、`125 psi (0.86 MPa, 8.6 bar) Maximum Air Input Pressure`，适用 `1050A / 1050C / 1050F / 1050H / 1050P / 1050S`；编制 `Graco`（封面 `GRACO`，PDF 属性 author `Graco`，modDate `2022-03-17`）。
- 主源 URL 1：https://www.graco.com/content/dam/graco/tech_documents/manuals/312/312877/312877EN-ZAG.pdf
- 主源文档 2（故障排查/维修/零配件，同厂同系列配套手册）：`Repair/Parts — Husky® 1050 Air-Operated Diaphragm Pump`，文档号 `313435ZAN`，`EN`，**34 页**，PDF 标题 `313435ZAN, Manual, 1050 Air-Operated Diaphragm Pump, Repair/Parts, English`，modDate `2021-12-07`。
- 主源 URL 2：https://www.graco.com/content/dam/graco/tech_documents/manuals/313/313435/historic/313435EN-ZAN.pdf
- 下载 / 摘录日期：2026-12-30
- 来源性质：Graco 官方网站（`graco.com`）公开的完整官方英文 PDF（`official_pdf`）。`312877ZAG` 的 `Related Manuals` 明确把 `313435 Husky 1050 Air-Operated Diaphragm Pump, Repair/Parts` 列为配套手册；两册同厂同系列、互相引用，按一套官方手册摘录，不拼接其他厂家或系列。两册均为英文原版，无官方中文版随附；本文件中的中文仅为项目翻译，用于检索、追问和条目字段，安全与电气/机械作业以英文原文为准。
- 说明：本文件只摘录项目引用的条文、参数与故障表，非全文。故障表为 `313435ZAN` 第 6–7 页 `Troubleshooting` 的 `Problem / Cause / Solution` 原表逐行照录；英文 `quote` 已按 PDF 页文本去空白后核对（保留原表跨行断词连字符，如 `dam- aged`、`Acces- sories`），中文为项目翻译。
- 覆盖边界：本手册第 1、4 页及 `312877ZAG` 第 4 页适用 **Graco Husky 1050 1 英寸气动双隔膜泵**，含 `1050A`（铝）、`1050C`（导电聚丙烯）、`1050F`（PVDF）、`1050H`（哈氏合金）、`1050P`（聚丙烯）、`1050S`（不锈钢）及中心法兰/端法兰/三夹法兰等配置。只收泵本体及手册明确列出的整机组成（模块化空气阀/配气阀、先导阀、中心体、两片隔膜与隔膜轴、流体盖/歧管、止回球/阀座/歧管 O 形圈、消声器、空气进口/排气口、DataTrak/Pulse Count/远程气控选件按手册所列）。不并入独立空压机、储气罐、干燥机、独立气源三联件、计量泵/隔膜计量泵、一体化加药装置、干粉投加、螺杆泵、凸轮转子泵、潜污泵、端吸泵、立式多级泵、双吸中开泵、自吸泵、内回流泵、独立控制柜或独立加药撬；DataTrak/Pulse Count/远程气控/ATEX 认证为派生或选配配置，仅在故障表明确注明时适用。

## 1. 产品识别与覆盖型号

- 封面（两册第 1 页）：`Husky® 1050 Air-Operated Diaphragm Pump`；`1-inch pump with modular air valve for fluid transfer applications. For professional use only.`；`125 psi (0.86 MPa, 8.6 bar) Maximum Fluid Working Pressure`；`125 psi (0.86 MPa, 8.6 bar) Maximum Air Input Pressure`。
- 泵型号矩阵（`312877ZAG` P4 / `313435ZAN` P4）：配置号示例 `1050A-PA01AA1SSBNBNPT`；`1050` 为泵尺寸，浸润部分材料 `A` 铝、`C` 导电聚丙烯、`F` PVDF、`H` 哈氏合金、`P` 聚丙烯、`S` 不锈钢；`P` 为气动驱动；空气阀/监控代号 `A01A` 标准、`A01B` Pulse Count、`A01C` DataTrak、`A01D` Remote（远程气控）、`A01E` 可选 FKM 密封、`A01H` 标准灰色、`AC1A` CSA、`AU1A/AU3A` UL；流体盖/歧管 `A1/A2` 铝标准英制/公制接口、`C1/C2` 导电聚丙烯中心/端法兰、`F1/F2` PVDF 中心/端法兰、`H1/H2` 哈氏合金标准英制/公制接口、`P1/P2` 聚丙烯中心/端法兰、`S1/S2` 不锈钢标准英制/公制接口、`S5-1/S5-2/S5-3` 不锈钢中心法兰/三夹接口。其他位为阀座、阀球、隔膜、歧管 O 形圈代码，现场以铭牌配置号核对。
- 结构与工作原理（`313435ZAN` P4、P8–P16 及 `312877ZAG` P4、P9、P13、P15；项目概述，非逐字引文）：Husky 1050 为 1 英寸气动双隔膜容积式泵，压缩空气经模块化空气阀/先导阀交替送入两侧空气腔，驱动中心体两侧的隔膜与隔膜轴往复，使两侧液腔交替吸液、排液；液路靠进、出口止回球与阀座单向导通；空气阀安装在中心体上，排气口装消声器。`1050A` 进/出口歧管各有 4 个 `1 in. npt(f) or bspt` 螺纹口，未用口用堵头封住；塑料泵（1050P/C/F）为 1 英寸 ANSI/DIN 凸面法兰（中心或端部）；1050H/1050S 各 1 个 1 英寸螺纹口（部分 1050S 带法兰中心口）。`1050S` 三夹/中心法兰等属于同系列配置。
- `312877ZAG` P11：空气进口 `1/2 npt(f)`，最小空气软管内径 `3/8 in. (10 mm) ID`；P12：排气口 `3/4 npt(f)`，`Do not restrict the air exhaust port. Excessive exhaust restriction can cause erratic pump operation.`；排气可接远程排气软管，最小内径 `3/4 in. (19 mm) ID`，并在排气端放容器接隔膜破裂时排出的液体。
- `312877ZAG` P15–P16：`1050A` 可用流体泄压套件 `238428`，塑料泵用 `112119`；出口管线热膨胀或下游活塞泵止回失效可能造成超压，必要时在泵出口安装泄压阀。
- `312877ZAG` P9、P13：入口流体压力不得高于出口工作压力的 25%，否则止回球关闭不及时、泵效率下降并缩短隔膜寿命；多数物料入口压力约 `3 - 5 psi (0.02- 0.03 MPa, 0.21-0.34 bar)` 足够。

## 2. 安装、操作、维护与安全要点（`312877ZAG`）

### 2.1 安全警示（P5–P8；英文原文摘录）

- 火灾/爆炸及静电：`Flammable fumes, such as solvent and paint fumes, in work area can ignite or explode.` `Ground all equipment in the work area.` `Use only grounded hoses.` `If there is static sparking or you feel a shock, stop operation immediately. Do not use equipment until you identify and correct the problem.` `Static charge may build up on plastic parts during cleaning and could discharge and ignite flammable materials and gases.` `Do not clean with a dry cloth.`
- 设备误用：`Do not exceed the maximum working pressure or temperature rating of the lowest rated system component.` `Use fluids and solvents that are compatible with equipment wetted parts.` `Do not leave the work area while equipment is energized or under pressure. Turn off all equipment and follow the Pressure Relief Procedure in this manual when equipment is not in use.` `Check equipment daily. Repair or replace worn or damaged parts immediately with genuine manufacturer’s replacement parts only.`
- 带压设备：`Follow Pressure Relief Procedure in this manual, when you stop spraying and before cleaning, checking, or servicing equipment.` `Tighten all fluid connections before operating the equipment.` `Check hoses, tubes, and couplings daily. Replace worn or damaged parts immediately.`
- 热膨胀：`Fluids subjected to heat in confined spaces, including hoses, can create a rapid rise in pressure due to the thermal expansion. Over-pressurization can result in equipment rupture and serious injury.`
- 铝件/氯化烃：`Do not use 1,1,1-trichloroethane, methylene chloride, other halogenated hydrocarbon solvents or fluids containing such solvents.` `Many other fluids may contain chemicals that can react with aluminum. Contact your material supplier for compatibility.`
- 塑料件清洗：`Use only compatible water-based solvents to clean plastic structural or pressure-containing parts.` 
- 毒性流体/烟雾：`Toxic fluids or fumes can cause serious injury or death if splashed in the eyes or on skin, inhaled, or swallowed.` `Route exhaust away from work area. If diaphragm ruptures, fluid may be exhausted with air.` `Store hazardous fluid in approved containers, and dispose of it according to applicable guidelines.`
- 高温与个人防护：`Equipment surfaces and fluid that’s heated can become very hot during operation. To avoid severe burns: • Do not touch hot fluid or equipment.` `You must wear appropriate protective equipment when operating, servicing, or when in the operating area of the equipment`（按流体/溶剂厂家建议穿戴防护服、呼吸器、护目镜、手套和听力防护）。
- 泄压步骤（P8/P17）：`1. Shut off the air supply to the pump.` `2. Open the dispensing valve, if used.` `3. Open the fluid drain valve to relieve fluid pressure. Have a container ready to catch the drainage.` 带压/滞留空气警告：`Trapped air can cause the pump to cycle unexpectedly, which could result in serious injury from splashing.`
- 接地（P10）：`Loosen the grounding screw (GS). Insert one end of a 12 ga. minimum ground wire (R) behind the grounding screw and tighten the screw securely. Do not exceed 15 in-lb (1.7 N•m). Connect the clamp end of the ground wire to a true earth ground.` 空气/流体软管总长最大 `500 ft (150 m)`，仅用接地软管；首次安装后检查电气连续性并定期复测。塑料件长时间直射阳光会降解，避免长时间暴晒。

### 2.2 安装与启动（P9–P17）

- 首次使用前检查并复拧全部外部紧固件（P9/P17）；启动前确认泵可靠接地、各接头拧紧，吸料管放入待泵送流体，流体软管末端放入合适容器，关闭流体排液阀，回调空气调压阀并打开放气式主空气阀（置零后再缓慢升压）。
- 空气管路（P11）：装空气过滤调压器及压力表（`Install an air regulator (C) and gauge to control the fluid pressure. The fluid stall pressure will be the same as the setting of the air regulator.`）；靠近泵装放气式主空气阀（`bleed-type master air valve (B)`）用于泄放滞留空气，位于调压器下游；所有气路附件上游另设主空气阀（`E`）；装气源过滤器（`F`）除去杂质和水分；使用接地柔性空气软管（`A`），最小内径 `3/8 in. (10 mm) ID`。远程先导气控型号（`A01D`/Remote）：先导管接先导阀，先导供气压力不得超过主气源压力的 25–50%，过高会导致漏气或停转排气过多。
- 排气（P12）：`Do not restrict the air exhaust port.` 远程排气时拆下消声器（`T`），接接地排气软管（`U`）并在地远端接消声器，软管最小 `3/4 in. (19 mm) ID`（超过 `15 ft (4.57 m)` 需加粗），避免急弯/扭结，末端放容器接隔膜破裂漏出的流体。
- 流体管路（P13）：用接地柔性进/出料软管；出口附近安装流体排液阀（`J`）和出口截止阀（`K`）；尽量缩短吸料管、靠近料源安装。
- 首次启动/调节（P17）：先接地并检查紧固；`Slowly increase air pressure with the air regulator just until the pump starts to cycle. Allow the pump to cycle slowly until all air is pushed out of the lines and the pump is primed.` `Use lowest possible air pressure to prime, just enough to cycle the pump. If the pump does not prime as expected, turn air pressure DOWN.` 更换 Husky 1040 时，Husky 1050 效率更高，进气压力约降低 20% 以保持等效流量。
- 维护（P18–P19）：泵出厂已润滑，正常使用终身无需补加润滑；建立预防性维护计划（对防止隔膜失效泄漏尤其重要）；每次使用前检查软管、螺纹连接和紧固件，一般每两个月复拧紧固件；停泵/检查/调整/清洗/维修前必须执行泄压步骤；停机前冲洗并泄压，防止物料干结或冻结；流体盖/歧管紧固件扭矩 `90 in-lb (10.2 N•m)`，空气阀紧固件按交叉顺序：塑料中心体 `55 in-lb (6.2 N•m)`、金属中心体 `80 in-lb (9.0 N•m)`，流体盖先于歧管完全拧紧；塑料泵法兰螺栓 `10-15 ft-lb (14-20 N•m)`。

### 2.3 主要技术参数（`312877ZAG` P26–P27）

- 最大流体工作压力 `125 psi (0.86 MPa, 8.6 bar)`；空气压力工作范围 `20-125 psi (0.14-0.86 MPa, 1.4-8.6 bar)`；每循环排量 `0.17 gal. (0.64 liters)`；最大自由流量 `50 gpm (189 lpm)`；最大泵速 `280 cpm`；最大吸程 `16 ft (4.9 m) dry, 29 ft (8.8 m) wet`；最大允许固体颗粒 `1/8 in. (3.2 mm)`；灌充容积 `0.375 gal (1.42 liters)`；推荐连续运行循环速率 `93 - 140 cpm`，循环系统 `20 cpm`；空气耗量（`70 psi`、`20 gpm`）`25 scfm`，最大 `67 scfm`；噪声声功率 `78 dBa`（70 psi/50 cpm）和 `90 dBa`（100 psi 全流量），声压 `84 dBa` 和 `96 dBa`；空气进口 `1/2 npt(f)`。
- 流体温度范围按隔膜/阀球/阀座材料及泵体材质查 P27 表，不同材料组合不同（如铝/哈氏合金/不锈钢泵 FKM `-40° to 275°F` / `-40° to 135°C`，聚丙烯/导电聚丙烯泵 FKM `32° to 150°F` / `0° to 66°C`，PVDF 泵 FKM `10° to 225°F` / `-12° to 107°C` 等），须按铭牌配置和实际接液材料核对，不得跨材质套用。
- 重量：`1050A` `23 lb. (10.5 kg)`，`1050C/1050P` `18 lb. (8.2 kg)`，`1050F` `26 lb (11.8 kg)`，`1050H` `41 lb. (18.6 kg)`，`1050S` 按中心体材质 `36.3–60.0 lb. (16.5–27.2 kg)`。

### 2.4 维修要点（`313435ZAN` P8–P16，摘要）

- `Pressure Relief Procedure` 后断开气源；更换/维修空气阀、先导阀、止回球/阀座、隔膜与中心体时按手册步骤和扭矩执行；拆装前排空泵内残液，按手册检查空气阀杯/板、先导阀 U 形圈、阀板、止回球/阀座、隔膜、隔膜轴螺栓及 O 形圈、歧管 O 形圈、中心体轴承/轴封等（故障表指向页码见下）。本线在 B 阶段只按故障表建原因，不将维修步骤包成用户必须拆机的检查项。

## 3. 故障排查表（`313435ZAN` 第 6–7 页，Problem / Cause / Solution 逐行照录）

- 原表共 **11 个 Problem 标题 / 47 条 Cause 行**（按 `TS-r1`–`TS-r47` 编号；`TS` 代表 Troubleshooting 第 6–7 页，`r` 为该 Cause 在整张表的连续行号）。原表一个 Problem 跨多行 Cause/Solution，本摘录按原表顺序逐行保留，未合并、未删行。
- 页码为 `313435ZAN` 印刷页码/PDF 页；`See page N` 为原表对维修章节的指引。`Remote air control models` 仅适用于带远程气控的型号（配置号空气阀/监控位为 `A01D` / Remote 等），不带该配置的现场不要作为必查项；`DataTrak`/`Pulse Count` 仅适用于选配该监控的型号，其专用诊断见 DataTrak 手册 `313840`（本线未摘录，不纳入 A2）。

| cause_key | Problem（原文） | Cause（原文 quote） | Solution（原文 quote） | 位置 / 说明 |
|---|---|---|---|---:|
| TS-r1 | Pump cycles but will not prime. | `Pump is running too fast, causing cavitation before prime` | `Lower air inlet pressure.` | P6，Problem 1 第1条 |
| TS-r2 | Pump cycles but will not prime. | `Check valve ball severely worn or wedged in seat or manifold.` | `Replace ball and seat. See page 12.` | P6，Problem 1 第2条 |
| TS-r3 | Pump cycles but will not prime. | `Seat severely worn.` | `Replace ball and seat. See page 12.` | P6，Problem 1 第3条 |
| TS-r4 | Pump cycles but will not prime. | `Outlet or inlet clogged.` | `Unclog.` | P6，Problem 1 第4条 |
| TS-r5 | Pump cycles but will not prime. | `Inlet or outlet valve closed.` | `Open.` | P6，Problem 1 第5条 |
| TS-r6 | Pump cycles but will not prime. | `Inlet fittings or manifolds loose.` | `Tighten.` | P6，Problem 1 第6条 |
| TS-r7 | Pump cycles but will not prime. | `Manifold o-rings damaged.` | `Replace o-rings. See page 12.` | P6，Problem 1 第7条 |
| TS-r8 | Pump cycles at stall or fails to hold pressure at stall. | `Worn check valve balls, seats, or o-rings.` | `Replace. See page 25.` | P6，Problem 2 第1条 |
| TS-r9 | Pump will not cycle, or cycles once and stops. | `Air valve is stuck or dirty.` | `Disassemble and clean air valve. See page 9. Use filtered air.` | P6，Problem 3 第1条 |
| TS-r10 | Pump will not cycle, or cycles once and stops. | `Check valve ball severely worn and wedged in seat or manifold.` | `Replace ball and seat. See page 12.` | P6，Problem 3 第2条 |
| TS-r11 | Pump will not cycle, or cycles once and stops. | `Pilot valve worn, damaged, or plugged.` | `Replace pilot valve. See page 13.` | P6，Problem 3 第3条 |
| TS-r12 | Pump will not cycle, or cycles once and stops. | `Air valve gasket damaged.` | `Replace gasket. See page 8.` | P6，Problem 3 第4条 |
| TS-r13 | Pump will not cycle, or cycles once and stops. | `Check valve ball is wedged into seat due to overpressurization.` | `Install pressure relief kit. See Acces- sories, page 29.` | P6，Problem 3 第5条（原表跨行断词 `Acces- sories`） |
| TS-r14 | Pump will not cycle, or cycles once and stops. | `Dispensing valve clogged.` | `Relieve pressure and clear valve.` | P6，Problem 3 第6条 |
| TS-r15 | Pump will not cycle, or cycles once and stops. | `Air tubing is plugged (remote air control models).` | `Clear tube.` | P6，Problem 3 第7条（仅远程气控型号） |
| TS-r16 | Pump operates erratically. | `Clogged suction line.` | `Inspect; clear.` | P6，Problem 4 第1条 |
| TS-r17 | Pump operates erratically. | `Sticky or leaking check valve balls.` | `Clean or replace. See page 12.` | P6，Problem 4 第2条 |
| TS-r18 | Pump operates erratically. | `Diaphragm (and backup) ruptured.` | `Replace. See page 13.` | P6，Problem 4 第3条 |
| TS-r19 | Pump operates erratically. | `Restricted exhaust.` | `Remove restriction.` | P6，Problem 4 第4条 |
| TS-r20 | Pump operates erratically. | `Pilot valves damaged or worn.` | `Replace pilot valves. See page 13.` | P6，Problem 4 第5条 |
| TS-r21 | Pump operates erratically. | `Air valve damaged.` | `Replace air valve. See page 8.` | P6，Problem 4 第6条 |
| TS-r22 | Pump operates erratically. | `Air valve gasket damaged.` | `Replace air valve gasket. See page 8.` | P6，Problem 4 第7条 |
| TS-r23 | Pump operates erratically. | `Air supply erratic.` | `Repair air supply.` | P6，Problem 4 第8条 |
| TS-r24 | Pump operates erratically. | `Exhaust muffler icing.` | `Use drier air supply or use low ice muffler (Graco part 102656).` | P6，Problem 4 第9条 |
| TS-r25 | Air bubbles in fluid. | `Suction line is loose.` | `Tighten.` | P7，Problem 5 第1条 |
| TS-r26 | Air bubbles in fluid. | `Diaphragm (and backup) ruptured.` | `Replace. See page 13.` | P7，Problem 5 第2条 |
| TS-r27 | Air bubbles in fluid. | `Loose manifolds, damaged seats or manifold o-rings.` | `Tighten manifold bolts or replace seats or o-rings. See page 12.` | P7，Problem 5 第3条 |
| TS-r28 | Air bubbles in fluid. | `Diaphragm shaft bolt o-ring dam- aged.` | `Replace o-ring.` | P7，Problem 5 第4条（原表跨行断词 `dam- aged`） |
| TS-r29 | Air bubbles in fluid. | `Pump cavitation.` | `Reduce pump speed or suction lift.` | P7，Problem 5 第5条 |
| TS-r30 | Air bubbles in fluid. | `Loose diaphragm shaft bolt.` | `Tighten.` | P7，Problem 5 第6条 |
| TS-r31 | Exhaust air contains fluid being pumped. | `Diaphragm (and backup) ruptured.` | `Replace. See page 13.` | P7，Problem 6 第1条 |
| TS-r32 | Exhaust air contains fluid being pumped. | `Loose diaphragm shaft bolt.` | `Tighten or replace. See page 13.` | P7，Problem 6 第2条 |
| TS-r33 | Exhaust air contains fluid being pumped. | `Diaphragm shaft bolt o-ring dam- aged.` | `Replace o-ring. See page 13.` | P7，Problem 6 第3条（原表跨行断词 `dam- aged`） |
| TS-r34 | Moisture in exhaust air. | `High inlet air humidity.` | `Use drier air supply.` | P7，Problem 7 第1条 |
| TS-r35 | Pump exhausts excessive air at stall*. | `Worn air valve cup or plate.` | `Replace cup and plate. See page 9.` | P7，Problem 8 第1条 |
| TS-r36 | Pump exhausts excessive air at stall*. | `Damaged air valve gasket.` | `Replace gasket. See page 8.` | P7，Problem 8 第2条 |
| TS-r37 | Pump exhausts excessive air at stall*. | `Damaged pilot valve.` | `Replace pilot valves. See page 13.` | P7，Problem 8 第3条 |
| TS-r38 | Pump exhausts excessive air at stall*. | `Worn shaft seals or bearings.` | `Replace shaft seals or bearings. See page 13.` | P7，Problem 8 第4条 |
| TS-r39 | Pump exhausts excessive air at stall*. | `Air tubing is damaged or loose (remote air control models).` | `Replace tubing or secure connection.` | P7，Problem 8 第5条（仅远程气控型号） |
| TS-r40 | Pump exhausts excessive air at stall*. | `Remote air pressure is higher than pump air pressure (remote air control models).` | `Regulate remote pilot air pressure to be equal to or less than main air.` | P7，Problem 8 第6条（仅远程气控型号） |
| TS-r41 | Pump leaks air externally. | `Air valve or fluid cover screws loose.` | `Tighten.` | P7，Problem 9 第1条 |
| TS-r42 | Pump leaks air externally. | `Diaphragm damaged.` | `Replace diaphragm. See page 13.` | P7，Problem 9 第2条 |
| TS-r43 | Pump leaks air externally. | `Air valve gasket damaged.` | `Replace gasket. See page 8.` | P7，Problem 9 第3条 |
| TS-r44 | Pump leaks air externally. | `Remote air pressure is higher than pump air pressure (remote air control models).` | `Regulate remote pilot air pressure to be equal to or less than main air.` | P7，Problem 9 第4条（仅远程气控型号） |
| TS-r45 | Pump leaks fluid externally from joints. | `Loose manifold screws or fluid cover screws.` | `Tighten manifold screws or fluid cover screws. See page 16.` | P7，Problem 10 第1条 |
| TS-r46 | Pump leaks fluid externally from joints. | `Manifold o-rings worn out.` | `Replace o-rings. See page 12.` | P7，Problem 10 第2条 |
| TS-r47 | Pump leaks fluid externally through manifold or fluid cover. | `Excessive pump speed or inlet starvation.` | `Replace manifold and reduce pump speed or improve pump feed.` | P7，Problem 11 第1条 |

- 脚注（P7 原文）：`* A small amount of air will exhaust during stall if the pump is stopped while in the process of changing over. This is normal. If desired, Valve Upgrade Kit 24K224 can be installed to minimize air exhausting.`（项目译：泵在换向过程中停止/停转时排出少量空气属正常；如需要可安装阀升级套件 24K224 减少排气）。因此 Problem 8 `Pump exhausts excessive air at stall*` 的“停转排气”需结合该脚注判断，不要把少量正常排气当成故障。
- 表后注意：Problem 8 的 `air valve cup or plate`、`shaft seals or bearings` 等属于空气阀/中心体内部维修件，故障表把“停转后排气过多”与这些磨损件关联；B 阶段应把 `See page ...` 作为维修指引，不把拆解本身当首问检查。Problem 3 的 `Dispensing valve clogged` 与 Problem 1 的 `Inlet or outlet valve closed` 中的 dispensing valve/valves 指系统分配阀或进出口阀，不是泵体内部零件；A3 见下。
- Problem 6 的 Cause 与 Solution 是“隔膜（及备用隔膜）破裂/隔膜轴螺栓松动/隔膜轴螺栓 O 形圈损坏”，与 Problem 5 `Air bubbles in fluid` 部分重复（`Diaphragm (and backup) ruptured.`、`Diaphragm shaft bolt o-ring dam- aged.`），但现象不同（流体中有气泡 vs 排气含被泵送流体）；B 阶段按现象保留或建立交叉引用，不悄悄删行。

## 4. 与现有泵类条目的差异、阈值与疑点（A3）

- 与 `dosing-pump`（计量泵/加药泵，如 Grundfos DDA）差异：Husky 1050 是气动双隔膜容积式输送泵，无电机、无计量冲程/隔膜计量腔，靠压缩空气经模块化空气阀驱动两片隔膜往复；故障表围绕气源/空气阀/先导阀、止回球/阀座、隔膜破裂、排气/外漏，而不是计量泵的冲程校准、背压阀、脉冲投加、电机/变频器故障。不套用计量泵的流量/压力阈值与故障表。
- 与 `screw-pump`、`rotary-lobe-pump` 差异：无定子/转子、同步齿轮、机械轴封油室等；故障表中的 `shaft seals or bearings` 是空气阀/中心体内部件（见 Problem 8），不得往螺杆泵/转子泵条目硬套。
- 与 `submersible-sewage-pump`、`end-suction-pump`、`vertical-multistage-pump`、`double-suction-pump` 等差异：无电机、无叶轮蜗壳、无机械密封冲洗、无 NPSH/出口阀关闭运行红线；本线安全门是气源泄压、带压流体、隔膜破裂介质随排气喷出、静电接地、铝件禁氯化烃溶剂。
- **本线可写入 confirm 的阈值/判据（逐字见手册原文，按型号配置核对）**：最大流体工作压力/最大空气进口压力 `125 psi (0.86 MPa, 8.6 bar)`；空气压力工作范围 `20-125 psi (0.14-0.86 MPa, 1.4-8.6 bar)`；每循环排量 `0.17 gal. (0.64 liters)`；最大自由流量 `50 gpm (189 lpm)`；最大泵速 `280 cpm`；最大吸程 `16 ft (4.9 m) dry, 29 ft (8.8 m) wet`；最大固体颗粒 `1/8 in. (3.2 mm)`；推荐连续循环 `93 - 140 cpm`；进气压力/流体压力不得超过 `125 psi`；入口流体压力超过出口工作压力 25% 会降低效率并缩短隔膜寿命；空气软管最小 `3/8 in. (10 mm) ID`、排气软管最小 `3/4 in. (19 mm) ID`、排气口 `3/4 npt(f)` 不得节流；接地线最小 `12 ga.`、接地螺钉不超过 `15 in-lb (1.7 N•m)`、软管总长最大 `500 ft (150 m)`；流体盖/歧管紧固件 `90 in-lb (10.2 N•m)`，空气阀塑料中心体 `55 in-lb (6.2 N•m)`/金属中心体 `80 in-lb (9.0 N•m)`，塑料泵法兰螺栓 `10-15 ft-lb (14-20 N•m)`。不得把上述数值套到其他气动泵或本系列不同材质/配置上。
- **待主审疑点**：
  1. 本线主源采用 Graco 同系列两册官方手册组合：`312877ZAG`（Operation，安装/操作/维护）+ `313435ZAN`（Repair/Parts，完整 Problem-Cause-Solution 故障表与维修）；两册互相引用（`312877ZAG` 的 Related Manuals 指向 `313435`）。若主审要求单一文件 IOM，可裁定是否接受该“同厂同系列成套官方手册”口径；不接受则本轮 A 不降格采用其他品牌英文故障列表。
  2. 故障表共 47 条 Cause 行中，若干原因跨 Problem 重复：`Diaphragm (and backup) ruptured.`（TS-r18/r26/r31）、`Diaphragm shaft bolt o-ring dam- aged.`（TS-r28/r33）、`Air valve gasket damaged.`（TS-r12/r22/r43）、`Air valve damaged.`（TS-r21）、`Loose diaphragm shaft bolt.`（TS-r30/r32）、`Remote air pressure is higher than pump air pressure...`（TS-r40/r44）。B 阶段需裁定按现象分别保留（推荐，因各现象现场入口不同）还是合并共享原因；摘录保留原表 47 行不删。
  3. `TS-r15/r39/r40/r44` 明确只适用于 `remote air control models`（远程气控型号，配置空气阀/监控 `A01D` 等）；B 阶段必须写适用条件，不把远程气控查项列为所有 Husky 1050 标配。
  4. `TS-r8` 仅 1 条 Cause `Worn check valve balls, seats, or o-rings.`，“Pump cycles at stall or fails to hold pressure at stall”没有其他分支；B 阶段不得自行补原因，走 `other` 收口。
  5. `TS-r47` 的 Solution 含 `Replace manifold`（原表处置含换歧管），不自行改写成“只换 O 形圈/只清洗”；`TS-r45/r46` 的 `See page 16` 为维修页指引，B 阶段可保留引用。
  6. 本故障表不含“泵运行但流量低/出口压力低”作为独立 Problem（`Pump cycles but will not prime` 与 `Air bubbles in fluid` 不等同于运行中流量低）；B 阶段只能围绕 11 个 Problem 组织条目，不得从其他品牌气动隔膜泵手册补“流量不足/出口压力低”现象。若现场表现为“泵能运行但流量/压力不足”，先按 `Pump cycles at stall or fails to hold pressure at stall`（TS-r8）和本表可观察检查项核对，未覆盖时走 unknown/other。
  7. 本手册（313435ZAN）未列 DataTrak/Pulse Count 专用报警代码；这些选配的诊断归 DataTrak 手册 `313840`，不纳入本轮 A2，也不得把 DataTrak 报警当所有型号通用。
  8. ATEX 认证与温度等级见 `313435ZAN` P5 / `312877ZAG` P5、P27：ATEX 温度等级取决于泵送流体温度与泵内接液材质；本线不扩展为防爆专项，只按手册原文作为安全门备注，不自行给非 ATEX 配置套 ATEX 温度等级。

## 5. quote 自检

- 47 条 Cause 与 47 条 Solution 均为 `313435ZAN` 第 6–7 页 `Troubleshooting` 原表英文；`Problem` 标题同页原文；带 `*` 的脚注照录；`Acces- sories`、`dam- aged` 为原 PDF 跨行断词，保留原样（去空白后与 PDF 页文本比对）。
- 安全警示、安装/操作/维护、技术参数引用自 `312877ZAG` P5–P19、P26–P27 与 `313435ZAN` P5、P8；逐字比对由主审 B 阶段执行。
