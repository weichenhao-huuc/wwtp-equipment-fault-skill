# CleanTeQ Caswell St SPS 生物除臭成套装置 O&M 手册摘录（O&M Manual-1676-220210）

- 文档：Queensland Urban Utilities（QUU）《SP011 Caswell Street East Brisbane SPS Biological Odour Control Facility OM Manual》，封面另标 `Operations & Maintenance Manual`、`O&M Manual-1676-220210`、`Project Number 1676`；内页 `Document: O&M Manual , Caswell St Biofilter`、`Responsible Person: Bashar Abuusba`、`Date: April 2010`。
- 编制/品牌：封面与页眉署 **CleanTeQ**（`CleanTeQ Smart Environmental Solutions`，环保工程公司；旧版 logo 亦可读为 CleanTell 的 OCR 误识）；手册正文、设备规格与故障表均为 CleanTeQ 编制，设备规格栏列 `CleanTeQ`、`6.2 m3 Biofilter`、`1.4 m3 Biofilter`。
- 文档号/版本/日期：`O&M Manual-1676-220210`（项目号 1676）；内页日期 `April 2010`；无独立版次号。公用事业受控标识 `Q-Pulse Id TMS1121`、`Active 10/12/2014`；PDF 页脚 `Page 1 of 338`–`Page 338 of 338`。
- 页数：PDF 共 338 页；其中 PDF 第 1–33 页为 CleanTeQ 完整 O&M 手册（cover + i–iii 前言/目录 + 正文印刷页 1–29），其余 PDF 第 34–338 页为设备数据表、图纸、PLC 代码等附录。
- 语言：英文。
- 原文链接：https://device.report/m/f9200b1a2d5ea3f02767f43d6b2b970c442e6b7f7c2a3e1b22384a286045c9d5.pdf
- 抓取/摘录日期：2026-12-30。
- 来源性质：**third_party_copy**。文档本体是 QUU 公开受控技术手册（Q-Pulse Id TMS1121，Active 10/12/2014），正文为 CleanTeQ 2010 年 4 月编制；实际获得途径为 `device.report` 第三方 PDF 镜像页（Cloudflare 浏览器验证后可下载 18,362,676 bytes、338 页 PDF，封面/页眉/页脚与 QUU 受控页一致）。搜索引擎索引另出现原 QUU 媒体库路径片段，但本轮未直接取得 `urbanutilities.com.au` 直链，故不将来源登记为 QUU 官网直链。
- 说明：本文件仅摘录项目引用条文、结构参数、操作维护与第 4 章故障表，非全文；英文原文逐字照录，中文为项目翻译，不是官方中文版。`validate.py` 校验以本文件英文原文为准。原文拼写/大小写/标点保持原样；不把附录中其他厂家数据表内容并入本手册正文。
- 覆盖边界：只覆盖 Caswell St 污水泵站生物除臭成套装置（CleanTeQ 6.2 m³ 生物滤池 + 1.4 m³ 活性炭抛光罐，KI 浸渍活性炭 CleanCarb 4-KI，Project 1676）。不覆盖 CleanTeQ 其他项目或产品型号，不覆盖独立活性炭吸附器、化学洗涤塔、离子/光催化/植物液除臭、其他品牌生物滤池或生物滴滤塔；不并入鼓风机、水泵、加药装置、搅拌器、表面曝气机等独立条目。

## A1 手册卡

| 字段 | 建议值 | 依据/说明 |
|---|---|---|
| 建议 line id | `bio-odor-control-cleanteq-caswell` | 按 `bio-odor-control-<brand/series>`；因手册为单站工程 O&M，建议带 `caswell` 限定，避免被误读为 CleanTeQ 全品牌通用线；最终由主审确认 |
| 建议 brand | CleanTeQ | 封面 logo、页眉 `CleanTeQ Smart Environmental Solutions`、设备规格 `Make: CleanTeQ` |
| 建议 series | Caswell St Biofilter（CleanTeQ 6.2 m3 Biofilter + 1.4 m3 Activated Carbon Housing） | 内页 `O&M Manual , Caswell St Biofilter`；设备规格 `Type: 6.2 m3 Biofilter`、`Type: 1.4 m3 Biofilter`；无独立产品型号代码 |
| 建议设备名称 | 生物除臭成套装置（生物滤池 + 活性炭抛光罐，一体化成套） | 1.4 节 `Odour Control System`；生物段为稻壳/碳酸钙/营养盐生物滤床，后接 KI 浸渍活性炭抛光罐 |
| 覆盖型号/标识 | 项目号 `1676`、文档号 `O&M Manual-1676-220210`；`6.2 m3 Biofilter`、`1.4 m3 Biofilter` | 手册未给系列型号代码；不得自行编造型号。B 阶段 `applies_to.models` 建议按手册实际名称登记 |
| 文档号/版本/日期 | `O&M Manual-1676-220210`；April 2010；受控标识 `Q-Pulse Id TMS1121`、`Active 10/12/2014` | 封面与各页页眉/页脚；无独立 revision 号 |
| 处理对象与工艺 | 污水泵站湿井臭气（H2S 与 VOC）；生物滤池去除大部分 H2S，活性炭罐进一步吸附残余 H2S 与 VOC | 1.4 节 `The fan extracts the air from the wet well...`；1.1 节原理；1.2 节活性炭原理 |
| 覆盖范围 | Caswell St 站成套装置：入口风管、值班风机及隔声罩、旁通风管、玻璃钢生物滤池、玻璃钢活性炭罐、排气筒、控制柜、进出口气体分析仪、检修平台、生物填料、喷淋加湿/循环水组件 | 1.3 节列 10 项；1.5.1–1.5.10 逐项说明 |
| 不覆盖 | 其他 CleanTeQ 项目/型号、独立活性炭吸附、化学洗涤、离子/光催化/植物液除臭、其他品牌生物除臭、独立风机/水泵/喷淋泵/填料/管道/烟囱 | 任务边界；本手册为单站成套 O&M，不外推 |
| 故障章节 | `4. Troubleshooting`，PDF p26–27（印刷页 p22–23） | 三列 `Problem / Possible Cause / Action`，7 组现象、22 条原因 |
| 主要机构与成套组成 | 见下方“结构组成”；核心参数见“主要参数” | 1.5、2.7、3、5 节 |

### 结构组成（原文/原文页码）

- **系统流程**：`The Odour Control System consists of:` PVC 入口风管、值班风机及隔声罩、旁通管、生物滤池玻璃钢罐、活性炭玻璃钢罐、排气筒、控制柜、进出口气体分析仪、检修平台、生物填料（p3，印刷页 3）。
- **生物滤池**：`The fan extracts the air from the wet well and pushes it through the filter media and exits from the tank side.`（p4）；生物滤池为密闭玻璃钢容器，内装 6.2 m³ 生物填料；`A biofilter is simply a layer of organic material, typically a mixture of nutrients, calcium carbonate and rice hulls that supports a population of bacteria.`（p1）；`The base of the BTF consists of storage sump of approximately 200mm depth of liquor. The volume of the liquid in this sump is approx 800 L`（p6）。注意 p6 正文另写 `filled with 6.4 m` 生物填料，与 p16/p27 规格表的 6.2 m³ 不一致，见 A3 疑点，不自行统一。
- **活性炭抛光段**：`The tank is made of a fibreglass material and contains 316 stainless steel mesh located on top of the base grating to prevent the small particulates from falling through.`（p7）；活性炭为 KI 浸渍 `CleanCarb 4-KI` 4 mm 柱状颗粒炭，装填 0.91 m³，床深 0.52 m（p2、p8、p27）。
- **喷淋加湿/循环水**：4 只 PVC 喷嘴，孔径 2.77 mm（p8）；电磁阀 `Process Systems Pty Ltd` 型号 `S35-5-20-8N`，24 V DC（p9、p25）；水流量开关 `GEMS Sensors FS-380P` 24 VDC，低压报警/停机设定 7.8 L/min（p9、p26）；减压阀 `AVFI DMV-755-250`（p27）；转子流量计、过滤器、压差表（Dwyer 0–2000 Pa，2 只，p26）、压力表 0–800 kPa（p27）。
- **风机**：`Aerotech Fans`，`Shrouded Radial Blade`，型号 `HP183`，直联 `Direct/ARR 4`，316 不锈钢，3 kW，1000 m³/h，运行压头 2500 Pa；由 VFD 调速（p24、p27）。
- **控制与仪表**：PLC + VFD 本地控制柜 LCP，带 Main Switch、Manual/Off/Auto、报警灯、VSD 显示、Reset、Run Hour Meter（p10）；进出口 H2S 气体分析仪（入口 0–500 ppm，出口 0–50 ppm，p11；Draeger POLYTRON 7000 方案，p28）；空气流量开关 `IFM SL5101` 24 VDC（p26）。
- **排放/通风**：屋顶排气筒 + 316 不锈钢通风风门，风门在约 50 Pa 差压开启（p21）。

### 主要参数与保护设定（原文/原文页码）

| 项目 | 设计值 | 实际值/备注 | 原文页码 |
|---|---|---|---|
| 处理风量 | 1000 m³/hr | 980 m³/hr | p16 |
| 入口湿度 | 50–90 % | 50–90 % | p16 |
| 入口温度 | 25 °C | 25 °C | p16 |
| 入口 H2S | 2–20 ppm | 2–20 ppm | p16 |
| 风机转速 | 2550 RPM | 3000 RPM | p16 |
| 功率 | 1.3 kW | 1.9 kW | p16 |
| 频率 | 42 Hz | 54 Hz | p16 |
| 填料体积 | 6.2 m³ | 6.2 m³ | p16 |
| 生物床压差 | 365 Pa | 310 Pa | p16 |
| 活性炭床压差 | 62 Pa | 90 Pa | p16 |
| 去除效率 | 99.99 % | 98–100 % | p16 |
| 去除负荷 | 4.9 g/m³·hr | 4.9 g/m³·hr | p16 |
| 喷淋频次/时长 | 1 min / 3 hrs | 1 min / 3 hrs | p16 |
| 喷淋水量 | 5 L/hr | 5 L/hr | p16 |
| 填料寿命 | 设计 3 年 | 取决于平均 H2S；每年由 CleanTeq 人员检查 | p18 |
| 活性炭寿命 | 3 年 | 入口 H2S 超设计或采样点均检出 H2S 时至少 75% 已消耗，考虑更换 | p18 |
| 生物床水分/pH 判据 | pH 6.5–7.5 为良好 | pH 更低说明处理能力开始下降，应考虑更换填料 | p18 |
| 风机/风量保护 | 风机启动后 40 s 才检测风量；风量 <400 m³/hr 持续 40 s 报警停机，6 h 后自动重启；18 h 内连续停机 3 次锁死，需人工处理 | 2.6 节 | p15 |
| 水流量保护 | 喷淋水流量 <7.8 L/min 持续 5 s 报警停机 | 2.6 节；1.4 节写停机 6 h（见 A3 疑点） | p9、p15 |
| 风机过载保护 | 风机过流 >6 Amp 停机 | 2.6 节 | p15 |
| 电磁阀/流量开关保护 | 电磁阀关闭后水流量开关仍接通 10 min 停机，检查电磁阀是否故障 | 2.6 节 | p15 |
| 低水位保护 | 水位开关显示低液位时整套系统停机 | 2.6 节 | p15 |
| 压差表量程 | 0–2000 Pa | 2 只 | p26 |

### 操作、维护与安全原文

- 启动：2.1 节要求确认入口蝶阀 No.1 开、旁通蝶阀 No.3 关、No.6 关、No.2/4/5/7 全开，所有模式开关置 OFF；合主开关等 30 s，确认 VSD 显示 Auto；模式开关置 Auto，风机启动，系统运行（p12）。
- 停机/急停/复位：2.2 节将控制模式开关 1、2、3 从 Auto 转 OFF，断主开关，关入口阀 No.1；2.3 节 `To stop the plant in an emergency, hit the emergency stop located on the control panel. Reset the stop after it is safe to do so to allow restart of the plant as per normal startup procedure.`（p14）；2.4 节复位按钮在控制柜面板，若不能启动检查急停是否已释放（p14）。
- 维护周期/要点：壳体每年中性清洁剂清洗；生物填料每年由 CleanTeq 人员检查；活性炭每年检查；喷嘴每 12 个月拆洗；水流量开关每 6 个月检查；转子流量计每 3 个月拆检；电磁阀每 6 个月手动检查（建议备件）；减压阀每年检查；风机每 6 个月打开检查盖检查清洁；压差仪表引压管/冷凝罐每 3 个月拆下清洁干燥；气体分析仪管路每 3 个月检查、每 6 个月送校；空气流量开关传感头每 6 个月用软毛刷和中性清洗剂清洁；冷凝水过滤器滤网每 3 个月检查；排水管线每 6 个月检查；LCP 每 3 个月检查、每 12 个月电气维护；底座/支架每 6 个月检查（p18–21）。
- 安全原文：
  - > All safety measures are to be taken into account before opening the inspection cover.（p19，3.9 Fan）
  - > All safety measures are to be taken into account before disconnecting the line.（p20，3.14 Drainage Lines）
  - > Only a trained operator is permitted to change the settings, in order to optimise the system.（p4，1.4）
  - > To stop the plant in an emergency, hit the emergency stop located on the control panel.（p14，2.3）
  - 湿井检修：3.17 节要求在湿井内作业时打开并固定三扇湿井门，并开启（不属于除臭系统的）通风风机；生物滤池可继续运行（p21）。该条为溼井作业原文，不替代受限空间许可。
- 项目补充（非原文，供 B 条目安全门）：电气柜/风机/泵检查必须停机、断电、验电、挂牌上锁（LOTO）并由持证电工执行；打开风机检查盖、拆排水管或进入湿井前按受限空间、气体检测、防坠落/临水要求办理许可；喷嘴/水质可能接触污水，按生物/化学防护；不得把本手册当作完整 LOTO/有限空间作业方案。手册未给振动烈度、轴承温度、绝缘电阻、热继电器整定值，不推算。

## A2 故障表逐行清单（第 4 章 Troubleshooting，PDF p26–27）

> 原表三列：`Problem` / `Possible Cause` / `Action`；问题编号 1–7 为原表印刷编号，无行号。本摘录按出现顺序统一编号 `4-r1`–`4-r22`；原表空白 Action 行照实保留为空，不补写。英文原文逐字照录；中文为项目翻译。

### Problem 1：`Pressure across Biofilter is greater than 550 Pa`（PDF p26，共 5 条）

| cause_key | Problem（原文） | Possible Cause（原文） | Action（原文） | 项目译文/备注 |
|---|---|---|---|---|
| 4-r1 | Pressure across Biofilter is greater than 550 Pa | Filter beds are excessively wet | Check moisture, if excessive investigate solenoid valve, operation, or pipe break | 生物滤床过湿；检查湿度，若过量检查电磁阀、运行状态或管道破损 |
| 4-r2 | Pressure across Biofilter is greater than 550 Pa | Bed has been blocked with aerosol or particulate. | Check bed visually | 滤床被气溶胶或颗粒物堵塞；目视检查滤床 |
| 4-r3 | Pressure across Biofilter is greater than 550 Pa | Excessive airflow. | Adjust damper. | 风量过大；调整风门 |
| 4-r4 | Pressure across Biofilter is greater than 550 Pa | Bottom tank below stack is full of water | Check drainage valve. Keep it open | 排气筒下方底罐满水；检查排水阀，保持常开 |
| 4-r5 | Pressure across Biofilter is greater than 550 Pa | Bed has degraded | Replace bed. | 滤床老化/降解；更换滤床填料 |

### Problem 2：`Pressure across Biofilter is less than 200 Pa`（PDF p26，共 3 条）

| cause_key | Problem（原文） | Possible Cause（原文） | Action（原文） | 项目译文/备注 |
|---|---|---|---|---|
| 4-r6 | Pressure across Biofilter is less than 200 Pa | Channelling through the media bed | Check filter media and spread it evenly | 滤床沟流/短路；检查滤料并铺匀 |
| 4-r7 | Pressure across Biofilter is less than 200 Pa | Media completely dry, No spray on filter bed | Check water supply is ON<br>Check strainer is clean<br>Check pressure reducing valve is set up to the required pressure<br>Check spray solenoid<br>Check water flow switch | 填料完全干燥、滤床无喷淋；逐项检查供水、过滤器、减压阀设定压力、喷淋电磁阀、水流量开关（原表 Action 为 5 个分行） |
| 4-r8 | Pressure across Biofilter is less than 200 Pa | Fan is running at low speed | Increase fan speed to the designed level. | 风机低速运行；将风机转速提至设计值 |

### Problem 3：`Pressure Across Carbon is greater than 150 Pa`（PDF p26，共 4 条）

| cause_key | Problem（原文） | Possible Cause（原文） | Action（原文） | 项目译文/备注 |
|---|---|---|---|---|
| 4-r9 | Pressure Across Carbon is greater than 150 Pa | Pressure gauge is faulty | Check the gauges | 压差表故障；检查压差表 |
| 4-r10 | Pressure Across Carbon is greater than 150 Pa | Carbon bed is wet | Check drainage | 活性炭床受潮/积水；检查排水 |
| 4-r11 | Pressure Across Carbon is greater than 150 Pa | Carbon bed is blocked | （原表 Action 栏空白） | 活性炭床堵塞；原表未给处置，不自行补写 |
| 4-r12 | Pressure Across Carbon is greater than 150 Pa | Fan is running higher than design speed. | Adjust fan speed | 风机转速高于设计值；调整风机转速 |

### Problem 4：`Fan is shutdown`（PDF p26–27，共 5 条）

| cause_key | Problem（原文） | Possible Cause（原文） | Action（原文） | 项目译文/备注 |
|---|---|---|---|---|
| 4-r13 | Fan is shutdown | Power failure | Check power supply and circuit breakers/fuses | 电源故障；检查供电及断路器/熔断器（Action 跨 p26→p27） |
| 4-r14 | Fan is shutdown | Airflow switch faulty | Adjust/ replace airflow switch | 空气流量开关故障；调整/更换空气流量开关 |
| 4-r15 | Fan is shutdown | Air flow rate is less than set point | （原表 Action 栏空白） | 风量低于设定值；原表未给处置，不自行补写 |
| 4-r16 | Fan is shutdown | Fan current overload > 6 Amp | Check that the fan and motor bearings are running freely and that the fan is not fouled with particulates and water has pushed in the fan housing.<br>Reset Overload on VFD & system | 风机电流过载 >6 A；检查风机和电机轴承是否运转自如、风机是否被颗粒物污染、水是否进入风机壳；在 VFD 和系统上复位过载 |
| 4-r17 | Fan is shutdown | Water flow rate is less than set point | Check main water supply valve is open and reset the system | 水流量低于设定值；检查主供水阀是否打开并复位系统 |

### Problem 5：`Gas analyser not reading`（PDF p27，共 1 条）

| cause_key | Problem（原文） | Possible Cause（原文） | Action（原文） | 项目译文/备注 |
|---|---|---|---|---|
| 4-r18 | Gas analyser not reading | Power failure, | Check power supply, circuit breakers/fuses. | 气体分析仪无读数；电源故障，检查供电、断路器/熔断器（原文 `Power failure,` 带逗号） |

### Problem 6：`Outlet Gas analyser reading high >1 ppm`（PDF p27，共 3 条）

| cause_key | Problem（原文） | Possible Cause（原文） | Action（原文） | 项目译文/备注 |
|---|---|---|---|---|
| 4-r19 | Outlet Gas analyser reading high >1 ppm | Calibration | Check calibration is up-to-date | 出口气体分析仪读数高 >1 ppm；检查校准是否有效/在有效期内 |
| 4-r20 | Outlet Gas analyser reading high >1 ppm | Carbon tank is bypassed | Check butterfly valves handles are in the right position | 活性炭罐被旁通；检查蝶阀手柄是否在正确位置 |
| 4-r21 | Outlet Gas analyser reading high >1 ppm | Carbon is consumed | Consider replacing carbon | 活性炭耗尽；考虑更换活性炭 |

### Problem 7：`Low pH < 3 in the sump`（PDF p27，共 1 条）

| cause_key | Problem（原文） | Possible Cause（原文） | Action（原文） | 项目译文/备注 |
|---|---|---|---|---|
| 4-r22 | Low pH < 3 in the sump | Calcium carbonate is consumed | Replace the media. | 集水槽 pH <3；碳酸钙耗尽，更换填料 |

### 故障条目拆分口径（供 B）

- Pressure across Biofilter is greater than 550 Pa：4-r1–4-r5 → 1 条条目 / 5 原因
- Pressure across Biofilter is less than 200 Pa：4-r6–4-r8 → 1 条条目 / 3 原因
- Pressure Across Carbon is greater than 150 Pa：4-r9–4-r12 → 1 条条目 / 4 原因
- Fan is shutdown：4-r13–4-r17 → 1 条条目 / 5 原因
- Gas analyser not reading：4-r18 → 1 条条目 / 1 原因
- Outlet Gas analyser reading high >1 ppm：4-r19–4-r21 → 1 条条目 / 3 原因
- Low pH < 3 in the sump：4-r22 → 1 条条目 / 1 原因
- 合计 7 个现象条目、22 条原因；`cause_key` 保留 `4-r1`–`4-r22`，跨问题不合并（如 r13 与 r18 均为 Power failure，但所属现象不同，分别保留）。

### Action 原文逐行（供 B 引 quote）

> Check moisture, if excessive investigate solenoid valve, operation, or pipe break

> Check bed visually

> Adjust damper.

> Check drainage valve. Keep it open

> Replace bed.

> Check filter media and spread it evenly

> Check water supply is ON

> Check strainer is clean

> Check pressure reducing valve is set up to the required pressure

> Check spray solenoid

> Check water flow switch

> Increase fan speed to the designed level.

> Check the gauges

> Check drainage

> Adjust fan speed

> Check power supply and circuit breakers/fuses

> Adjust/ replace airflow switch

> Check that the fan and motor bearings are running freely and that the fan is not fouled with particulates and water has pushed in the fan housing.

> Reset Overload on VFD & system

> Check main water supply valve is open and reset the system

> Check power supply, circuit breakers/fuses.

> Check calibration is up-to-date

> Check butterfly valves handles are in the right position

> Consider replacing carbon

> Replace the media.

## A3 与现有条目的差异、阈值、传感器、疑点

- **与现有 `blower-aeration`（离心/罗茨鼓风机、表面曝气机、微孔曝气器）**：本 line 是完整的生物除臭成套装置（生物滤床 + 喷淋加湿/循环水 + 风机 + 活性炭抛光 + PLC/仪表），不是独立鼓风机/表面曝气机/曝气器。故障表中风机相关行（4-r8、4-r12、4-r13–4-r17）应只按本手册的整机联锁与 CleanTeQ 现场配置解释，不得套用 Cincinnati 4D、ZTURBO B、Aqua-Jet 或罗茨鼓风机的轴承/皮带/叶轮/振动/温度阈值。
- **与现有 `dosing-mixing`、`dosing-disinfection`、`pump`**：本 line 不并入加药装置、搅拌器、UV 消毒或独立泵类条目；喷淋水流量开关、电磁阀、减压阀和喷嘴是生物滤池湿度控制的一部分，故障原因与处置不得套用加药泵/计量泵或 UV 报警表。
- **与现有 `fiber-disc-filter`、格栅/螺旋输送机/压榨机等**：本 line 属 `odor-control` 大类（待主审新建），与固液分离/输送设备无关，不共用条目。
- **本手册特有阈值/传感器**：
  - 生物床压差高 `>550 Pa`、低 `<200 Pa`；活性炭床压差高 `>150 Pa`；出口 H2S `>1 ppm`；集水槽 `pH <3`。
  - PLC：风机启动后 40 s 才检测风量；风量 <400 m³/hr 持续 40 s 报警停机，6 h 后自动重启；18 h 内连续停机 3 次锁死；水流量 <7.8 L/min 持续 5 s 报警停机；风机电流 >6 A 停机；电磁阀关闭后水流量开关仍接通 10 min 停机；低水位停机。
  - 仪表/部件：进出口 H2S 分析仪（0–500 ppm / 0–50 ppm，0.5 L/min 样气）、Dwyer 0–2000 Pa 压差表、IFM SL5101 空气流量开关、GEMS FS-380P 水流量开关、4 只 PVC 2.77 mm 喷嘴、AVFI DMV-755-250 减压阀、Process Systems S35-5-20-8N 电磁阀。
  - 这些阈值仅适用于本手册的 Caswell St 配置，不得推广到其他品牌/型号/项目；未给振动、轴承温度、绝缘、热继电器整定值，不编造。
- **疑点/需主审裁定**：
  1. **单站工程 O&M 是否可作为新类型首线主源**：手册是 QUU 受控 O&M 中的 CleanTeQ 完整 33 页手册（含 CleanTeQ logo/责任人和完整故障表），不是 CleanTeQ 官网通用产品样本；来源为 `device.report` 镜像、QUU 受控页（TMS1121，Active 10/12/2014）。参照 `huber-stepscreen`（同 Q-Pulse 受控技术手册、device.report 镜像、third_party_copy）先例，建议接受为 `bio-odor-control-cleanteq-caswell` 首线，但须主审确认并如实登记 `third_party_copy`。
  2. **成套含活性炭抛光段**：本装置为“生物滤池 + 活性炭抛光罐”一体化成套，故障表包含活性炭段行（4-r9–r12 压差高、4-r20–r21 出口 H2S 高/炭耗）。任务边界禁止并入“独立活性炭吸附”设备，但此处活性炭罐是 CleanTeQ 生物除臭成套的集成抛光段；建议 A+C 将 4-r9–r12、4-r20–r21 作为本成套装置的集成段保留并标注，请主审裁定是否全部入线或仅生物段入线。本摘录未混入化学洗涤、离子/光催化或独立活性炭设备条目。
  3. **参数前后不一致**：p6 正文 `filled with 6.4 m of Biofilter Media` 与 p16/p27 规格表 6.2 m³ 不一致；p9 水流量低写“system will shut down”、p4/p15 写 6 h 后自动重启/5 s 延时；本摘录照录两处，不自行合并；B 条目引用时以故障表与 2.6 节原文并列标注出处。
  4. **故障表空白 Action**：4-r11 `Carbon bed is blocked`、4-r15 `Air flow rate is less than set point` 原表 Action 栏为空；B 不得自行补写处置，可在 `fix` 写“原表未给处置，联系厂家/按 2.6 节检查”。
  5. **安全门缺口**：手册无 LOTO、有限空间、气体检测、防坠落、电气整定等完整安全门；B 须按项目安全规范补项目安全门，并保留 3.9/3.14 原文“All safety measures...”与 2.3 急停原文，不把原文弱化。
  6. **PDF 镜像元数据标题异常**：`device.report` 页面/PDF 元数据标题出现 `Magnehelic® Differential Pressure Gages`（与本文件无关的旧标题），但 PDF 正文首页与 338 页页眉/页脚均为 `SP011 Caswell Street East Brisbane SPS Biological Odour Control Facility OM Manual`，文档内容与 QUU TMS1121 一致；已按正文内容核对，不采信错误元数据标题。

## A4 改动文件

- 新增 `references/manuals/bio-odor-control-cleanteq-caswell.md`
- 未修改 `references/catalog.yaml`、`references/faults/`、`references/cases/`、`references/provenance.yaml`、tests、README.md、SKILL.md、docs（按任务边界，交由主审/B 集成）。
- 共享施工单：`C:\Users\31315\Doubao\chats\2026-12-24\new-chat-3\子agent交接\共享施工单-内容扩充146-生物除臭设备.md`（仅填 A 区；C 区待 C 岗检索后填）。