# KSB Amamix 潜水搅拌器安装运行说明书摘录（英文原文 + 项目中文翻译；附官方中文版交叉核对）

- 文档：`Submersible Mixer Amamix — Installation/Operating Manual`（Original operating manual）
- 文档号 / 版本：`1592.82/17-EN`；物料编号 `Mat. No.: 01057742`；页脚 `1592.82/17-EN`
- 页数：58 页（PDF 页 = 印刷页 Page 1–58）
- 发布日期：版权页 `© KSB SE & Co. KGaA, Frankenthal 02/06/2022`
- 语言：英文（原文 Original operating manual）
- 原文链接（KSB 官方产品页）：https://www.ksb.com/en-cl/lc/products/mixer/special/amamix/A09A
- 原文下载（KSB 官方公开内容接口，产品页说明书下载链接）：`https://live-commerce-proxy-e2e-sales.ksb.com/rest/v2/ksb/users/anonymous/odata/disfile?documentNumber=1592.82&documentPart=EN&documentVersion=17&checksum=21cc7a744a11ccd6fcc7e6648034fea1db8712f2b0a1c8c42c5c241fd6056e4e&salesOrg=5099&documentType=YTO&extension=PDF`
- 来源性质：KSB 官网公开 PDF（原厂完整 58 页 Installation/Operating Manual，非经销商副本/文档分享站）
- 本地副本：`C:\Users\31315\AppData\Local\Temp\ksb_amamix\amamix_ce_en_1592.82.pdf`
- 摘录日期：2026-12-29
- 说明：本文件只摘录项目会引用的条文、型号边界、关键限值与故障章节，非全文。中文为项目翻译，不是 KSB 官方中文版，仅供检索、追问与条目字段使用；`validate.py` 校验的 `quote` 一律用英文原文。
- 型号边界：本 line 建议 id `mixer-ksb-amamix`，只收 **KSB Amamix 潜水搅拌器**（IOM 表 5 设计代号覆盖 Amamix 200/300/400/600，电机规格 0/2/3/4/6/8/10、极数 4/6/8/12，材质 G 灰铸铁 / C 不锈钢，UD/UM 非防爆、YD/YM 防爆）。**不并入** Amamix direct（215/300/400/500/600）、Amaprop、Amaprop 1000、Amarex、Sulzer ABS RW 及其他厂家潜水搅拌器/潜水推流器；手册中残留的 `Amaprop V`、`Amaprop J, K` 维护行和 EU 声明中的 `Amamix, Amaprop` 不作为扩大范围的依据。

## 0. 官方中文版交叉核对信息

- 文档：`水下搅拌器 Amamix 安装维护手册`（原版用户手册）
- 文档号 / 版本：`1592.82/17-ZH-CHS`；物料编码 `01362232`；56 页；版权页 `© KSB SE & Co. KGaA, Frankenthal 2023-03-14`
- 原文链接（KSB 官方公开内容接口）：`https://live-commerce-proxy-e2e-sales.ksb.com/rest/v2/ksb/users/anonymous/odata/disfile?documentNumber=1592.82&documentPart=ZH&documentVersion=17&checksum=eaa9192ae72c3c1149d9699cd65f2238b1c6f1e36827baf3b99d7193d297815f&salesOrg=5099&documentType=YTO&extension=PDF`
- 本地副本：`C:\Users\31315\AppData\Local\Temp\ksb_amamix\amamix_ce_zh_1592.82.pdf`
- 来源性质：KSB 官网公开 PDF（官方中文版）
- 引用规则：英文版与中文版同为 `1592.82/17`，但中文版有若干明显机翻生硬/疑似误译（如“清除电流范围内的电阻”“请咨询 KSB 需要维护”“泄漏继电器已松开”等），**只作中文术语/章节对照，不作为 `quote` 主源**；B 条目 `quote` 一律用英文版原文。

## 1. 范围、结构、型号与主要技术参数

### 1.1 产品用途与设计结构（§4.1、§4.5、§4.6，PDF 第 14–16 页）

- `Submersible mixer with self-cleaning propeller for handling municipal or industrial waste water and sludges, as well as for use in biogas systems.`
- 结构原文（§4.5）：
  - `Fully floodable submersible mixer`
  - `Horizontal installation`
  - `Self-cleaning ECB propeller`
  - `Three-phase asynchronous squirrel-cage motor`
  - `Two bi-directional mechanical seals in tandem arrangement, with liquid reservoir`
  - `Grease-packed rolling element bearings sealed for life`
- §4.6 原文：`The motor drives the propeller (4), which generates thrust for mixing the fluid handled.`；`The submersible mixer shaft (7) is equipped with two bi-rotational mechanical seals (5) in tandem arrangement. A lubricant reservoir between the mechanical seals ensures cooling and lubrication.`；`The cable gland (3) is totally watertight.`
- 结构要点：水平安装、电机直联 ECB 自清洁轴流叶轮、**无齿轮箱**；轴封为串联布置的双道双向机械密封，密封间有油室/液体腔；电机内设温度传感器和泄漏电极；可选油室泄漏电极。
- 铭牌（§4.4，PDF 第 15 页）：`IP 68`、`SUBM. MAX. 30 m`、`CLASS F`、`S1`、`3~`；具体型号、功率、电压、频率、转速、电流、重量、最高介质/环境温度均按铭牌。IOM 没有统一功率表。

### 1.2 设计代号与型号范围（§4.3 表 5，PDF 第 14 页）

原文示例：`Amamix C 57 3 5 R / 10 12 YD G`

| 代号 | 含义（原文/项目译） |
|---|---|
| Amamix | Type series |
| C / G | Propeller material：`Stainless steel` / `Grey cast iron` |
| 57 | Nominal propeller diameter, e.g. 570 mm |
| 3 | Number of blades：`2, 3` |
| 5 | Code for incidence angle of propeller：`1, 5, 6, 8` |
| R（空白/R） | Version without jet ring / Version with jet ring |
| 10 | Motor size：`0, 2, 3, 4, 6, 8, 10` |
| 12 | Number of motor poles：`4, 6, 8, 12` |
| UD/UM | `Non-explosion-proof, for fluid temperatures of up to 40 °C` |
| YD/YM | `Explosion protection II2G Ex db h IIB T4 Gb, for fluid temperatures of up to 40 °C` |
| C / G（末位） | Casing material：`Stainless steel` / `Grey cast iron` |

### 1.3 50 Hz 样本交叉核对（非故障表来源）

- 文档：`Submersible Mixer Amamix — Type Series Booklet`，`1592.551/11-EN`，Mat. No. `01045521`，76 页，2020-05-06；本地副本 `C:\Users\31315\AppData\Local\Temp\ksb_amamix\amamix_50hz_1592.551_en.pdf`
- 样本第 5 页：`Propeller diameter D [mm] 200 - 600`、`Power range P [kW] ≤ 10`、`Fluid temperature T [°C] ≥ 0 ≤ +40`、`Installation depth ET [m] ≤ 30`；设计 `Fully floodable submersible mixer`、`Horizontal installation`、`Self-cleaning ECB propeller`；轴封 `Two bi-directional mechanical seals in tandem arrangement, with liquid reservoir`。
- 样本第 6 页材料：G 材质叶轮 `PU`（聚氨酯，可选 1.4571），C 材质叶轮 `1.4571`；机械密封 `SiC/SiC`；轴 `1.4571`（Amamix 600 G 为 `1.4021`）；密封件 `Viton (FPM)`；螺钉/螺栓 `A4`。电机防护 `II2G Ex db h IIB T4 Gb`（YD/YM）。
- 样本第 8 页各规格功率上限：Amamix 200 至 2.5 kW、300 至 3.2 kW、400 至 4 kW、600 至 10 kW；400 V 50 Hz；直接启动（DOL）；8 极/12 极可星三角；标准电缆 10 m。只作型号/材质交叉核对，**不作为故障表来源**。

### 1.4 适用介质、温度与浸没基本限值

- 样本第 5 页：`Fluid temperature T [°C] ≥ 0 ≤ +40`；`Installation depth ET [m] ≤ 30`；IOM 铭牌：`IP 68`、`SUBM. MAX. 30 m`。
- §6.2.4.2（PDF 第 29–30 页）：`Never operate the submersible mixer at fluid temperatures exceeding those specified in the data sheet or on the name plate.`；`The submersible mixer is designed for operation in liquids. The submersible mixer is not operational, and therefore must not be operated, under freezing conditions.`
- §6.2.4.3（PDF 第 30 页）：`The power input of the submersible mixer will increase in proportion to the density of the fluid handled.`；`Observe the information on fluid density in the data sheet.`；`Make sure the motor has sufficient power reserves.`
- §6.2.4.4（PDF 第 30 页）：`Do not exceed the maximum permissible solids content specified in the data sheet.`；`When the mixer is operated in fluids containing abrasive substances, increased wear of the propeller and the shaft seal are to be expected. In this case, halve the intervals commonly recommended for servicing and maintenance.`
- 结论：IOM/样本未给出统一的 pH、密度、粘度、含固率、最大颗粒、最大转速/振动烈度/噪声数值；具体介质参数只能按随机数据表/铭牌，不得套用其他品牌或案例数值。

## 2. 安全门与现场操作边界

- §5.1（PDF 第 18 页）：`Never start up the submersible mixer when there are persons inside the tank.`；`Disconnect or electrically disable the submersible mixer before entering the tank.`；`Never place your hands, other body parts or foreign objects into the propeller or propeller intake area.`
- §6.1.2（PDF 第 27 页）：`Never operate the submersible mixer outside the fluid.`；`Observe the minimum level of the fluid handled.`；`Do not re-start the submersible mixer before it has come to a standstill.`；`Never start up a submersible mixer running in reverse rotation.`
- §6.3.1（PDF 第 30 页）：`Always make sure the electrical connections are disconnected before carrying out work on the submersible mixer.`；`Make sure that the submersible mixer cannot be started up unintentionally.`
- §7.1（PDF 第 32 页）：`Always perform maintenance work on explosion-proof submersible mixers outside potentially explosive atmospheres only.`；`Use the attachment point provided (lifting lug or bail) for attaching lifting accessories.`；`Never suspend the submersible mixer by its power cable.`；`Special regulations apply to repair work on explosion-proof submersible mixers. Modification or alteration of the submersible mixers could affect explosion protection and is only permitted after consulting the manufacturer.`
- §7.2.1.2（PDF 第 34 页）：`Never switch on a submersible mixer with a defective earth conductor.`
- §5.5（PDF 第 25 页）：`Check direction of rotation.`；`Observe the arrow indicating the direction of rotation.`；`Run the submersible mixer for a short period of time only (max. 1 minute) when checking the direction of rotation.`；`Propeller rotation must be anti-clockwise (looking at the propeller hub). (See rotation arrow on the housing)`；`If the mixer is running in the wrong direction of rotation, check the electrical connection of the submersible mixer and the control system, if any.`

## 3. 电气、保护与运行限值

### 3.1 启动方式与电压/频率（§5.4.1、§6.2，PDF 第 19–21、28 页）

- `The submersible mixer is supplied with a power cable and is wired for DOL starting. Star-delta starting is possible with 8-pole and 12-pole motors.`（§5.4.1）
- `The maximum permissible operating voltage deviation is ±10%, for explosion-proof mixers ±5% of the rated voltage. The voltage difference between the individual phases must not exceed 1%.`（§6.2.2）
- Table 6 启动频次：`Per hour` 最大 `10` 次；正文 `do not exceed the following number of starts per hour.`；`These values apply to mains start-up (DOL or with star-delta contactor, autotransformer, soft starter). This limitation does not apply to operation on a frequency inverter.`（§6.2.1）
- 变频范围：`Frequency inverter operation of the submersible mixer is permitted in the frequency range from 25 to 50 Hz.`（§6.2.3）；`Only utilise up to 95 % of the rated power P2 indicated on the name plate.`；`Set the current limit to max. 1.2 times the rated current. The rated current is indicated on the name plate.`；仅 PWM 电压源型变频器，载波频率 `between 1 and 16 kHz`（§5.4.1.3）。
- 过载保护：`Protect the submersible mixer against overloading by a thermal time-lag overload protection device in accordance with IEC 947 and local regulations.`；`Set the overload protection device to the rated current specified on the name plate.`（§5.4.1.1）
- 电缆：最小线芯截面 `A minimum cable cross-section of 1.5 mm² is required.`；`Never kink or crush the power cable.`；`Never move the power cable at temperatures below -25 °C.`（§5.4.1、§5.4.2）
- 接地：`The resistance must be lower than 1 Ω.`（§7.2.1.2）

### 3.2 传感器与保护动作（§5.4.1.4，PDF 第 21–23 页）

- 温度：`The motor is monitored by three series-connected PTC thermistors with terminals 10 and 11. They must be connected to a thermistor motor protection relay with manual reset. Tripping must result in the submersible mixer cutting out.`（§5.4.1.4.1）；`Never operate a submersible mixer without operational temperature monitoring equipment.`；防爆型须用带手动复位且具备 ATEX 认证的 thermistor motor protection relay。
- 电机内部泄漏：电机绕组/接线空间内电极 `B2`，`The electrode relay (K1) must trip the motor at a tripping resistance between 3 and 60 kΩ.`；`Tripping of the electrode relay must result in the submersible mixer cutting out.`（§5.4.1.4.2）
- 机械密封泄漏（可选）：`Versions with (optional) monitoring of mechanical seal leakage are fitted with an electrode in the oil reservoir (B4) in addition to the electrode (B2) monitoring the winding space inside the motor for leakage. Both electrodes are connected in parallel and must be monitored by a single electrode relay.`；继电器 `Sensor circuit 10 to 30 V AC`、`Tripping current 0.5 to 3 mA`（等效 `tripping resistance of 3 to 60 kΩ`）（§5.4.1.4.3）。
- 传感器检查（§7.2.1.4，PDF 第 34 页）：定子绕组温度传感器端子 10–11 电阻 `100 to 1000` Ω；泄漏传感器端子 9 对 PE 电阻 `> 60 kΩ`，`Lower resistance values suggest water ingress into the motor. In this case the motor must be opened and overhauled.`；若带机械密封泄漏监测，先完全排空油室再水平复测；若此时合格，`the motor is dry inside but the outboard mechanical seal is defective.`
- 绝缘：`The insulation resistance of the core ends to chassis ground must not be lower than 1 MΩ.`；低于 1 MΩ 时分别测电缆和电机；`If the insulation resistance of the power cable is lower than 1 MΩ, the power cable is defective and must be replaced.`；`If the insulation resistance values measured on the motor are too low, the winding insulation is defective. The submersible mixer must not be returned to service in this case.`（§7.2.1.1，PDF 第 33–34 页）
- 安全逻辑：IOM 无故障代码/报警码表；表 14 只有原因与处置，不要把“PTC/泄漏电极/热过载”写成数字故障代码。

### 3.3 最低液位与安装间距（§6.2.4.1 表 7，PDF 第 28–29 页）

- `The submersible mixer is operational when the fluid level is not lower than dimension WT. This minimum level of the fluid handled must also be ensured during automatic operation.`
- `A minimum distance h1 should also be kept from any vertical walls. If more than one submersible mixer is installed, the mixers should be spaced at a distance ØD. Reflections of the water jet and flow turbulence must be taken into account.`
- `With accessories set 6 for shallow tanks and racetracks, the floor clearance h1 can be reduced to approx. 50 mm. Condition: solid floor (concrete/steel/plastics)`

| 叶轮直径 ØD [mm] | h1 min [m] | h2 min [m] | WT min [m] |
|---|---|---|---|
| 200 | 0.12 | 0.50 | 0.82 |
| 300 | 0.15 | 0.80 | 1.25 |
| 400 | 0.20 | 0.85 | 1.45 |
| 600 | 0.30 | 1.00 | 1.90 |

- 严禁低于最低液位运行（含短时）；`Never allow the liquid level to drop below the submersible mixer during mixer operation (not even for short periods).`；`Never allow an explosion-proof submersible mixer to run dry!`（§5.4.1.2、§6.2.4.1）

## 4. 维护、润滑与泄漏试验（§7.2–7.5，PDF 第 33–42 页）

### 4.1 维护周期（Table 8，PDF 第 33 页）

IOM 原文只列以下周期（原文全部照录，注意包含 Amaprop 残留行）：

| 原文周期 | 原文维护工作 |
|---|---|
| `Every 8,000 operating hours` | `Insulation resistance measurement`、`Checking the electric cables`、`Visual inspection of shackle/lifting rope (Amaprop V)` |
| `Every 16,000 operating hours` | `Visual inspection of shackle/lifting rope (Amaprop J, K)`、`Checking the sensors`、`Lubricant change` |
| `Every five years` | `General overhaul` |

- 脚注：8,000 h 对应 `At least once per year`；16,000 h 对应 `At least every three years`。
- 说明：**Table 8 没有 Amamix 的 8,000/16,000 h 之外细分工序**（如“机械密封 16,000 h”“泄漏试验 3,000 h”等不在 IOM 的 Table 8 中，不要补写）；`Amaprop V`、`Amaprop J, K` 属跨系列残留模板，**不能据此把 Amaprop 纳入本 line**。
- 润滑介质（§7.2.1.5.1）：`Environmentally friendly, non-toxic white oil, of medical quality`；替代 `Thin-bodied paraffin oil, non-toxic` 或 `Water/propylene glycol mixture with corrosion inhibitors for frost protection down to -20 °C`。
- 润滑量（Table 11，PDF 第 35 页）：200 G = 0.3 L；200 C = 0.4 L；300 = 0.4 L；400 = 0.8 L；600 C = 1.4 L；600 G = 2.4 L。**不按旧摘要的 0.23/0.28/0.36 L 写。**
- 泄漏试验（§7.5.4，PDF 第 41 页）：`Test medium: compressed air`；`Test pressure: 0.8 bar maximum`；`Test duration: 2 minutes`；`The pressure must not drop during the test period.`（试验期间压力不得下降）。
- 紧固力矩（Table 12，PDF 第 43 页）：M5 4 Nm、M6 7 Nm、M8 17 Nm、M10 35 Nm、M12 60 Nm、M16 150 Nm（A4-70，Rp 0.2 450 N/mm²）。

## 5. 故障章节原文与逐行摘录（§8 Trouble-shooting，PDF 第 45 页）

### 5.1 章节范围与警告原文

- 章节：`8 Trouble-shooting`（PDF 第 45 页，Table 14）
- 警告：`Improper work to remedy faults` / `Risk of injury!` / `For any work performed to remedy faults, observe the relevant information given in this operating manual and/or in the product literature provided by the accessories manufacturer.`
- 表前说明：`If problems occur that are not described in the following table, consultation with the KSB service is required.`
- 现象列定义（原文）：
  - `A`：`Submersible mixer does not generate flow`
  - `B`：`Insufficient flow`
  - `C`：`Excessive current/power input`
  - `D`：`Vibrations and noise during mixer operation`
- 脚注 6)：`Disconnect the submersible mixer from the power supply`
- 统计：15 个唯一原因行（`8-r1`–`8-r15`）；A/B/C/D 勾选合计 25 条现象-原因记录（A 5、B 8、C 6、D 6）。无数字故障代码表。

### 5.2 Table 14 逐行摘录

| cause_key | 节/页 | 勾选现象列 | 原文现象（列标题） | 原文原因（quote） | 原文处置（quote） | 原文行号 |
|---|---|---|---|---|---|---|
| `8-r1` | §8 / p45 | B | `Insufficient flow` | `Wrong direction of rotation` | `Check electrical connection.` | 第 1 行 |
| `8-r2` | §8 / p45 | B | `Insufficient flow` | `Unfavourable installation of submersible mixer` | `Check installation – Check the flow area for obstacles and remove.` | 第 2 行 |
| `8-r3` | §8 / p45 | C, D | `Excessive current/power input` / `Vibrations and noise during mixer operation` | `Propeller covered in solids; density of fluid handled is too high` | `Clean the propeller, check power data.` | 第 3 行 |
| `8-r4` | §8 / p45 | B, D | `Insufficient flow` / `Vibrations and noise during mixer operation` | `Propeller damaged` | `Replace the propeller.` | 第 4 行 |
| `8-r5` | §8 / p45 | B, C, D | `Insufficient flow` / `Excessive current/power input` / `Vibrations and noise during mixer operation` | `Wear of internal parts` | `Replace worn parts by new ones.` | 第 5 行 |
| `8-r6` | §8 / p45 | B, C, D | `Insufficient flow` / `Excessive current/power input` / `Vibrations and noise during mixer operation` | `Wrong direction of rotation` | `If the direction of rotation is incorrect, check the electrical connection of the submersible mixer and the control system if necessary.` | 第 6 行 |
| `8-r7` | §8 / p45 | C | `Excessive current/power input` | `Operating voltage is too low.` | `Check mains voltage; check electrical cable connections` | 第 7 行 |
| `8-r8` | §8 / p45 | A | `Submersible mixer does not generate flow` | `Motor is not running because of lack of voltage` | `Check electrical installation, inform electric utility company.` | 第 8 行 |
| `8-r9` | §8 / p45 | A, B | `Submersible mixer does not generate flow` / `Insufficient flow` | `Motor is running on 2 phases only.` | `Replace the defective fuse. Check the electrical cable connections.` | 第 9 行 |
| `8-r10` | §8 / p45 | A | `Submersible mixer does not generate flow` | `Motor winding or electric cable are defective.` | `Replace by new original KSB parts or contact KSB.` | 第 10 行 |
| `8-r11` | §8 / p45 | C, D | `Excessive current/power input` / `Vibrations and noise during mixer operation` | `Defective radial bearing in the motor.` | `Contact KSB.` | 第 11 行 |
| `8-r12` | §8 / p45 | B, C | `Insufficient flow` / `Excessive current/power input` | `In case of star-delta configuration: motor running in star configuration only` | `Check star-delta contactor.` | 第 12 行 |
| `8-r13` | §8 / p45 | B, D | `Insufficient flow` / `Vibrations and noise during mixer operation` | `Water level lowered too much during operation` | `Check supply and capacity of system, check level control equipment.` | 第 13 行 |
| `8-r14` | §8 / p45 | A | `Submersible mixer does not generate flow` | `Winding temperature monitor has tripped as a result of excessive winding temperature.` | `Overhaul the submersible mixer.` | 第 14 行 |
| `8-r15` | §8 / p45 | A | `Submersible mixer does not generate flow` | `Leakage relay has tripped` / `Moisture in the motor` | `Overhaul the submersible mixer.` | 第 15 行 |

- `8-r15` 的“Possible cause”单元格原文为两行：`Leakage relay has tripped` 换行 `Moisture in the motor`；同属一个原因行，不拆成两个 cause_key。
- 原文第 1 行与第 6 行原因均为 `Wrong direction of rotation`，但勾选列与处置不同；两行都保留、分别编号，不合并。
- 原文无“轴承磨损”“齿轮箱”“叶轮缠绕纤维”“控制柜进水”等独立原因行，不要从 unknown-tree 反向写入。

## 6. 与现有最近 active 系列对比（Sulzer ABS RW 400/650 [NG]）

- **结构**：ABS RW 400/650 [NG] 为潜水搅拌器，手册 §7.2.1 是 7 条 Possible causes 项目符号、没有结构化故障表；Amamix 是水平直联 ECB 轴流叶轮，同样**无齿轮箱**，但第 8 章有 15 行 × A/B/C/D 四现象列的结构化故障表，本 line 可建 14–15 条故障条目（按 B 裁定的原因分组）。
- **转向**：ABS RW 从电机后端向前端看螺旋桨顺时针；Amamix 从电机端看叶轮轮毂，叶轮必须**逆时针**（`anti-clockwise (looking at the propeller hub)`）。两者方向相反，不能互套。
- **浸没/液位**：ABS RW 要求整机完全浸没、不得在直接曝气区运行，未给单一最小淹没深度；Amamix 给出 WT min（0.82–1.90 m）及 h1/h2 间距表，但同样要求整机完全浸没、不得低于最低液位，且不允许结冰。
- **传感器**：ABS RW 有定子温度传感器/DI 泄漏监控；Amamix 为三支串联 PTC（端子 10/11）+ 电机内部泄漏电极 B2（端子 9/PE）+ 可选油室泄漏电极 B4；电极继电器动作 3–60 kΩ、正常 >60 kΩ；PTC 检查 100–1000 Ω。不得把 ABS 的 DI 动作电阻/报警逻辑套到 Amamix。
- **变频**：ABS RW 英文 2023 版最低 25 Hz、中文 2026 版 30 Hz（手册自身版本冲突）；Amamix 明确 25–50 Hz、电流上限 1.2×额定、只能输出 95% P2、载波 1–16 kHz、50 Hz 以上禁止、启动次数限制不适用于变频。不要互套。
- **易混点**：本手册无故障代码；无齿轮箱；无“纤维缠绕”专有原因行（`8-r3` 原文是 `Propeller covered in solids; density of fluid handled is too high`，不要改写成“缠绕纤维”）；`8-r1`/`8-r6` 为同因重复行；`8-r14`/`8-r15` 的 A 现象均为“不出流”，不是“跳闸”现象列。
- **unknown-tree 对照（只读）**：`references/unknown-trees/submersible-mixer.yaml` 的 `q_wrapped`/`q_jam`/`q_noise`/`q_seal` 分支现场可观察，与 Amamix 8-r3（叶轮被固体覆盖/卡阻）、8-r4（叶轮损坏）、8-r5（内部件磨损）、8-r11（电机径向轴承）、8-r15（泄漏）可关联；但树里的“减速箱”分支不适用于 Amamix（无齿轮箱），树里的“减速箱/轴承”只作初筛，最终按本手册“电机滚动轴承/径向轴承”与 `8-r11` 核对。树中没有“低电压/缺相/星三角只在星形运行/定子超温/泄漏继电器动作”的独立叶子，B 写条目时不要反向改树。

## 7. 原文/版本疑点（未解决，交主审/B）

1. **Table 8 跨系列残留**：`Visual inspection of shackle/lifting rope (Amaprop V)`（8,000 h）与 `Visual inspection of shackle/lifting rope (Amaprop J, K)`（16,000 h）属 Amaprop 模板残留；p54 EU 声明并列 `Amamix, Amaprop` 也是家族模板。只按 Amamix 登记，不把 Amaprop 纳入本 line。
2. **机械密封表述差异**：50 Hz 样本 p8 写 `Shaft seal Bellows-type mechanical seal`（脚注可选 covered spring），IOM p15/p16 写 `Two bi-directional mechanical seals in tandem arrangement, with liquid reservoir`。以 IOM 的串联双道双向机械密封为准，样本只作交叉核对，不自行统一成同一结构。
3. **油室泄漏传感器适用范围差异**：样本 p8 写 `Optional: leakage sensor in the oil reservoir (UD/UM version and material variant C only)`；IOM §5.4.1.4.3 只写 `Versions with (optional) monitoring of mechanical seal leakage`，未写该型号/材质限制。保留差异，B 不把“仅 UD/UM+C 可选”写成 IOM 的强制限定，也不反推。
4. **故障表重复行**：`8-r1` 与 `8-r6` 原因文本完全相同（`Wrong direction of rotation`），但现象列与处置不同；必须保留两行并分别建 cause_key；不要合并成一条，也不要把 `8-r6` 的行号并到 `8-r1`。
5. **无故障代码**：第 8 章没有报警码/故障码，B 不得编造 PTC/泄漏电极/过载的“故障代码”。
6. **中文版误译**：官方中文版存在机翻生硬/疑似误译（如“清除电流范围内的电阻”“请咨询 KSB 需要维护”“泄漏继电器已松开”），不作为 quote；以英文原文为准。
7. **最低液位数值以 IOM 表 7 为准**：200/300/400/600 对应 WT min 0.82/1.25/1.45/1.90 m，h1 min 0.12/0.15/0.20/0.30 m，h2 min 0.50/0.80/0.85/1.00 m；不采用旧笔记的 0.6/0.65/0.75 m 等数值。
8. **润滑量以 Table 11 为准**：200 G 0.3 L、200 C 0.4 L、300 0.4 L、400 0.8 L、600 C 1.4 L、600 G 2.4 L；不采用旧摘要 0.23/0.28/0.36 L。
9. **样本 p8 与 IOM 对防爆/材质细节的表述**：样本写 `Motor leakage Leakage sensor in the motor space`、`Mechanical seal leakage Optional: leakage sensor in the oil reservoir (UD/UM version and material variant C only)`；IOM 仅写“optional”。只记录，不擅自裁决，B 如需写“选配油室泄漏电极”应保留“optional”并注明样本限制与 IOM 差异。
10. **适用性疑点**：§8 第 11 行 `Defective radial bearing in the motor.` 与第 5 行 `Wear of internal parts` 都可能含轴承磨损，但原文分开列；B 不得合并，径向轴承只对应 `8-r11`，一般内部件磨损对应 `8-r5`。
11. **文档版本**：英文版 `1592.82/17-EN`（2022-06-02）与中文版 `1592.82/17-ZH-CHS`（2023-03-14）版本号相同但出版日期不同；主源用英文版，中文版只作对照。

## 8. 改动文件

- 新建：`references/manuals/mixer-ksb-amamix.md`（本文件）
- 未改动：`references/faults/`、`references/catalog.yaml`、`references/unknown-trees/`、`tests/`、`README.md`、`SKILL.md`、`docs/` 及其他已有手册/案例
- 未运行 git，未改 B 条目。