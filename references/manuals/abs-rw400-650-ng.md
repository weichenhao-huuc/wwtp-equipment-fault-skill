# Sulzer ABS RW 400 / RW 650 [NG] 潜水搅拌器安装运行说明书摘录（英文原文 + 项目中文翻译；附 2026 中文版交叉核对）

- 文档：Installation and Operating Instructions — Submersible Mixer Type ABS RW 400 and 650 [NG] / Submersible Recirculation Pump Type ABS RCP 400 and 500 [NG]（Original Instructions）
- 文档号 / 版本：`6006546-03 (07.2023)`（封面另印 `1549-01`；页脚 `6006546-03`）
- 页数：42 页（PDF 页 = 印刷页 Page 1–42）；PDF 元数据 creationDate 2023-07-18
- 语言：英文（Original Instructions）
- 原文链接（Sulzer 官网英文）：https://www.sulzer.com/en/-/media/files/products/submersible-mixers/submersible-mixer-type-abs-rw/manuals/rw400_650_ng_rcp400_500_ng_installation_and_operating_instructions.pdf
- 来源性质：Sulzer 官网公开 PDF（原厂 Original Instructions，完整 42 页 IOM）
- 本地副本：`C:\Users\31315\AppData\Local\Temp\abs_rw400_650_ng\en_rw400_650_ng.pdf`
- 摘录日期：2026-12-26
- 说明：本文件只摘录项目会引用的条文、型号表与故障章节，非全文。中文为项目翻译，不是 Sulzer 官方中文版，仅供检索、追问与条目字段使用；`validate.py` 校验的 `quote` 一律用英文原文。
- 型号边界：本 line 只收 **ABS RW 400 / RW 650 [NG] 潜水搅拌器**（表 1.6.1 与 1.6.2 的 RW 型号）。RCP 400/500 是潜水回流泵，与本手册共用同一本书，但不是搅拌器，不得并入本 line；本手册不含 XRW、RW 300/900 或其他品牌搅拌器。
- 重要结构提示：**本手册没有 `Fault | Cause | Fix` 式结构化故障表**；只有 §7.2.1 `Faults` 的 7 条 `Possible causes` 项目符号（RW/RCP 共用章节），针对的现象是 “heavy vibrations develop or uneven flow patterns occur”，处置只有统一的立即停机检查/找不到原因则保持停机并联系 Sulzer。A2 按 7 条项目符号逐条编号，不把 RCP 专属条（RCP inflow cone）归入 RW。

## 0. 中文版（2026）交叉核对信息

- 文档：`RW 潜水搅拌器 / RCP 潜水回流泵 / SB-KA 推流器 安装运行指导手册（中文翻译版）`
- 文档号 / 版本：`6006183-07 (04.2026)`；44 页；PDF 元数据 creationDate 2026-04-15
- 原文链接（Sulzer 中国官网）：https://www.sulzer.com/zh-cn/-/media/files/products/submersible-mixers/submersible-mixer-type-abs-rw/manuals/rw_300_900_rcp_250_800_sb_ka_installation_and_operating_instructions.pdf
- 本地副本：`C:\Users\31315\AppData\Local\Temp\abs_rw400_650_ng\zh_rw300_900_rcp250_800.pdf`
- 来源性质：Sulzer 官网公开 PDF（官方中文翻译版），但**覆盖范围更宽、版本更新**：封面列 RW 400、RW 650、RW 750、RW 900、RW 400 LW、RW 480、RW 550 DM、RW 650 LW、RCP 400、RCP 500、RCP 800、SB 1236 KA、SB 1237 KA。**只作交叉核对与中文术语参考，不把 RW 750/900/480/LW/DM、RCP 800、SB-KA 的内容并入本 line；不拼版。**
- 引用规则：本摘录以英文 2023 为主源；B 条目 `quote` 用英文原文。中文版只用于核对和中文术语，不替代英文 quote。

## 1. 范围、用途与型号识别（§1.2–1.6，PDF 第 4–9 页）

### 1.1 应用限制（§1.3，PDF 第 4–5 页）

- `The ambient temperature range is 0 °C to + 40 °C (32 °F to 104 °F)`
- `Immersion depth maximum 20 m / (65 ft)`
- `If cable length is less than 20 m / 65 ft, the max. immersion depth reduces accordingly.`
- `Pumping of flammable or explosive liquids with these pumps is not allowed!`
- `Only explosion-proof executions may be used in hazardous areas!`
- `In hazardous areas care must be taken that during switching on and operation of the unit it is submerged or under water. Other types of operation e.g. snore operation or dry running are not allowed!`
- `RW / RCP mixers with Ex d IIB T4 approval are not equipped with a DI in the oil chamber.`
- `RW 400 / 650 and RCP 400/500 with FM approval (NEC 500) are equipped with a DI in the oil chamber.`

### 1.2 应用领域（§1.4.1，PDF 第 5 页）

`The ABS submersible mixers RW 400 and 650, with a water pressure-tight encapsulated submersible motor, are high class quality products with the following range of applications in municipal treatment plants, in industry and in agriculture:`

- `Mixing`
- `Stirring`
- `Agitation`

（RCP 400/500 用于回流/泵送活性污泥与雨水/地表水，§1.4.2，PDF 第 6 页；属回流泵，不在本 line。）

### 1.3 型号编码与螺旋桨类型（§1.5，PDF 第 6 页）

- 编码字段（原文）：`Hydraulics`、`Motor`、`Material used`、`Ex version`、`Series`、`Propeller type*`、`Propeller Ø [cm] for RW`、`Discharge size DN [cm] for RCP`、`Motor designation (e.g. A)`、`Motor power (P2 [kW/hp] x 10)`、`Number of poles in motor`、`Identity number`。
- 螺旋桨类型（原文）：`1 = Mixing propeller (only without flow ring); 2 = 2-blade thrust propeller; 3 = 3-blade thrust propeller; 4 = 2-blade thrust propeller with flow ring; 5 = 3-blade thrust propeller with flow ring; 7 = 3- blade special propeller for biofilm carrier process`
- 读数说明：表中的型号为不带导流圈（flow ring）的基本型号；`Version with flow ring` 为 `○`（选配），§1.6 表注写明 `Data applies also for versions with flow ring (see section 1.5 Identification code).`。中文版把带导流圈变体单独写成斜杠型号（如 4021 / 4041、4051、6541、6551 等）。

### 1.4 RW 50 Hz 技术数据（§1.6.1，PDF 第 7 页）

- 表头：`Motor (50 Hz/400 V)`；`● = Standard ; ○ = Option.`；`P1 = Power input ; P2 = Power output`。
- 电缆：`10 m cable with free cable ends as standard: 1 = 1 x 7G 1.5, 2 = 1 x 10G 1.5, 3 = 1 x 10 G 2.5, 4 = 2 x 4G 4 + 2 x 0.75`。
- 其他电压：`Other voltages available on request.`
- 共 15 个基本型号（400 机座 7 个、650 机座 8 个）。表中“导流圈”均为 ○；“温度监控”均为 ●；“密封监控/泄漏监控”均为 ●；“Ex d IIB T4”列在英文表为空白（中文 2026 版标 `Ex h db IIB T4` 为 ○）；400 机座导杆 □60 为 ●、□100 为 ○；650 机座导杆 □60 为空格、□100 为 ●。

| 型号 | 桨径 mm | 转速 rpm | 导流圈 | 电机型号 | P1 kW | P2 kW | 启动方式 | 额定电流@400V A | 启动电流@400V A | 电缆类型 | 重量无/带导流圈 kg |
|---|---|---|---|---|---|---|---|---|---|---|---|
| RW 4021 | 400 | 702 | ○ | A 30/8 | 4.2 | 3.0 | 直接启动 D.O.L | 9.3 | 40 | 1 | 96 / 107 |
| RW 4022 | 400 | 702 | ○ | A 30/8 | 4.2 | 3.0 | D.O.L | 9.3 | 40 | 1 | 96 / 107 |
| RW 4023 | 400 | 702 | ○ | A 30/8 | 4.2 | 3.0 | D.O.L | 9.3 | 40 | 1 | 96 / 107 |
| RW 4024 | 400 | 702 | ○ | A 30/8 | 4.2 | 3.0 | D.O.L | 9.3 | 40 | 1 | 96 / 107 |
| RW 4031 | 400 | 680 | ○ | A 40/8 | 5.6 | 4.0 | 星/三角 | 10.9 | 40 | 2 | 96 / 107 |
| RW 4032 | 400 | 680 | ○ | A 40/8 | 5.6 | 4.0 | 星/三角 | 10.9 | 40 | 2 | 96 / 107 |
| RW 4033 | 400 | 680 | ○ | A 40/8 | 5.6 | 4.0 | 星/三角 | 10.9 | 40 | 2 | 96 / 107 |
| RW 6521 | 580 | 470 | ○ | A 50/12 | 7.1 | 5.0 | 星/三角 | 18.2 | 52 | 2 | 155 / 173 |
| RW 6522 | 580 | 470 | ○ | A 50/12 | 7.1 | 5.0 | 星/三角 | 18.2 | 52 | 2 | 155 / 173 |
| RW 6523 | 650 | 470 | ○ | A 50/12 | 7.1 | 5.0 | 星/三角 | 18.2 | 52 | 2 | 155 / 173 |
| RW 6524 | 650 | 470 | ○ | A 50/12 | 7.1 | 5.0 | 星/三角 | 18.2 | 52 | 2 | 155 / 173 |
| RW 6525 | 650 | 470 | ○ | A 50/12 | 7.1 | 5.0 | 星/三角 | 18.2 | 52 | 2 | 155 / 173 |
| RW 6531 | 650 | 462 | ○ | A 75/12 | 10.3 | 7.5 | 星/三角 | 24.5 | 54 | 3 | 182 / 200 |
| RW 6532 | 650 | 462 | ○ | A 75/12 | 10.3 | 7.5 | 星/三角 | 24.5 | 54 | 3 | 182 / 200 |
| RW 6533 | 650 | 470 | ○ | A 100/12 | 13.3 | 10.0 | 星/三角 | 31.9 | 91 | 4 | 214 / 232 |

### 1.5 RW 60 Hz 技术数据（§1.6.2，PDF 第 8 页）

- 表头：`Motor (60 Hz/460 V)`；电缆类型同上（10 m 标准）。
- 共 12 个基本型号（400 机座 5 个、650 机座 7 个）。表中温度监控均为 ●；密封监控均为 ●；`FM (NEC 500)` 均为 ○（选配）；400 机座导杆 □60 ●、□100 ○；650 机座导杆 □60 空格、□100 ●。

| 型号 | 桨径 mm | 转速 rpm | 导流圈 | 电机型号 | P1 kW | P2 kW | 启动方式 | 额定电流@460V A | 启动电流@460V A | 电缆类型 | 重量无/带导流圈 kg |
|---|---|---|---|---|---|---|---|---|---|---|---|
| RW 4021 | 400 | 858 | ○ | A 35/8 | 4.6 | 3.5 | 直接启动 D.O.L | 8.7 | 38 | 1 | 96 / 107 |
| RW 4022 | 400 | 858 | ○ | A 35/8 | 4.6 | 3.5 | D.O.L | 8.7 | 38 | 1 | 96 / 107 |
| RW 4023 | 400 | 858 | ○ | A 35/8 | 4.6 | 3.5 | D.O.L | 8.7 | 38 | 1 | 96 / 107 |
| RW 4024 | 400 | 841 | ○ | A 46/8 | 6.0 | 4.6 | 星/三角 | 10.3 | 38 | 2 | 96 / 107 |
| RW 4031 | 400 | 841 | ○ | A 46/8 | 6.0 | 4.6 | 星/三角 | 10.3 | 38 | 2 | 96 / 107 |
| RW 6521 | 580 | 571 | ○ | A 60/12 | 8.0 | 6.0 | 星/三角 | 17.5 | 50 | 2 | 155 / 173 |
| RW 6522 | 580 | 571 | ○ | A 60/12 | 8.0 | 6.0 | 星/三角 | 17.5 | 50 | 2 | 155 / 173 |
| RW 6531 | 650 | 567 | ○ | A 90/12 | 11.5 | 9.0 | 星/三角 | 23.9 | 52 | 2 | 182 / 200 |
| RW 6532 | 650 | 567 | ○ | A 90/12 | 11.5 | 9.0 | 星/三角 | 23.9 | 52 | 2 | 182 / 200 |
| RW 6533 | 650 | 567 | ○ | A 90/12 | 11.5 | 9.0 | 星/三角 | 23.9 | 52 | 2 | 182 / 200 |
| RW 6534 | 650 | 569 | ○ | A 120/12 | 15.3 | 12.0 | 星/三角 | 31.4 | 88 | 3 | 214 / 232 |
| RW 6535 | 650 | 569 | ○ | A 120/12 | 15.3 | 12.0 | 星/三角 | 31.4 | 88 | 3 | 214 / 232 |

### 1.6 噪声、介质温度与安装（§1.6 文末、§5、§5.3–5.5，PDF 第 6、19–26 页）

- `The maximum noise level of the units of this series is ≤ 70 dB(A). In some types of installation it is possible that the noise level of 70 dB(A) or the measured noise level will be exceeded.`
- `The maximum fluid temperature for continuous operation is 40 °C / 104 °F for a submerged unit.`
- 安装型式（§5.3、§5.4）：RW 为潜水搅拌器，示例包括导杆+闭式/开式托架、可旋转方形导杆、移动式提升装置、固定式 flow booster、带减振器（vibration damper）的固定安装；托架可垂直旋转（选配）；导轨为方形管（□60/□100）。
- 导杆最大长度表（§5.5，PDF 第 26 页）按最大允许挠度 1/300、清水密度 1000 kg/m³、最大推力计算；如 RW 400 用 □100×100×4 配独立提升装置 L ≤ 10 m；RW 650 多为 □100 方管 L ≤ 5–8 m（逐项见原表）。
- 紧固扭矩（§5.2，PDF 第 19 页）：Sulzer A4-70 不锈钢螺钉 M6 6.9 Nm、M8 17 Nm、M10 33 Nm、M12 56 Nm、M16 136 Nm、M20 267 Nm、M24 460 Nm。
- 减振器选配（§5.3.4，PDF 第 23 页）：RW 400 6 162 0019；RW 650 6 162 0020（A50/12, A 60/12）、6 162 0027（A75/12, A 90/12, A100/12, A 120/12）。

## 2. 产品结构、材质与监测（§4.1–4.3，PDF 第 15–18 页）

### 2.1 一般描述（§4.1，PDF 第 15 页）

- `Hydraulically optimized propeller with high wear resistance.`
- `The motor shaft is supported in lubricated-for-life, maintenance-free ball bearings.`
- `The shaft is sealed on the medium side by means of a high quality mechanical seal, which is independent of direction of rotation.`
- `The oil chamber is filled with lubricating oil (oil change is not necessary).`
- 电机：`Three phase squirrel cage motor.`；`Rated voltage: 400 V 3~ 50 Hz / 460 V 3~ 60 Hz.`；`Other voltages available on request.`；`Insulation class F = 155 °C / 311 °F, Protection type IP68.`；`Temperature of the medium for continuous operation: + 40 °C / 104 °F.`
- 电机监测：`All motors are fitted with temperature monitors that switch off the motor in the case of excessive temperatures. The sensors must be correctly wired into the control panel.`
- 密封监测：`The DI electrode carries out the seal monitoring function and signals the ingress of moisture by means of a special electronic device.`
- 变频器：`All RW / RCP, when suitably selected, can be used with frequency inverters. Observe the EMC Directive and the installation and operating instructions of the inverter manufacturer!`

### 2.2 结构图零件（§4.2.1 Figure 7，PDF 第 16 页）

`Bracket`（托架）、`Cable inlet`（电缆入口）、`Connection chamber`（接线室）、`Sealing of the motor chamber`（电机室密封）、`Stator`（定子）、`Bracket with shackle`（带卸扣的吊环/支架）、`Stainless steel covering (option)`（不锈钢盖，选配）、`Mechanical seal`（机械密封）、`Propeller boss`（桨叶轮毂）、`Propeller`（螺旋桨/叶轮）、`Shaft unit with rotor and bearings`（带转子和轴承的轴单元）、`SD ring`（Solids-Deflection-Ring，固体偏转环/自清洁环）。

- **材质信息边界**：英文/中文 IOM 均只写“耐磨叶轮”“不锈钢盖（选配）”“A4-70 不锈钢螺钉”“转轴/轴承/机械密封”等结构名称，**未给叶轮、壳体、轴、密封副的具体材质牌号或硬度**；不得从 ABS XFP、Sulzer J、Wilo 或其他型号推算。
- 本手册 §4.2.1 的 RW 400/650 结构图**未列齿轮箱**（齿轮箱仅出现在中文版更宽系列的 RW 750/900/RCP 800 等结构图）；不要把齿轮箱故障写成 RW 400/650 的部件。

### 2.3 变频器运行（§4.3，PDF 第 18 页）

- `Explosion-proof motors must be equipped with thermistors (PTC temperature sensors).`
- `Machines designated as Ex machines may never, without exception, be operated using a mains frequency that is greater than the maximum of 50 Hz or 60 Hz as indicated on the nameplate.`
- `Machines that are not designated as Ex machines may only be operated using the mains frequency indicated on the nameplate. Greater frequencies can be used but only after consulting with and receiving permission from the Sulzer manufacturing plant.`
- `The lowest frequency must be set so that it is not falling below 25 Hz.`
- `The maximum frequency must be set so the rated power of the motor is not exceeded.`
- 在临界电缆长度/电压区使用变频器必须配 sinus filters（Figure 9，PDF 第 18 页）；EMC 规范必须遵守。
- **冲突提示**：中文 2026 版 §6.4 写 `最低频率设置不得低于30 Hz。`，与英文 2023 版 `25 Hz` 不一致；见 A3，不得自行采用其中一个当型号阈值。

## 3. 电气连接、旋转方向与密封监测（§5.7，PDF 第 31–36 页）

- 电源：`The voltage stated on the nameplate of the pump must correspond to that of the mains.`；`The power supply cable must be protected by an adequately dimensioned slow-blow fuse corresponding to the rated power of the unit.`
- 启动方式：`The only method of starting allowed is that specified in chapter 1.6 Technical data or on the nameplate. If you want to use other starting methods please consult the manufacturer.`
- 若无标准控制箱：`In the case where a control panel is not supplied as standard the unit must only be operated with a motor protection switch with overload relay and thermal sensors connected.`
- 热保护回路：`The thermal monitoring circuit (F1) must be wired into the motor contactors in such a manner that a manual reset is required.`
- 温度限制开关允许切换能力（§5.7.2 表）：`Operating voltage...AC 100 V to 500 V ~`；`Rated voltage AC 250 V`；`Rated current AC cos φ = 1.0 2.5 A`；`Rated current AC cos φ = 0.6 1.6 A`；`Max. switching current at IN 5.0 A`。
- 软启动（选配）：`For units > 15 kW we recommend the use of a soft starter.`；`The units must be connected DOL when used with soft starters.`（注：RW 400/650 表中最大 P2 为 12.0 kW；手册仍给通用 5.7.3 条款。）
- 旋转方向（§5.7.4，PDF 第 34 页）：`The direction of rotation (propeller rotation) is correct if the propeller when viewed from the rear over the motor housing rotates in a clockwise manner (see arrow). This applies to all versions of the RW / RCP!`
- 改变旋转方向（§5.7.5，PDF 第 35 页）：`If the direction of rotation is incorrect then this is altered by changing over two phases of the power supply cable in the control panel. The direction of rotation should then be rechecked.`；`Changing direction of rotation must only be carried out by a qualified person.`
- 多条设备同一控制柜：`If a number of units are connected to a single control panel then each unit must be individually checked.`
- DI 密封监测（§5.7.6，PDF 第 35–36 页）：`The standard versions of the units are fitted as standard with DI seal monitors which monitor the state of the sealing.`；`In order to integrate the DI electrode into the control panel it is necessary to fit a Sulzer DI module and connect it in accordance with the wiring diagram`；`If the DI seal monitor is activated the unit must be immediately taken out of service. Please contact your Sulzer Service Centre.`；`Running the pump with the thermal and/or moisture sensors disconnected will invalidate any related warranty claims.`
- DI 模块（CA 461）：`Electronic amplifier for 50/60 Hz 110 - 230 V AC (CSA) (Part No.: 1 690 7010) / 18 - 36 V DC (CSA) (Part No.: 1 690 7011)`；`Maximum relay contact loading: 2 Ampere`；`The Sulzer DI module must be located outside of the hazardous location.`；FM 60 Hz 危险区油室 DI 须接本安回路（FM 3650）。
- 重要限制：`RW / RCP mixers with Ex d IIB T4 approval are not equipped with a DI in the oil chamber.`（§1.4）；不能把 DI 说成所有防爆版本的油室标配。

## 4. 运行与维护（§6.1、§7.2、§7.3，PDF 第 37–40 页）

### 4.1 运行类型（§6.1，PDF 第 37 页）

- `Operation within the directly aerated area is not allowed!`
- `The units must work fully submerged in the fluid. During operation no air should be drawn in by the propeller. Ensure that there is a smooth medium flow. The unit should not vibrate heavily when in operation.`
- `Uneven flow formation and vibrations can occur if:`
  - `Over-active mixing in small tanks (only for RW).`
  - `Prevention of free inflow or outflow in the area of the flow ring if fitted (only for RW). Changing the position or direction of the mixer may assist.`
  - `Prevention of free inflow or outflow in the area of the guide cone (only for RCP).`
- 图 31（有曝气条件下的安装示例）只标 `min. 0,5 B` 与 `min. H`（B=池宽，H=水深），**未给最小淹没深度的单一数值**；安装时须结合 §1.7 尺寸与现场池型确认。
- 运行中若出现非均匀流态/明显振动，手册在 §6.1 和 §7.2.1 都要求停机检查；不要把“振动/流态差”直接等价为某一部件损坏。

### 4.2 维护周期与监测（§7.2、§7.3，PDF 第 38–40 页）

- §7.2：`The inspection period is determined by the type of usage of the units, but should however not exceed one year.`
- §7.3 每月（规定）：`Cleaning and inspection of the power and control circuit cables.`；`In particular, fibrous materials must be removed.`；`These must be checked for scratches, fissures, bubbles or crushing.`；`Damaged power and control circuit cables must be replaced in all cases.`
- §7.3 每月（建议）：`Check the current consumption at the amp meter.`；`With normal operation the current consumption is constant; occasional current fluctuations result from the constitution of the material being mixed.`；`If the current consumption is too high for a longer period during normal operation please contact your local Sulzer Service Centre.`
- §7.3 每 3 个月（规定）：`Cleaning and inspection of the shackles and the lifting equipment.`；`Lift the unit out of the tank and clean it.`；`Lifting equipment like hoists, shackles, wire ropes and wire clamps etc. must undergo a visual examination at regular intervals for wear and corrosion.`；`Worn or damaged parts should be replaced.`
- §7.3 每 3 个月：`Inspection of the propeller and the SD ring (Solids-Deflection-Ring).`；`The propeller should be inspected carefully. The propeller might show spots of rupture and wear due to strongly abrasive or aggressive mixing material. In both cases the flow formation is reduced considerably and the propeller must be replaced. The solids deflection ring must also be checked. If wear of scoring is visible on the propeller boss these parts must be replaced as well.`
- §7.3 每 6 个月（建议）：`Insulation resistance check.`；`Within the scope of the maintenance work the insulation resistance of the motor winding should be measured every 4,000 hours, and/or at least once a year. If the proper insulation resistance level is not reached, moisture might have got into the motor.`；`The unit must be taken out of operation and may not be started again. Please contact your local Sulzer Service Centre.`（**手册未给绝缘电阻的具体 MΩ 阈值**，不得套用 XFP 的 5 MΩ 等数值。）
- §7.3 每 6 个月：`Functional testing of the monitoring devices.`；`In the scope of the maintenance measures functional testing of all monitoring devices must be carried through every 4,000 hours and/or at least once a year.`；测试前须冷却至环境温度，并在控制箱断开监测装置连线，用欧姆表在各电缆端测量。
- §7.3 每年（建议）：`Checking of the tightening torques of the screws and nuts.`

## 5. §7.2.1 Faults 原文全文（PDF 第 38 页）

> 这是本手册唯一的故障章节。原文是项目符号列表，不是 `Fault | Cause | Fix` 表；下列原文按 PDF 第 38 页逐字抄录（仅合并 PDF 换行）。

In addition to the maintenance and inspection tasks described in section 7.3 Inspection and maintenance intervals an urgent check of the unit and installation should be carried out if heavy vibrations develop or uneven flow patterns occur.

Possible causes:

- Minimum liquid coverage of the RW propeller is not present.
- Aeration in the RW propeller area.
- Wrong direction of rotation of the propeller.
- Propeller is damaged.
- Restriction to the free inflow or outflow in the area of the RW flow ring.
- Restriction to the free inflow or outflow in the area of the RCP inflow cone.
- Parts of the installation, such as bracket or coupling parts, have become defective or loose.

In these cases the unit should be immediately switched off and inspected. If no fault can be found, or the fault remains after it has apparently been corrected, the unit should be left switched off. The same applies also where the current overload in the control panel regularly trips, where the DI seal monitor or the temperature sensors in the stator are activated. We recommend that in such cases you contact the local Sulzer Service Centre.

### 5.1 故障章节逐条中文翻译（项目翻译，非官方）

- 引导句：除第 7.3 节“检查与维护周期”所述的维护检查任务外，如果出现剧烈振动或流态不均，应立即对机组和安装进行紧急检查。
- 可能原因：
  1. RW 螺旋桨的最小液体覆盖不足（浸没不足）。
  2. RW 螺旋桨区域存在曝气。
  3. 螺旋桨旋转方向错误。
  4. 螺旋桨损坏。
  5. RW 导流圈区域的自由流入或流出受阻。
  6. RCP 流入锥区域的自由流入或流出受阻。
  7. 安装构件（如托架或耦合件）已损坏或松动。
- 通用处置：出现这些情况应立即停机并检查；若找不到故障，或看似纠正后故障仍存在，应保持停机；控制箱电流过载频繁跳闸、DI 密封监测或定子温度传感器动作时同样适用；建议联系当地 Sulzer Service Centre。

## 6. 关键空白与不得推算项（给 B/C 的硬边界）

- **无结构化故障表**：§7.2.1 只有 7 条可能原因 + 统一处置；不含逐原因 `Fix` 列，也不含故障代码/报警代码表。
- **未给数值**：pH、密度上限、粘度、含固率、最大颗粒/纤维尺寸、最大启动次数/h、温度传感器动作温度、绝缘电阻合格值（MΩ）、轴承/密封具体型号、材质牌号、油量（英文版）。以上一律不得从其他 Sulzer/ABS 系列、Flygt、Wilo 或其他品牌推算。
- **油量**：英文 2023 版未给；中文 2026 版 §9.4 给出 RW 400/RCP 400 第一密封腔 0.80 L、第二密封腔 0.04 L（双机封版）；RW 650/RCP 500 为 1.20 L / 0.04 L；油规格 `液压 VG32 HLP-D，零件编号 11030021`。该数据为**中文新版补充**，是否采用由主审决定。
- **维护周期**：中文 2026 版 §9.5 另给首次检查 3 个月、基本检查每年、定期检查每 8000 h 或 2 年、基本检修每 30000 h 或 6 年、全面检修约 10 年；英文 2023 版只给 §7.3 的分项周期。两者不是逐条冲突，但版本不同，B 若引用须注明版本。
- **中文版独有/更宽范围**：RW 750/900、RW 480、RW 400 LW、RW 550 DM、RW 650 LW、RCP 800、SB-KA 均不在本 line；不得把这些型号的功率、齿轮箱、材质或故障写进 RW 400/650。

## 7. 中文 2026 版关键交叉核对原文（仅参考，不作为英文 quote）

- §1.3：`连续运行状态下，介质最高温度不得超过 = 40 °C/104 °F.`；`潜没深度最大为 20 m / 65 ft`；`Ex h db IIB T4级的RW/RCP系列设备在密封腔中没有DI泄漏传感器。`；`RW400/650/750/900和RCP400/500/800系列设备FM防爆型(NEC500)的可选配置在密封腔中可设一个特别DI泄漏传感器。`
- §6.1：`绝缘等级F =155 °C/311 °F，防护等级IP68。`；`额定电压：400V 3～50Hz / 460V 3～60Hz。`
- §6.4：`最低频率设置不得低于30 Hz。`
- §7.9.5：`从电机后端向前端看，正确的叶轮旋转方向应该为顺时针方向（见下图箭头所示）。这适用于所有型号的RW/RCP和SB-KA.`
- §9.2.1 故障（7 条）：`叶轮的淹没深度不够。`；`叶轮附近存在曝气区。`；`叶轮旋转方向错误。`；`叶轮损坏。`；`RW搅拌器导流圈附近过流（来流和出流）不畅。`；`RCP回流泵导流圈附近过流（来流和出流）不畅。`；`安装构件（如安装托架、耦合装置等）被损坏或已松动。`
- §9.4 注油量：`RW 400 / RCP 400 0.80 / 0.04`；`RW 650 / RCP 500 1.20 / 0.04`（单位 L；第二密封腔为双机封版本）；`规格: 液压 VG32 HLP-D. 零件编号.: 11030021.`
- §9.5 检修周期：`首次检查 最近三个月后。`；`基本检查 每年一次。`；`定期检查 每8000小时运行时间或每2年。`；`基本检修 每30000小时运行时间或每6年，以先到的时间为准。`；`全面检修 根据设备部件（尤其是电缆和水力部件）的状况，建议在10年后进行全面检修。`

## 8. 英文 2023 版 vs 中文 2026 版差异汇总（详见 A3）

1. VFD 最低频率：英文 25 Hz vs 中文 30 Hz。
2. FM 防爆油室 DI：英文写 FM 认证 RW 400/650 与 RCP 400/500 `are equipped with a DI in the oil chamber`；中文写 FM 可选配置可设油室 DI。两者在“标配/选配”上措辞不同。
3. 绝缘等级：英文 §4.1 与铭牌图写 F，铭牌图例写 `Insul. Cl.H`；中文 §6.1 写 F。英文内部图例与正文不一致。
4. 50 Hz 表 Ex 列：英文 `Ex d IIB T4` 列全空白；中文标 `Ex h db IIB T4` 为 ○（选配）。
5. ATEX 标记写法：英文 `ATEX II 2G Ex db IIB T4 Gb`、铭牌 `II 2G Ex h db IIB T4 Gb`；中文 §1.3 写 `ATEX II 2Gk Ex h db IIB T4`。
6. 油品更换：英文 §4.1 `oil change is not necessary`；中文 §9.3–9.4 给排油/加油步骤与注油量（新版补充）。
7. 型号与文件范围：英文只覆盖 RW 400/650 + RCP 400/500（42 页）；中文 6006183-07 覆盖 RW 400/650/750/900、LW/DM、RW 480、RW 550、RCP 400/500/800、SB-KA（44 页），不能把中文版更宽型号表并入本 line。
8. 中文 §9.2.1 故障列表去掉英文 r1/r2 的 “RW” 限定，改用通用“叶轮”；英文更具体，本摘录以英文适用对象为准（见 A2）。

## 9. 收尾复核（2026-12-26，A 区；不删改上文摘录、quote 与页码）

### A1 复核卡

- 复核范围：既有主源英文 Original Instructions `6006546-03 (07.2023)`（42 页）与中文交叉版 `6006183-07 (04.2026)`（44 页）保持不变；本轮追查现行官方 TDS/样本，核对材质、轴/螺旋桨/密封材质、泄漏/温度传感器、绝缘、ATEX、允许介质温度/密度/pH/粘度、安装型式、重量/功率。
- 本轮实际取得（官方直链，均已下载/读取文本并核对页数/日期）：
  1. **RW 400 TDS（50 Hz，英文）**：`https://www.sulzer.com/en/-/media/files/products/submersible-mixers/submersible-mixer-type-abs-rw/technical-data-sheets/rw_400_tds.pdf`，2 页，页脚印 `50Hz en 07.2025`，PDF 元数据 `2025-07-23`；本地副本 `C:\Users\31315\AppData\Local\Temp\abs_rw400_650_ng\rw400_tds_en.pdf`（167,207 bytes）。
  2. **RW 650 TDS（50 Hz，英文）**：`https://www.sulzer.com/en/-/media/files/products/submersible-mixers/submersible-mixer-type-abs-rw/technical-data-sheets/rw_650_tds.pdf`，2 页，页脚印 `50Hz en 07.2025`，PDF 元数据 `2025-07-23`；本地副本 `...\rw650_tds_en.pdf`（228,526 bytes）。
  3. **RW 400 / RW 650 中文 TDS（50 Hz）**：`https://www.sulzer.com/zh-cn/-/media/files/products/submersible-mixers/submersible-mixer-type-abs-rw/technical-data-sheets/rw_400_tds.pdf`（页脚 `23.05.2022`）、`.../rw_650_tds.pdf`（页脚 `01.07.2021`）；用于版本交叉核对，不替代英文 2025 TDS。
  4. **RW 400 TDS 60 Hz（英文）**：`https://www.sulzer.com/en/-/media/files/products/submersible-mixers/submersible-mixer-type-abs-rw/technical-data-sheets/rw_400_60hz_tds.pdf`；只做 60 Hz 性能/材质交叉核对，未作为主源；RW 650 60 Hz TDS 本轮未下载。
  5. **官方样本 `E10336 en 10.2024`**（`Mixing solutions Submersible mixers type ABS RW 200–650`，8 页）：`https://www.sulzer.com/en/-/media/files/products/submersible-mixers/submersible-mixer-type-abs-rw/brochures/submersiblemixerstypeabs_rw200650_e10336.pdf`，页脚 `E10336 en 10.2024, Copyright © Sulzer Ltd 2024`，PDF 元数据 `2024-10-30`；本地副本 `...\rw400_650_brochure_en.pdf`（1,080,423 bytes）。只作现行官方 ATEX/FM/CSA 口径和系列范围交叉核对，不是本 line 完整说明书，不拼版。
  6. 官方产品页（英文中国站/中文站）：`https://www.sulzer.com/en/china/shared/products/submersible-mixer-type-abs-rw`、`https://www.sulzer.com/zh-cn/shared/products/submersible-mixer-type-abs-rw`；中文页写“危险场所 ATEX（Ex II 2G Ex h db IIB T4 Gb）、FM 和 CSA 可供选择”。
- 主源是否变更：**否**。TDS（2 页）与样本（8 页）是现行官方技术数据表/营销样本，不能替代 42 页 Original Instructions，也不改 6 条 cause_key 和 quote。

### A2 差异逐行清单（TDS/样本 vs 主源）

| 项目 | 主源/2026 中文交叉版 | 2025 TDS / 2024 样本（或中文 TDS） | 差异/结论 |
|---|---|---|---|
| 故障表/6 条 cause_key | 英文 §7.2.1（p38）7 条 Possible causes，本 line 取 RW 相关 6 条 r1–r5、r7 | TDS 无故障表；样本无故障表 | 无可比故障行；6 条 cause_key 与 quote 全部不变 |
| 材质（EC 铸铁） | 主手册只给“耐磨叶轮/不锈钢盖选配/A4-70 螺钉”，无牌号 | TDS p2：电机壳 `EN-GJL-250, painted`；滑动支架 RW400 `EN-GJL-250/EN-GJS-400-18 painted, polyamide`、RW650 `EN-GJS-400-18 painted, polyamide`；电机轴 `Stainless steel 1.4021 (AISI 420)`；叶轮 `1.4571 (AISI 316Ti)`；紧固件 `1.4401 (AISI 316)` | **补充**：官方 TDS 首次给出完整牌号，但属 TDS 而非主手册；是否写入条目/材质字段由主审决定，不自行改 quote |
| 材质（CR 不锈钢） | 同上 | TDS p2：电机壳 `1.4404 (AISI 316L)`；滑动支架 `1.4408 / polyamide (CF-8M)`；电机轴 `1.4404 (AISI 316L)`；叶轮 `1.4571 (AISI 316Ti)`；紧固件 `1.4401 (AISI 316)` | 同上；EC/CR 两版均列，不把 CR 当标配 |
| 轴 / 螺旋桨 / 密封 | 主手册无牌号、无密封材质 | TDS p1：Propeller 2- or 3-blade axial；shaft sealing：Mechanical seal `Silicon carbide / Silicon carbide`；O-rings and lip seals `NBR`；选配 seals in viton、double MS；Solids deflection ring 保护机械密封 | **补充**：SiC/SiC 机封、NBR O 圈/唇封为选配丁腈/氟胶；不推导到其他部位 |
| 泄漏监测 DI | 英文 §1.3：Ex d IIB T4 无油室 DI；FM 认证 RW 400/650 与 RCP 400/500 带油室 DI；中文 §1.3：FM 可选配置可设油室 DI | TDS p1：`DI system with a sensor in the oil chamber (not in Ex version) and connection chamber`；样本 p2 写 ATEX/FM/CSA 可选，未逐项写 DI | **冲突/表述差异**：TDS 笼统写“非防爆版有油室 DI”，英文 IOM 写 FM 防爆带油室 DI，中文 IOM 写 FM 可选；三者不能统一，保留原文待主审裁决 |
| 温度监测 | 英文主手册只写 thermal sensors/DI、未给动作温度；中文 §6.1 未给动作温度 | TDS p1：`Thermal sensors in the stator which open at 140 °C`；中文 TDS：“温度达140 °C时自动断开”；样本 p3 写 stator insulation class F（155°C），未写动作值 | **补充**：TDS 给 140°C 动作值；属 TDS 口径，是否进入条目/阈值由主审决定，不反写主手册 quote |
| 绝缘等级 | 英文 §4.1 与铭牌图写 F，铭牌图例写 `Insul. Cl.H`；中文 §6.1 写 F | 英文 2025 TDS 与中文 TDS 均写 `insulation class F (155 °C)` | **冲突未解**：TDS 不写 H；不能消除英文铭牌图例 `H` 与正文 `F` 矛盾，仍以铭牌为准 |
| ATEX 标记 | 英文 §1.3 `ATEX II 2G Ex db IIB T4 Gb`，英文 p13 铭牌 `II 2G Ex h db IIB T4 Gb`；中文 §1.3 `ATEX II 2Gk Ex h db IIB T4` | 2024 样本 p2：`Certification for ATEX (Ex II 2G Ex h db IIB T4 Gb), FM and CSA available as an option`；中文官网产品页同；TDS 只写 `Options: Explosion-proof version`，无 ATEX 标记 | **差异**：现行 2024/2025 官方口径支持 `2G Ex h db`（与英文铭牌一致），但中文 IOM 多 `k`；仍不自行统一，不改条目 |
| 允许介质温度/潜没 | 英文 §1.3/§6.1：连续运行介质 ≤40°C，最大潜没 20 m（中文同） | TDS p1：`Maximum allowable temperature of the medium for continuous operation is 40 °C`，`max. submergence 20 m` | 一致；无新增阈值 |
| 密度/pH/粘度/含固率 | 主手册未给 | 2025 TDS、2024 样本均未给 pH/密度/粘度/含固率（TDS 仅给 40°C 与 20 m） | 仍空白，不推算；保持原边界 |
| 安装型式 | 英文 §6.1 四种安装（4a–4d）；支架/方形导杆、bracket、coupling；附件 lifting hoop 等 | TDS p1：`integrally casted installation bracket for attachment on a square guide tube`；`Different versions with a bracket for vertical angle adjustment and / or a flow ring`；Accessories：lifting hoop、vertical angle adjustment、vibration damper、vortex shield | 无新增安装型式；TDS 只确认方形导杆+角度调节/导流圈选件，不能新增 4e 或把附件当安装型式 |
| 重量 | 英文 IOM p13：RW400 `96/107 kg`；RW650 `155/173/182/200/214/232 kg`；中文 IOM 同 | 英文 TDS p1：RW400 `92 kg`（无导流环）/`106 kg`（带导流环）；RW650 `150/180/200 kg`（无）/`168/198/218 kg`（带）；中文 TDS：RW400 `96/102 kg`；RW650 同英文 TDS | **冲突**：三套重量不一致（IOM 96/107、TDS 92/106、中文 TDS 96/102；650 IOM 155–232 vs TDS 150–218）；不写死重量，以铭牌/到货配置为准，交主审 |
| 功率/电流/转速 | 英文 IOM p13：RW400 4021–24 `3.0 kW / 9.2 A / 702 rpm`，4031–33 `4.0 kW / 10.7 A / 680 rpm`，eff 71.5/71.2，pf 0.65/0.74；RW650 6531–33 `5.0/7.5/10.0 kW`、`18.1/24.4/31.9 A`、`470/462/470 rpm`、eff 70.4/72.2/75.1、pf 0.56/0.61/0.60 | 2025 TDS：RW400 `3.0/4.0 kW`、`9.3/10.9 A`、`703/680 rpm`、eff 71.5/71.2、pf 0.65/0.74；RW650 `5.0/7.5/10.0 kW`、`18.2/24.5/32.0 A`、`470/462/470 rpm`、eff 70.4/72.2/75.1、pf 0.56/0.61/0.60 | **微小差异**：TDS 电流/转速与 IOM 略有 0.1 A/1 rpm 差（650 10 kW 32.0 vs 31.9 A）；不用于 cause/阈值；额定值以铭牌为准；不修改主源数据 |
| 导流环/型号范围 | 主源 50 Hz 基本型号 4021–4024、4031–4033、6521–6525、6531–6533；flow ring 为选配变体 | TDS p1 另列 flow ring 水力编号 4041–4053*/6541–6553*（对应不同 P_P，仍配 3/4/5/7.5/10 kW 电机；如 6553* 6.2 kW 配 10 kW 电机）；样本 p7 是 RW 200–650 全系列汇总（最大 11 kW 50Hz / 13 kW 60Hz、最大流量 0.83/0.92 m³/s、桨径 185–650 mm），不是 RW400/650 单型值 | 不新增型号；`6553*` 是带导流环的水力编号/变体，是否在 TDS 口径下视为“650 系列带导流环变体”由主审决定；样本全系列汇总数据不得写进 RW400/650 |
| 轴承/维护 | 主手册：终身润滑、免维护；无油脂/轴承型号 | TDS p1：`All bearings are lubricated-for-life and maintenance-free, with a calculated lifetime of more than 100 000 h`；样本 p3 同 | 一致；TDS 仍不给轴承型号/润滑脂，仍不推算 |
| 60 Hz | 主源 60 Hz：4021–4024 3.5/4.6 kW（480V 8.7/10.3 A，858/841 rpm）；6521–6522、6531–6535；电压 460 V | RW400 60 Hz TDS：4021–4024 3.5/4.6 kW、480V 8.7/10.3 A、858/841 rpm、eff 76.0/77.5、pf 0.68/0.74；材质同 50Hz；介质 40°C、潜没 20m、绝缘 F、温度 140°C | 基本一致；TDS 写 480 V 与 IOM 460 V 的标注差异只记录；不新增 650 60Hz 未取项 |

### A3 疑点与边界

1. 目前官方 TDS（2025-07）给出材质/密封/温度传感器等完整数据，但原主手册（2023 英文、2026 中文）没有；本轮不修改任何 cause_key/quote。主审可决定是否在 B 区/后续条目中引用 TDS（需标 `type: manual` 或新增来源并走校验），或仅留作 A 区证据。
2. TDS 温度传感器 140°C 与“热保护动作温度”是否可直接写入条目，需主审确认；TDS 只写 thermal sensors in stator open at 140°C，未区分 PTC/PT100 选配（TDS 选项写 PTC or PT 100），也未给 DI 动作电阻。
3. 重量/电流等小差异不构成故障原因；条目/阈值不应引用 TDS 数值，现场以铭牌/随机文件为准。
4. 密度/pH/粘度/含固率、最大颗粒/纤维、最大启动次数、绝缘电阻阈值、DI 动作电阻、油量（英文主源）仍空白；TDS 也未补。中文 2026 IOM 油量 0.80/0.04 L、1.20/0.04 L 只作中文版补充，不纳入英文 quote。
5. 本系列无其他年份完整说明书；官方 2025 TDS 与 2024 样本已下载核对，未取得更新版完整 IOM（仍以 2023 英文 42 页为主源）。
6. 未解决疑点交主审：① 是否将 TDS 材质/密封/140°C 作为条目补充（不改变现有 6 条 cause_key）；② ATEX `2Gk` vs `2G Ex h db` 是否在条目注记；③ FM 油室 DI 冲突（英文 IOM 标配 / 中文 IOM 选配 / TDS 非防爆版有）；④ 重量三套数据取舍；⑤ 绝缘 F/H 仍以铭牌为准不做统一。

### A4 A 实际改动文件

- `references/manuals/abs-rw400-650-ng.md`（仅追加本“收尾复核”段，原文与 quote 未改）
- 其他：`子agent交接/共享施工单-abs-rw400-650-ng-收尾.md`（填写【A 区】与【C 区】；未改第 0 节及他区）
- 新增案例：`references/cases/sulzer-jiangxinzhou-rw6553-propeller-break-2006.md`（跨型号 L2 旁证，详见 C 区）
- 临时下载：`C:\Users\31315\AppData\Local\Temp\abs_rw400_650_ng\rw400_tds_en.pdf`、`rw650_tds_en.pdf`、`rw400_650_brochure_en.pdf`