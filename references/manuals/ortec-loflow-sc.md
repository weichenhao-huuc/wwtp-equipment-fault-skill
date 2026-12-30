# OR-TEC LOFLO Screw Screen 操作、培训与维护手册摘录

- 文档：`Operation, Training and Maintenance Manual — OR-TEC LOFLO SCREW SCREEN`
- 原厂/品牌：OR-TEC, Inc.（14500 Industrial Ave South, Maple Heights, Ohio 44137 USA；or-tec.com）
- 文档信息：封面 `PJT# CL16-004`、`LOFLO2`、`JOB: #2546`、`DATE: 08.2016`；正文页脚 `Operation and Maintenance Manual Page 1 of 26` 至 `Page 26 of 26`，共 26 页，英文。
- 主源 PDF URL：https://static1.squarespace.com/static/589b64809de4bb9f7e42158f/t/5954132ed2b857cd65a35441/1498682244341/SC-0200.pdf
- 官方产品资料背景（仅交叉识别，不写入故障 quote）：https://www.or-tec.com/downloads/literature/Or-Tec_Lo-Flo_Screen.pdf （LO-FLO SCREEN / SELF CLEANING SCREW SCREEN；OLS Lo-Flo，最大 185 gpm，穿孔 2–6 mm）；https://or-tec.com （Lo-Flo Screen 产品列名）。
- 摘录日期：2026-12-30
- 来源性质：原厂完整《Operation, Training and Maintenance Manual》PDF，托管于 Squarespace 静态 CDN（static1.squarespace.com；域名不是 or-tec.com，但文档为 OR-TEC 原厂手册而非产品样本/报价单/第三方摘要）。建议主审在 provenance 中按 `third_party_copy` 或 `official_pdf` 口径复核登记。
- 说明：本文件只摘录项目引用的条文与故障排查章节，非全文。quote 一律取英文原文；中文为项目翻译，不是官方中文版。validate.py 校验的 quote 以本文件英文原文为准。
- 覆盖边界：只收 OR-TEC LOFLO Screw Screen（手册项目号 LOFLO2；官方产品页称 OLS Lo-Flo）。手册未列完整型号/规格表，过滤网（wedgewire 或 perforated）按客户规格，总长/出料高度/总宽按客户规格，具体尺寸/处理量/重量见项目 submittal 或铭牌；不覆盖 HUBER、江苏如克、南京兰江、杜安等其他品牌或转鼓格栅、网板式细格栅、回转/阶梯格栅、独立栅渣压榨机、螺旋输送机。
- 手册关键参数/边界：电机 240–480VAC 内部可选（出厂按 480VAC 接线及测试）；过滤网按客户规格；螺旋轴式（shafted）；标准螺旋 6" 直径、4" 右旋螺距；刷式清网（焊接或螺栓固定）；减速机 Nord 直角斜蜗杆；装机功率 0.33 hp；螺旋转速 17 rpm。手册未给处理量、筛缝/穿孔尺寸表、完整电机电流、振动烈度、轴承温度、绝缘电阻等阈值，不推算。

## 1. 产品识别、结构与关键参数

- 1.3 铭牌：`The machine is supplied with metallic plate as per the following:` / `On the plate there are the following details:` / `1) Name and address of the Manufacturer` / `2) Model of the machine;` / `3) Serial number;` / `4) Year of manufacturing`。
- 4.1 用途与组成：`This machine is designed to remove solids from waste water and should be used for no other purpose.`
- 4.1 组成：`The machine is comprised of several sections:` / `A perforated or wedgewire screen (depending on the customer's specifications)` / `A shafted screw (auger) that runs the length of the machine` / `Brushes attached to the screw in the perforated screen section` / `The discharge chute` / `Electric motor and gearbox that turns the screw and brush assembly`；原文说明 `There are no intermediate bearings located inside the machine thereby eliminating any obstacles that may increase the chance for blockage.`
- 4.2 原理：`The perforated section filters solids from the incoming wastestream. As these solids accumulate and impede flow, the motor energizes either manually or by remote means causing the screw to turn. As the screw turns, the brushes attached to the screw in the perforated section clear the accumulated solids from the perforations. These solids are then ferried up the length of the screw to the discharge chute where they exit the machine and are collected in either a hopper or bagging system.`
- 4.3 控制：`The machine can be controlled manually or by either a timer, a float switch, pressure switch, or controller device elsewhere in the plant, depending on the customer's needs.` / `Because the machine may started automatically, all safety precautions must be followed to prevent injury.`
- 4.4 可接受运行边界：`Function of the unit equipment can be disrupted if:` / `Solid waste causes chemical reactions` / `Inlet is overloaded` / `Impassible debris is introduced into the inlet (pieces of wood, plastic bags, etc.)`。
- 4.5.1 结构参数原文：`FILTRATION MESH: In accordance with customer specification (wedgewire or perforated)`；`SCREW TYPE: Shafted`；`SPIRAL TYPE: 6" dia, 4" right handed pitch, Standard`；`SCREEN CLEANING SYSTEM: Brushes (either welded or bolted on)`；`TOTAL LENGTH: Varies/ dependent on customer specifications`；`HEIGHT OF DISCHARGE: Varies/ dependent on customer specifications`；`TOTAL WIDTH: Varies/ dependent on customer specifications`；`GEARBOX TYPE: Nord, right angle, helical worm gear`；`POWER INSTALLED: 0.33 hp`；`SCREW ROTATION SPEED: 17 rpm`。
- 4.5.2 尺寸/重量：`Dimensions for the Or-Tec LOFLO Screw Screen will vary according to the customer's specifications and application. For the weight of the machine, please check the weight indicated in the submittal or shipping documents.`

## 2. 安全、维护与关键边界原文

- 3.1 警告：`Never put hands, objects etc. inside the solids outlet. A notice must be placed near the outlet to inform operating personnel.`
- 3.1 警告：`Do not operate the LOFLO Screw Screen without its manufacturer's installed perforated screen section. Should debris become lodged in the inlet piping, NEVER reach your hand inside in an effort to clear the debris. This machine may start automatically and failure to heed this warning may result in serious injury or even death. In the event debris becomes lodged in the inlet, secure power to the machine following applicable Lockout/Tagout (LO/TO) procedures before accessing the inlet section.`
- 3.2 安全使用：`Disconnect electric power prior to performing any maintenance.`；`To avoid accidental startup of the equipment during inspection, cleaning and maintenance, turn and lock the main power switch to the OFF position and engage the E-Stop on the control panel.`；`In case of anomaly, stop the unit immediately, especially if there is an increased risk of injury or damage to crucial plant operations which may result in a compromised safety environment.`
- 3.3 安全装置：`This unit is not equipped with safety devices that de-energize the unit in the event of an emergency, therefore it is recommended that an emergency stop switch be located in the immediate vicinity. Every unit must be provided, by the installer, with an emergency stop button (red color) to stop the unit. Pushing this button should immediately stop the equipment.`
- 5 启动检查：`Before proceeding with start up of the equipment, please check that any items that could cause blockage are removed.`；`During first startup, check to make sure there is no fault in the equipment, e.g., vibrations, high noise level, incorrect rotation direction, etc.`
- 6.1 维护前安全：`Before performing any maintenance, please switch off and lock out electric power.`
- 6.2 首次检查：`CHECKS TO DO AFTER FIRST 10 WORKING HOURS`：`Check bolts and screws`；`Electric motor and gearbox: Check for vibration and noise level`；`Check discharge at chute`。
- 6.2 周期检查：`Cleaning brushes/Thorough inspection` 频率 `As needed/Yearly`；`Screen efficiency` 频率 `As needed`；`Motor/Gearbox` 频率 `As needed (sealed unit, good for 10k hrs)`。
- 7.1 易损/备件：`Brushes`、`Motor/Geardrive`、`Flight (screw)`；`Only original spare parts should be used.`（6.1 WARNING）。
- 安全门：条目施工时应按 CJJ 60-2011 3.2.2/3.2.4/3.2.5 设置安全门；手册自身安全原文不得弱化。

## 3. 第 9 章 TROUBLESHOOTING（手册页 23–24；PDF 第 23–24 页）

### 3.1 原文第 9 章问题栏（6 个现象，逐字）

- `MACHINE DOESN’T START AND ELECTRIC MOTOR DOESN’T WORK`
- `VIBRATIONS WITH MACHINE EMPTY`
- `HIGH ELECTRIC POWER USE WITH MACHINE EMPTY`
- `VIBRATIONS DURING OPERATION`
- `MACHINE IS RUNNING, BUT THE ELECTRIC MOTOR TURNS OFF RAPIDLY`
- `SOLIDS ARE NOT BEING REMOVED FROM WASTE STREAM AND THE SCREW CONVEYOR RUNS CONTINUOUSLY`

### 3.2 原文第 9 章 Cause / Solutions 栏原始块（逐字，保持 PDF 文本层顺序）

```text
Cause Solutions
There is no electric power. Switch on electric power.
Wrong electric connections. Correct the electric connections.
The electric motor is incorrectly installed. Install it correctly
Very low voltage, very high frequency. Check wiring, HZ (if VFD used)
Overload - screw conveyor blocked. Check the reason of the blockage and start the screw again.
A foreign object is blocking the screw. Remove the foreign object. Reverse screw rotation direction
incorrectly compromising the correct Screw conveyor components may aligned
axis of the machine.
Check the bolts connecting the flanges.
Gearmotor may be damaged. Check that electric motor is connected.
Voltage and phases must be as per electric motor manufacturer label.
Screw conveyor rotation direction is wrong Invert electric motor poles.
Brushes are worn and are not efficient. Replace brushes
Screen clogged. Clean screen.
Excessive solid waste Check the Solids Conc. at the inlet of the plant.
Very high flow rate. Reduce the flow rate.
High level after the screen. Look for blockage down stream
Filtration mesh is not correct size and/or type
for handling waste
Replace the screen if necessary.
```

### 3.3 逐行原因/处置清单（cause_key = 9-r1–9-r16；原文无印刷行号，按第 9 章 Cause/Solutions 栏自上而下编号）

- `9-r1`：`There is no electric power.` → `Switch on electric power.`（无电源 → 接通电源）
- `9-r2`：`Wrong electric connections.` → `Correct the electric connections.`（电气接线错误 → 纠正电气接线）
- `9-r3`：`The electric motor is incorrectly installed.` → `Install it correctly`（电机安装不正确 → 正确安装）
- `9-r4`：`Very low voltage, very high frequency.` → `Check wiring, HZ (if VFD used)`（电压过低、频率过高 → 检查接线、频率（若使用变频器））
- `9-r5`：`Overload - screw conveyor blocked.` → `Check the reason of the blockage and start the screw again.`（过载——螺旋输送机堵塞 → 检查堵塞原因后重新启动螺旋）
- `9-r6`：`A foreign object is blocking the screw.` → `Remove the foreign object. Reverse screw rotation direction`（异物卡住螺旋 → 清除异物，反转螺旋方向）
- `9-r7`：`incorrectly compromising the correct Screw conveyor components may aligned axis of the machine.` → `Check the bolts connecting the flanges.`（PDF 文本层语序错位，疑指螺旋输送机部件对中不良、破坏设备轴线 → 检查法兰连接螺栓；原文 quote 按 PDF 原样保留，不擅改；该英文为受损句，不得当作通顺原句引用）
- `9-r8`：`Gearmotor may be damaged.` → `Check that electric motor is connected.`（减速电机可能损坏 → 检查电机是否已连接；原文原因与处置如此对应，疑为排版错位）
- `9-r9`：`Voltage and phases must be as per electric motor manufacturer label.`（电压与相数/相位须符合电机厂家铭牌；原文未单列对策句，疑为相邻行处置/检查要求）
- `9-r10`：`Screw conveyor rotation direction is wrong` → `Invert electric motor poles.`（螺旋输送机旋向错误 → 调换电机相序/极相）
- `9-r11`：`Brushes are worn and are not efficient.` → `Replace brushes`（刷子磨损、效率不足 → 更换刷子）
- `9-r12`：`Screen clogged.` → `Clean screen.`（筛网堵塞 → 清理筛网）
- `9-r13`：`Excessive solid waste` → `Check the Solids Conc. at the inlet of the plant.`（固体废物过多 → 检查厂进水端固体浓度）
- `9-r14`：`Very high flow rate.` → `Reduce the flow rate.`（流量过高 → 降低流量）
- `9-r15`：`High level after the screen.` → `Look for blockage down stream`（格栅后水位高 → 查找下游堵塞）
- `9-r16`：`Filtration mesh is not correct size and/or type for handling waste` → `Replace the screen if necessary.`（过滤网尺寸/类型不适合处理该废物 → 必要时更换筛网）

### 3.4 第 9 章排版与使用疑点（供主审/B 施工复核）

- 第 9 章原文表未加印刷行号，PDF 文本层将左栏 6 个现象名与右栏 Cause/Solutions 连续抽取，未保留合并单元格的逐行对应；`9-r7`、`9-r8`、`9-r9` 存在明显跨列/跨行语序错位（如 `incorrectly compromising the correct`、`Voltage and phases ...` 与 `Gearmotor ...` 的归属）。本摘录保留原文顺序，不擅自把某一原因强行归到某一现象；主审/B 建 6 条现象条目时须按 PDF 版面或人工复核后确认 `9-rN` 到条目的归属，且在条目 `note` 中注明该表排版噪声。
- 第 9 章共 6 个现象名、16 条原因/处置行（9-r1–9-r16），无漏行；未加入附件 10.2 NORD 齿轮箱/电机手册中的通用故障表（属部件厂商附件，不是 OR-TEC LOFLO Screw Screen 主表；若主审需要，应另按附件 `10.2` 边界处理，不混入本节行号）。
- 手册未给出振动烈度、轴承温度、绝缘电阻动作值、筛缝/穿孔尺寸、处理量、电机额定电流或保护整定值；不得用产品样本 185 gpm/2–6 mm 等做型号级阈值。安全门/检修步骤只用原文，不补写。