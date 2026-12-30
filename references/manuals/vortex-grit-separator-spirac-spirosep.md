# SPIRAC SPIROSEP® Grit Vortex 安装、操作与维护手册摘录（英文原版）

- 文档：`Installation, Operation & Maintenance Manual For SPIROSEP® Grit Vortex`（封面型号声明 `VGXX-ALU` / `VGXX-PLU` / `VGXX-PU`，`Vortex Grit Trap`）
- 原厂/品牌：SPIRAC（SPIRAC Engineering；SPIRAC AB；SPIRAC Pty Ltd；手册前言载明在澳大利亚和瑞典制造）
- 文档信息：版本 `v.2.1`；日期 `04/2024`；英文；PDF 共 19 页（封面 1 页 + 印刷页 Page 1 of 18 至 Page 18 of 18）；文档号/图号栏为空白（`Document No.`、`Drawing No.` 未填）；无独立 PDF 元数据标题。
- 官方页面：https://www.spirac.de/product-type/sandabscheidung
- 官方 PDF 直链：https://www.spirac.de/sites/default/files/field_product_pdf/SPIROSEP_IOM_QR.pdf
- 摘录日期：2026-12-30
- 来源性质：SPIRAC 官方域名 spirac.de 公开下载的原厂完整英文 IOM PDF（`official_pdf`）；2026-12-30 复核 HTTP 200、`application/pdf`、687,296 B、`Last-Modified: Fri, 03 May 2024 10:29:20 GMT`。
- 说明：本文件只摘录项目引用的封面、第 1–6 章及第 18 页数据表页，非全文；quote 一律取本文件英文原文，`validate.py` 校验 quote 以本文件原文去空白后子串匹配。故障表位于第 5.2 节 Installation troubleshooting chart（印刷页 12–13，PDF p13–14），为 7 类问题现象、22 条原因/处置的三列表格；本线按原表逐行照录并编号 `5.2-r1`–`5.2-r22`，不改写原因表述、不合并/拆分原表行。
- 覆盖边界：只收 **SPIROSEP® Grit Vortex（机械旋流/涡流沉砂器）** 本体及手册所列整机组成：主沉砂罐/筒体（main tank）、导流筒（draft tube）、桨叶/叶轮总成（paddle/impellor assembly）、沉砂斗（sump）、泵吸入口（pump suction）、扰动点（agitation point）、导流罩（shroud）、驱动头（drive head，含电机、齿轮箱、同步带/带轮、回转支承轴承）、顶部检修平台与走道/护栏、进出水口箱（effluent inlet/outlet box）等。**不并入**后续砂水分离器/洗砂器（手册中由客户另供的 grit classifier）、独立提砂泵（手册仅留 pump suction 接口，出口管路/泵由客户另供）、罗茨风机/气提/曝气系统、独立工艺管线与阀门、土建沉砂池/基础（by others）、电气控制柜/配电/电缆/控制元件（手册 1.1 明确 general contractor 提供开关/保护设备，电气设备由购买方采购并由持证电工连接）、PLC/控制软件或加药装置；不把砂水分离器、格栅、输送机、刮泥机、泵类或其他品牌/型号的故障原因、阈值、参数套到本线。
- 型号与参数边界：欧盟符合性声明与 EAC 声明列型号 `VGXX-ALU`、`VGXX-PLU`、`VGXX-PU`（类别 `Vortex Grit Trap`、类型 `Vortex Unit Type`）；手册 1.1 原文明确 `every SPIROSEP® is custom-built to give maximum efficiency for the specified material being settled`，具体尺寸、流量、容积、重量、电机/减速机、材质、防护/防爆等级见随机 Specification Sheet / Appendix（第 18 页仅为填写示例，不是通用参数，其中出现的 SEW DRS71S4 电机、R47 减速机、IP56、Ex’e’、415/50/3 等只属该示例/项目数据表，不得当作所有 VGXX 机型的通用值）。手册未给出产品系列的尺寸、处理能力、转速、功率、重量或沉砂效率数值表；本摘录不补造这些数值。
- 主源选择理由：SPIRAC 官网公开的 SPIROSEP® Grit Vortex 原厂完整 IOM（19 页、v2.1 04/2024），含安装、调试、操作、润滑/皮带更换/维护周期、完整三列故障排查表（7 类现象、22 条原因/处置）、安全须知和备件清单，可逐行核对；比先检索到的 Smith & Loveless PISTA 宣传/产品目录（仅安装概况，无完整故障原因/处置表）更符合完整 IOM 与逐行故障表门槛；同轮不取其他品牌手册拼版。

## 1. 用途、原理与成套组成（印刷页 2–4、14，PDF p3–5、15）

- 用途原文（1.1，印刷页 2）：`All SPIROSEP® Grit Vortex Units are built to settle domestic sewage grit particles in the bottom of the grit chamber. Most organic particles are kept in suspension by the action of the paddles and pass through the grit chamber. However, every SPIROSEP® is custom-built to give maximum efficiency for the specified material being settled. It is not acceptable to settle any product other than that noted in the Specification Sheets.`
- 适用范围边界原文（1.1）：`Only trained or instructed staff with clearly defined responsibilities for the operation, set up, maintenance or repair on the SPIROSEP® should be used.`
- 定制/图纸边界原文（1.3，印刷页 3）：`The SPIROSEP® parts can vary in appearance due to the fact that all SPIROSEP® units are custom built.`；`Drawings of each particular SPIROSEP® can be found in Appendix ‘General Arrangement Drawings’.`
- 图 1.3a 主要部件标注（1.3，印刷页 3；原文图内全大写）：`MAIN TANK`、`DRAFT TUBE`、`PADDLE ASSY`、`SUMP`、`PUMP SUCTION`、`AGITATION POINT`、`SHROUD`、`DRIVE HEAD`、`EFFLUENT OUTLET BOX`、`EFFLUENT INLET BOX`、`ACCESS PLATFORM AND HANDRAIL`。
- 进水/水力原理原文（1.3，印刷页 3）：`Effluent is directed into the main tank via an Effluent Inlet Box at a tangent to the main tank. This tangential entry gives a rotational movement to the fluid and promotes better settling of the heavier grit particles to the sump. The lighter material will tend to float towards the top of the chamber and be discharged via the Effluent Outlet Box for further downstream processing.`
- 驱动与桨叶原理原文（1.3，印刷页 3）：`The Vortex drive head rotates the paddle assembly via the draft tube. The paddle assembly sits within a stainless steel shroud and promotes an upward movement of lighter particulate matter and at the same time draws the grit through a small annulus around the base of the shroud into the sump.`
- 提砂接口与扰动水原文（1.3，印刷页 3）：`A pump suction point on the outside of the sump allows a grit/slurry mixture to be withdrawn and pumped to a grit classifier for further settling. There is also a small pipe fitting on the sump wall allowing clean water to be injected into the sump providing agitation to the grit helping in the removal of organics etc.`
- 检修平台原文（1.3，印刷页 3）：`An access platform and handrail around the top of the main tank allow maintenance to be carried out on the drive head assembly.`
- 驱动头部件（第 15 页 Figure 8-1 部件表）：列有 `Electric Motor`（14）、`Gearbox`（15）、`Timing Belt`（20）、`Large Timing Pulley`（6）、`Small Timing Pulley`（17）、`Slew Ring Bearing & Lubrication Canister`（4）、`Drive Tube`（8）、`Support Column`（10）等；不把外供提砂泵、砂水分离器、鼓风机、控制柜列为随机整机部件。
- 电气供货边界原文（2.2，印刷页 5）：`SPIROSEP® component manufacturers generally do not provide electrical equipment to control the SPIROSEP®. In selecting electrical control equipment to be used with any SPIROSEP® installation, the purchaser must use equipment conforming to the local electrical regulations.`；同段列可选 `Overload Protection`、`No-Speed Protection`、`Safety shut off switch with power lock-out provision at SPIROSEP® drive`、`Emergency stop switches`、`Signal devices`、`Special enclosures for motors and controls for hazardous atmospheric conditions`，本线不把这些外购控制/配电设备当作本机故障条目。
- 润滑/维护边界原文（4.2，印刷页 8）：`Please refer to the Appendix ‘Lubrication Check Sheets’ for Grease and Oil types for your particular unit.`；第 18 页 Lubricant Check Sheet 列 `Gearbox`/`BP Energol GR-XP 220 (or equivalent)`/`6 - 12 months`，`Slew Bearing`/`12 month grease canister, Multi Purpose Extreme Pressure`/`Every 6 months`，`Oil Volume` 和齿轮箱油容量以随机 `Conveyor Specification Sheet` 为准。
- 型号与参数边界：EU 符合性声明（1.4，印刷页 4）列 `Vortex Grit Trap`、`Model: VGXX-ALU / VGXX-PLU / VGXX-PU`；手册 1.1 明确每台按指定物料定制，具体尺寸、流量、容积、重量、电机/减速机、材质、防护/防爆等级见随机 Specification Sheet / Appendix。第 18 页 `VORTEX UNIT DATA SHEET` 是未填项目/铭牌栏的示例模板（可见 SEW DRS71S4 电机、R47 减速机、415/50/3、IP56 Ex’e’、40 rpm、34.73:1、0.7 L、316SS 管/叶轮、`Tank Material Cast Concrete (By Others)` 等示例项），不是所有 VGXX 机型的通用参数，不得套用到每一台设备；手册未给系列尺寸/处理能力/转速/功率/重量或沉砂效率表，本摘录不补造数值。

## 2. 安全与人员要求（印刷页 8–9、12、14，PDF p9–10、13、15）

- 断电上锁原文（4.1，印刷页 8）：`Always – 1. Follow the established local regulations and/or procedures for isolation of equipment. Or- 2. Lock-out power to motor before doing any maintenance work preferably with a padlock on control panel or isolator. 3. Do not remove padlock from control, nor operate unit, until covers and guards are securely in place.`
- 沉砂室内杂物清理原文（4.1，印刷页 8）：`The chamber should be drained periodically to remove any rags or stringy materials. The amount of rags entering the chamber will vary with site conditions and the intervals between cleaning should be sufficient to prevent large accumulations or damage.`
- 故障排查断电要求原文（5.1，印刷页 12）：`Troubleshooting shall be done with the power supply disconnected and locked off, except for those checks which cannot be performed without voltage.`；`Always make sure there is no one near the unit when the power supply is turned on.`
- 机械/电气安全原文（6.1，印刷页 14）：`Always isolate the units main power source and ensure that the unit cannot be started before commencing any servicing work.`；`Ensure that all service equipment, such as but not restricted to, chain blocks, slings, staging is well maintained and is in accordance with local regulation and legislation.`；`Never try to lift more than one item at a time i.e. protective covers (or lids).`；`Take care to avoid compression injuries when removing or replacing equipment.`；`Ensure that no one is working on the unit before it is started.`；`Never use the unit for other purposes other than which it is designed or above its given capacity.`；`Personnel should never use the unit as a walkway to go to other areas.`
- 培训/防护原文（6.1，印刷页 14）：`Any person who will install, operate, service, repair or supervise the operation of this equipment must be trained and informed in accordance with local regulations and legislation.`；`Personnel operating or servicing the unit should be equipped with the correct protective wear should a biological or mechanical hazard be present.`
- 噪声与听力保护原文（6.2，印刷页 14）：`The equivalent continual A-wave noise level during normal operation is <70dB.`；`In cases where the equivalent continual A-wave noise level exceeds 70 dB, ear protection must be worn.`
- 维护表异常振动/噪声与齿轮箱进水原文（4.5，印刷页 11）：`Weekly Check for any unusual vibration or noise. Locate and rectify.`；`Check the oil level in the gearbox and its colour. If the oil is heavily emulsified (cream-like) there is water in the oil. Rectify and replace.`

## 3. 故障排查第 5.2 节 Installation troubleshooting chart 原文（印刷页 12–13，PDF p13–14，逐行照录）

### 5.2-r1（Problem: Fails to Start）
- Problem: `Fails to Start`
- Cause: `Blown Fuse`
- Action: `Determine and correct cause of failure and replace fuse`

### 5.2-r2（Problem: Fails to Start）
- Problem: `Fails to Start`
- Cause: `Motor protection device activated`
- Action: `Reset protective device. Identify and correct cause for failure`

### 5.2-r3（Problem: Fails to Start）
- Problem: `Fails to Start`
- Cause: `Motor protection device faulty or will not reset`
- Action: `Check protection device for faults`

### 5.2-r4（Problem: Fails to Start）
- Problem: `Fails to Start`
- Cause: `Motor not connected for proper voltage`
- Action: `Check connection diagram in conduit box cover and correct the wiring.`

### 5.2-r5（Problem: Starts but motor protection device trips immediately）
- Problem: `Starts but motor protection device trips immediately`
- Cause: `Impellor jam from foreign object entering Grit Vortex Chamber.`
- Action: `Remove object and restart`

### 5.2-r6（Problem: Starts but motor protection device trips immediately）
- Problem: `Starts but motor protection device trips immediately`
- Cause: `Gearbox seizure due to no oil`
- Action: `Remove gearbox and service`

### 5.2-r7（Problem: Starts but motor protection device trips immediately）
- Problem: `Starts but motor protection device trips immediately`
- Cause: `Settings on motor protection incorrect`
- Action: `Check and re-set`

### 5.2-r8（Problem: Starts but motor protection device trips immediately）
- Problem: `Starts but motor protection device trips immediately`
- Cause: `Motor improperly connected`
- Action: `Check connection diagram in conduit box cover and correct the wiring`

### 5.2-r9（Problem: Excessive vibration）
- Problem: `Excessive vibration`
- Cause: `Loose, ragged or damaged impellor`
- Action: `Inspect and rectify`

### 5.2-r10（Problem: Excessive vibration）
- Problem: `Excessive vibration`
- Cause: `Loose drive station`
- Action: `Check and re-tighten fixing bolts`

### 5.2-r11（Problem: Excessive vibration）
- Problem: `Excessive vibration`
- Cause: `Unstable ground conditions`
- Action: `Rectify`

### 5.2-r12（Problem: Excessive vibration）
- Problem: `Excessive vibration`
- Cause: `Loose support connections`
- Action: `Check and re-tighten`

### 5.2-r13（Problem: Output is too low）
- Problem: `Output is too low`
- Cause: `Worn or damaged impellor`
- Action: `Replace impellor`

### 5.2-r14（Problem: Output is too low）
- Problem: `Output is too low`
- Cause: `Worn or damaged pump`
- Action: `Inspect and rectify`

### 5.2-r15（Problem: Output is too low）
- Problem: `Output is too low`
- Cause: `Material being pumped is not as originally specified`
- Action: `Contact SPIRAC`

### 5.2-r16（Problem: Motor overheats）
- Problem: `Motor overheats`
- Cause: `Motor not connected for proper supply voltage`
- Action: `Check connection diagram on conduit box cover and correct wiring`

### 5.2-r17（Problem: Motor overheats）
- Problem: `Motor overheats`
- Cause: `Insufficient cooling air volume due to obstructed air flow`
- Action: `Provide clearance around fan area`

### 5.2-r18（Problem: Motor overheats）
- Problem: `Motor overheats`
- Cause: `Motor allowable duty cycle is exceeded. Too many starts per hour`
- Action: `The problem may not be solved by a larger unit. Review with manufacturer`

### 5.2-r19（Problem: Motor overheats）
- Problem: `Motor overheats`
- Cause: `Single phasing due to break or loose connection in supply line or blown fuse`
- Action: `Repair supply line. Replace fuse`

### 5.2-r20（Problem: Impellor jamming）
- Problem: `Impellor jamming`
- Cause: `Foreign object in impellor`
- Action: `Remove object`

### 5.2-r21（Problem: Impellor jamming）
- Problem: `Impellor jamming`
- Cause: `Incorrect alignment of impellor / drive tube`
- Action: `Confirm and replace/re-weld`

### 5.2-r22（Problem: runs in wrong direction）
- Problem: `runs in wrong direction`
- Cause: `Electrical cable leads wired incorrectly`
- Action: `Reconnect two phase wires.`

## 4. 维护时间表相关原文（印刷页 11、16，只作维护背景，不另立故障条目）

- 4.5 维护时间表说明原文（印刷页 11）：`The following checks outlined below are recommendations only. They can be adjusted to suit the operation time of the unit or incorporated into existing site maintenance procedures.`；表中 `Weekly Check for any unusual vibration or noise. Locate and rectify.`、`Monthly Clean the outside of the unit (if necessary). Check the grease canister and replace if required`、`Half Yearly Check all fasteners and fittings. Check belt integrity. Replace if required. Check the oil level in the gearbox and its colour. If the oil is heavily emulsified (cream-like) there is water in the oil. Rectify and replace. Check the control system, i.e. emergency stops, sequential control etc.`
- 4.4 同步带更换原文（印刷页 9）：`The belt should now be inside the vortex head and may be placed on the large pulley. It would be required to adjust the drive unit mounting plate to fit the belt to the smaller pulley. Once the belt is in place adjust the tension on the belt via the mounting plate bolts.`
- 第 16 页 Recommended Spare Parts 原文：`Drive Station Timing Belt 1 Set (for each size drive supplied)`、`Lubrication Canister 1 Set (for each size drive supplied)`；4.2/第 18 页润滑检查表只作维护背景，不将维护周期、换油、润滑、皮带检查/更换当作故障原因条目。
- 4.3 表面涂层（印刷页 8–9）为涂装/防腐修复步骤，不单立故障条目；4.4 皮带更换步骤亦不单立条目。

## 5. 不确定项与边界记录

- 印刷页 13 问题行原文为小写 `runs in wrong direction`，照录不改大小写；`Impellor` 拼写（r5、r9、r13、r20、r21）照原文保留。
- 手册第 18 页数据表为空白/示例项目数据，不作为所有 VGXX 机型的电机功率、转速、电压、防护/防爆等级或处理能力；第 17 页润滑表列 `BP Energol GR-XP 220 or equivalent`，不将润滑油牌号写成唯一可替代品。
- 手册未给出“外供提砂泵”故障排查、砂水分离器故障、电气控制柜故障或土建沉砂池故障；本线不把这些纳入，也不把泵吸入口堵塞、提砂管路堵塞写成手册故障表原因。
