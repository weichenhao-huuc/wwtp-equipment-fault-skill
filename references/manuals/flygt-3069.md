# Flygt 3069 安装、运行和维护手册摘录（英文原文 + 项目中文翻译）

- 文档：Flygt 3069 Installation, Operation, and Maintenance Manual，文档号 885842_25.0（68 页，英文）
- 原文链接：https://ilpa.com.tr/admin/PICS/webfiles/885842_250_en_US_2024_08_IOM3069.pdf
- 来源性质：第三方水处理公司网站托管的 Xylem Flygt 英文 PDF 全文；不是 Xylem 官网链接，下载日期 2026-12-25。
- 摘录日期：2026-12-25
- 说明：原文为英文。本文件保留第 7 章 Troubleshooting 的英文原文，并附项目中文翻译；中文翻译不是 Xylem 官方中文版，仅用于中文检索、追问和条目字段。`validate.py` 校验的 `quote` 一律使用英文原文。
- 适用：Flygt 3069 系列（手册第 3 章 Products included 列出 3069.060、3069.0701、3069.0901、3069.160、3069.170、3069.180、3069.1901、3069.760、3069.7701、3069.8901；覆盖 D/F/M/N 液压，具体型号按现场铭牌核对）。本手册不覆盖 3085、3102、3127、3153 等其他 Flygt N 系列型号。

## 3.2 Sensors and monitoring equipment（原文摘录）

- The stator incorporates three thermal contacts connected in series that activate the alarm and stops the pump at overtemperature
- The thermal contacts open at 125°C (257°F) or 140°C (284°F). For more information, see Technical Reference on page 61.
- Ex-approved pumps must have thermal contacts connected to the control panel.
- The sensors must be connected to either the MiniCAS II monitoring equipment or an equivalent equipment.
- The monitoring equipment must be of a design that makes automatic restart impossible.

Optional sensors:

FLS FLS is a miniature float switch for detection of liquid in the stator housing. Due to its design it is best suited for pumps in a vertical position. The FLS sensor is installed in the bottom of the stator housing.

## 7 Troubleshooting（第 59–62 页，英文原文）

### 7.1 Electrical troubleshooting

Follow these guidelines when troubleshooting:

- Disconnect and lock out the power supply except when conducting checks that require voltage.
- Make sure that no one is near the unit when the power supply is reconnected.
- When troubleshooting electrical equipment, use the following:
  – Universal instrument multimeter
  – Test lamp (continuity tester)
  – Wiring diagram

### 7.2 The pump does not start

| Cause | Remedy |
| --- | --- |
| An alarm signal has been triggered on the control panel. | Check that: • The impeller rotates freely. • The sensor indicators do not indicate an alarm. • The overload protection is not tripped. |
| The pump does not start automatically, but can be started manually. | Check that: • The start level regulator is functioning. Clean or replace if necessary. • All connections are intact. • The relay and contactor coils are intact. • The control switch (Man/Auto) makes contact in both positions. Check the control circuit and functions. |
| The installation is not receiving voltage. | Check that: • The main power switch is on. • There is control voltage to the start equipment. • The fuses are intact. • There is voltage in all phases of the supply line. • All fuses have power and that they are securely fastened to the fuse holders. • The overload protection is not tripped. • The motor cable is not damaged. |
| The impeller is stuck. | Clean: • The impeller • The sump in order to prevent the impeller from clogging again. If the problem persists, then contact a sales or authorized service representative. Always state the serial number of the product, see Product Description on page 12. |

### 7.3 The pump does not stop when a level sensor is used

| Cause | Remedy |
| --- | --- |
| The pump is unable to empty the sump to the stop level. | Check that: • There are no leaks from the piping and/or discharge connection. • The impeller is not clogged. • The non-return valve(s) are functioning properly. • The pump has adequate capacity. For information: Contact a sales or authorized service representative. |
| There is a malfunction in the level-sensing equipment. | • Clean the level regulators. • Check the functioning of the level regulators. • Check the contactor and the control circuit. • Replace all defective items. |
| The stop level is set too low. | Raise the stop level. If the problem persists, then contact a sales or authorized service representative. Always state the serial number of the product, see Product Description on page 12. |

### 7.4 The pump starts-stops-starts in rapid sequence

| Cause | Remedy |
| --- | --- |
| The pump starts due to back-flow which fills the sump to the start level again. | Check that: • The distance between the start and stop levels is sufficient. • The non-return valve(s) work(s) properly. • The length of the discharge pipe between the pump and the first non-return valve is sufficiently short. |
| The self-holding function of the contactor malfunctions. | Check: • The contactor connections. • The voltage in the control circuit in relation to the rated voltages on the coil. • The functioning of the stop-level regulator. • Whether the voltage drop in the line at the starting surge causes the contactor's self-holding malfunction. If the problem persists, then contact a sales or authorized service representative. Always state the serial number of the product, see Product Description on page 12. |

### 7.5 The pump runs but the motor protection trips

| Cause | Remedy |
| --- | --- |
| The motor protection is set too low. | Set the motor protection according to the data plate and if applicable the cable chart. |
| The impeller is difficult to rotate by hand. | • Clean the impeller. • Clean out the wet well. • Check that the impeller is correctly trimmed. |
| The drive unit cannot receive full voltage on all three phases. | • Check the fuses. Replace fuses that have tripped. • If the fuses are intact, then notify a certified electrician. |
| The phase currents change, or they are too high. | Contact a sales or authorized service representative. |
| The insulation between the phases and ground in the stator is defective. | 1. Use an insulation tester. Use a 1000 VDC insulation and continuity tester to check that the insulation between the phases, and between any phase and ground, is > 5 megohms. 2. If the insulation is less, then do the following: Contact a sales or authorized service representative. |
| The density of the pumped fluid is too high. | Make sure that the maximum density is 1100 kg/m³ (9.2 lb/US gal) • Change to a more applicable pump • Contact a sales or authorized service representative. |
| There is a malfunction in the overload protection. | Replace the overload protection. If the problem persists, then contact a sales or authorized service representative. Always state the serial number of the product, see Product Description on page 12. |

### 7.6 The pump delivers too little or no water

| Cause | Remedy |
| --- | --- |
| The impeller rotates in the wrong direction. | • If it is a 3-phase pump, then transpose two phase leads. • If it is a 1-phase pump, then do the following: Contact a sales or authorized service representative. |
| One or more of the valves are set in the wrong positions. | • Reset the valves that are set in the wrong position. • Replace the valves, if necessary. • Check that all valves are correctly installed according to media flow. • Check that all valves open correctly. |
| The impeller is difficult to rotate by hand. | • Clean the impeller. • Clean out the sump. • Check that the impeller is properly trimmed. |
| The pipes are obstructed. | To ensure a free flow, clean out the pipes. |
| The pipes and joints leak. | Find the leaks and seal them. |
| There are signs of wear on the impeller, pump, and casing. | Replace the worn parts. |
| The liquid level is too low. | • Check that the level sensor is set correctly. • Depending on the installation type, add a means for priming the pump, such as a foot valve. If the problem persists, then contact a sales or authorized service representative. Always state the serial number of the product, see Product Description on page 12. |

## 中文翻译（项目翻译，非 Xylem 官方中文版）

### 7.2 泵不启动

| 原因 | 处置 |
| --- | --- |
| 控制柜面板上有报警信号。 | 检查：叶轮能否自由转动；传感器指示是否有报警；过载保护是否未跳闸。 |
| 泵不会自动启动，但能手动启动。 | 检查：启动液位调节器是否正常，必要时清洁或更换；所有接线是否完好；继电器和接触器线圈是否完好；控制开关（手动/自动）在两个位置是否都接通。检查控制回路和功能。 |
| 装置没有收到电压。 | 检查：主电源开关是否合上；启动设备是否有控制电压；保险丝是否完好；供电线路三相是否都有电压；所有保险丝是否带电并牢固固定在保险丝座中；过载保护是否未跳闸；电机电缆是否损坏。 |
| 叶轮卡住。 | 清理叶轮和集水井，防止叶轮再次堵塞。如果问题仍存在，联系销售或授权服务代表，并提供铭牌序列号。 |

### 7.3 使用液位传感器时泵不停止

| 原因 | 处置 |
| --- | --- |
| 泵无法把集水井抽到停止液位。 | 检查：管道和/或排出连接是否无泄漏；叶轮是否未堵塞；止回阀是否正常；泵的能力是否足够（容量不足时联系销售或授权服务代表）。 |
| 液位检测设备故障。 | 清洁液位调节器；检查液位调节器功能；检查接触器和控制回路；更换所有损坏件。 |
| 停止液位设得太低。 | 调高停止液位。如果问题仍存在，联系销售或授权服务代表并提供序列号。 |

### 7.4 泵快速循环启停

| 原因 | 处置 |
| --- | --- |
| 泵因回流而启动，回流把集水井重新灌到启动液位。 | 检查：启动液位和停止液位之间的距离是否足够；止回阀是否正常；泵与第一个止回阀之间的排出管长度是否足够短。 |
| 接触器自保持功能失灵。 | 检查：接触器接线；控制回路电压与线圈额定电压是否匹配；停止液位调节器功能；启动冲击时线路电压降是否导致接触器自保持失灵。问题仍存在时联系销售或授权服务代表并提供序列号。 |

### 7.5 泵运行但电机保护跳闸

| 原因 | 处置 |
| --- | --- |
| 电机保护整定值设得太低。 | 按铭牌（如适用，并按电缆表）设置电机保护。 |
| 用手盘叶轮很困难。 | 清理叶轮；清理集水井；检查叶轮是否修整正确。 |
| 驱动单元三相无法收到全电压。 | 检查保险丝，更换已跳闸的保险丝；保险丝完好则通知持证电工。 |
| 相电流变化，或电流过高。 | 联系销售或授权服务代表。 |
| 定子相间和对地绝缘损坏。 | 用绝缘测试仪，以 1000 V DC 兆欧表检查相间及任意相对地绝缘是否 > 5 MΩ；低于此值则联系销售或授权服务代表。 |
| 输送液体密度过高。 | 确认最大密度为 1100 kg/m³；改用更适用的泵，或联系销售或授权服务代表。 |
| 过载保护装置本身故障。 | 更换过载保护；问题仍存在时联系销售或授权服务代表并提供序列号。 |

### 7.6 泵输送水量太小或不出水

| 原因 | 处置 |
| --- | --- |
| 叶轮转向错误。 | 三相泵互换两根相线；单相泵联系销售或授权服务代表。 |
| 一个或多个阀门位置不对。 | 把位置不对的阀门复位；必要时更换阀门；按介质流向检查所有阀门是否装对；检查所有阀门是否开到位。 |
| 用手盘叶轮很困难。 | 清理叶轮；清理集水井；检查叶轮是否修整正确。 |
| 管道堵塞。 | 清理管道，保证流通顺畅。 |
| 管道和接头泄漏。 | 找出泄漏并密封。 |
| 叶轮、泵和泵壳有磨损迹象。 | 更换磨损零件。 |
| 液位太低。 | 检查液位传感器设定是否正确；按安装型式增加引水措施，例如底阀。问题仍存在时联系销售或授权服务代表并提供序列号。 |