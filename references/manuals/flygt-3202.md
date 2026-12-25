# Flygt 3202 安装、运行和维护手册摘录（英文原文 + 项目中文翻译）

- 文档：Flygt 3202 Installation, Operation, and Maintenance Manual
- 文档号 / 版本：`894445_22.0_en-US_2013-11_IOM.3202`（手册末页版权：© 2012 Xylem Inc）
- 页数：72 页（PDF）/ 手册印刷页 1–70
- 语言：英文（en-US）
- 原文链接：https://www.manualslib.com/manual/1307031/Flygt-3202.html
- 托管方：ManualsLib（第三方说明书库，收录 Xylem 原版 72 页 PDF 的在线版）
- 摘录日期：2026-12-25
- 说明：原文为英文。本文件只摘录项目会引用的条文，非全文；中文翻译不是 Xylem 官方中文版，仅用于中文检索、追问和条目字段。`validate.py` 校验的 `quote` 一律使用英文原文。
- 页码换算：PDF 页 = 手册印刷页 + 2（如印刷页 63 = PDF 第 65 页）。
- 适用：Flygt 3202 系列（手册第 46 页冷却液用量列出的 16 个型号：3202.090/.095/.180/.185/.350/.390/.660/.670 与 3202.800/.810/.820/.830/.840/.850/.860/.870；具体型号按现场铭牌核对）。其中 3202.350/.390 在技术规格书中为 Hard-Iron™ Chopper 切割型，但本 IOM 故障表为全系列共用。本手册不覆盖其他 Flygt 系列。

## 产品描述与型号线索（PDF 第 13–18 页、第 46 页 / 印刷页 11–16、44）

PDF 第 13 页（Product Description → Pump design）：

- "The pump is submersible, and driven by an electric motor."
- "The product is intended for moving wastewater, sludge, raw and clean water."
- "In explosive or flammable environments, only use Ex- or MSHA-approved products."
- "Do NOT use the pump in highly corrosive liquids."
- Pressure class：LT = Low head，MT = Medium head，HT = High head，SH = Super high head。

PDF 第 14 页（Parts 表）：

- "Impeller：N-impeller, a semi-open, two-vane impeller"
- "Inspection chamber：Equipped with an FLS10 leakage sensor to prevent damages to the motor"
- "Seal housing：Includes a coolant that lubricates and cools the seals; the housing acts as a buffer between the pumped fluid and the electric motor"
- "Motor：Squirrel-cage induction motor"（另见第 69 页 Motor data）

PDF 第 17 页（Approvals → Product approvals for hazardous locations）：

- "Pump：" 下列型号：`3202.090`、`3202.095`、`3202.390`、`3202.670`、`3202.810`、`3202.830`、`3202.850`、`3202.870`
- "EN approval for cable entry: • Certificate number: INERIS 02ATEX9008 U"
- 防爆批准：ATEX / IECEx / FM（Class I Div. 1 Group C and D；Class II Div. 1 Group E, F and G；Class III Div. 1）

PDF 第 46 页（Fill with coolant → Quantity）：

- "Quantity: approximately • 5.9 L (6.2 qt.) without cooling jacket • 25 L (26.4 qt.) with cooling jacket, versions 3202.090/.095/.180./185/.350/.390/.660/.670 • 41 L (43.3 qt.) with cooling jacket, versions 3202.800/.810/.820/.830/.840/.850/.860/.870"

## 监控设备与传感器（PDF 第 15、35–36 页 / 印刷页 13、33–34）

PDF 第 15 页（Monitoring equipment）：

- "The stator incorporates three thermal contacts connected in series that activate the alarm and stops the pump at overtemperature"
- "The thermal contacts open at 140°C (285°F)."
- "Ex-approved pumps must have thermal contacts connected to the control panel."
- "The sensors must be connected to either the MiniCAS II monitoring equipment or an equivalent equipment."
- "If optional sensors are installed it is recommended to use MAS 711 as monitoring equipment or equivalent equipment."
- "The monitoring equipment must be of a design that makes automatic restart impossible."
- "The pump is supplied with an inspection sensor FLS 10 for sensing the presence of any liquid in the inspection chamber."
- 选配传感器：Thermistor；FLS（"FLS is a miniature float switch for detection of liquid in the junction box."）；Pt 100；VIS 10（"VIS 10 is a vibration sensor located in the junction box. It measures vibrations in one direction."）。

PDF 第 36 页（Sensor type 表，Measured value / Fault values）：

- Thermal contact："0-3 ohm, unless the wires are very long."；故障值："An infinite value (open circuit) indicates either high temperature or a fault (a wire is broken or there is a bad contact in a connector)."
- Thermistor："Resistance at normal temperature: • 50-100 ohm (150-300 ohm for three in a series)."；"Above the tripping point, TRef, the resistance increases dramatically to several Kohm."
- Pt 100 sensor："• 100 ohm at 0ºC (32ºF) • 107.79 ohm at room temperature (20ºC, 68ºF) • 138.5 ohm at 100ºC (212ºF)"；"The resistance increases with 0.385 ohm for each degree centigrade."；"Never connect the Pt 100 transducer to a voltage higher than 2.5 V."
- Float switch (FLS)："Resistance. 2 sensor variants: FLS: • Normal: 1530 ohm • Alarm: 330 ohm FLS-10: • Normal: 1200 ohm • Alarm: 430 ohm"
- VIS 10："Current, 4-20 mA"；故障值 "> 20 mA"

## 起动前的绝缘检查与报警处置（PDF 第 42、49 页 / 印刷页 40、47）

PDF 第 42 页（Start the pump）：

- "1. Remove the fuses or open the circuit breaker, and check that the impeller can be rotated freely."
- "2. Conduct insulation test phase to ground. To pass, the value must exceed 5 megohms."
- "3. Check that the monitoring equipment works."
- "4. Start the pump."
- "Make sure that the rotation of the impeller is correct."

PDF 第 49 页（Service in case of alarm）：

| Service item | Alarm source | Action |
| --- | --- | --- |
| Mechanical seal | FLS10 | Replace with new seal units. |
| (inspection chamber leak) | The thermistor/Thermal contact | 1. Drain the fluid in the inspection chamber. Fill with new coolant if necessary. 2. Check the freezing point (lower than -13°C or 9°F). Check the inspection chamber again after one week of operation. If leakage has occurred: 1. Drain the fluid. 2. Change the mechanical seal unit. 3. Replace with new coolant. |
| (overload) | The overload protection | 1. Check the coolant level (pump with cooling jacket). 2. Check the start and stop levels. Check that the impeller can rotate freely. |

## 冷却液（PDF 第 44–46 页 / 印刷页 42–44）

PDF 第 46 页（Fill with coolant）：

- "Use a coolant that is a mixture of 70% water and 30% monopropylene glycol."
- "Clean water with an anti-corrosive is an acceptable coolant when there is no risk of freezing."
- 注意：本系列密封腔/检查腔使用 coolant（冷却液），不是油；本手册没有油室、油位或换油章节。

## 应用限值（PDF 第 69 页 / 印刷页 67）

PDF 第 69 页（Technical Reference → Application limits）：

- Liquid temperature："40°C (104°F) maximum"；"Warm-liquid version (only with cooling jacket): 70°C (158°F) maximum"；"Ex-approved pumps: 40°C (104°F) maximum"
- Liquid density："1100 kg/m³ (9.2 lb per US gal) maximum"
- pH of the pumped media (liquid)："5.5–14"
- Depth of immersion："20 m (65 ft) maximum"
- "For P- and S-installations without cooling jacket, the pump can be operated only when the sump level is at least 10 mm above the stator housing."

PDF 第 69 页（Motor data）：

- Motor type："Squirrel-cage induction motor"；Frequency："50 or 60 Hz"；Supply："3-phase"
- Starting method："• Direct on-line • Star-delta • Soft starter"
- "Maximum starts per hour 30 evenly spaced starts per hour"
- Code compliance："IEC 60034-1"；Voltage variation without overheating："±10%"；Voltage imbalance tolerance："2%"；Stator insulation class："H (180°C [360°F])"

## 7 Troubleshooting（PDF 第 65–68 页 / 手册印刷页 63–66，英文原文）

> 原文说明：本章 5 个现象小节在手册中**未印节号**；为满足 A2 `cause_key` 规则，本文件按第 7 章内出现顺序编号为 7.1–7.5：7.1 The pump does not start；7.2 The pump does not stop when a level sensor is used；7.3 The pump starts-stops-starts in rapid sequence；7.4 The pump runs but the motor protection trips；7.5 The pump delivers too little or no water。

PDF 第 65 页（Troubleshooting 引言）：

DANGER: Personal injury hazard. Troubleshooting a live control panel exposes personnel to hazardous voltages. Electrical troubleshooting must be done by a qualified electrician. Failure to follow these instructions will result in serious personal injury, death, and/or property damage.

Follow these guidelines when troubleshooting:

- Disconnect and lock out the power supply except when conducting checks that require voltage.
- Make sure that no one is near the pump when the power supply is reconnected.
- When troubleshooting electrical equipment, use the following:
  – Universal instrument multimeter
  – Test lamp (continuity tester)
  – Wiring diagram

### 7.1 The pump does not start

| Cause | Remedy |
| --- | --- |
| An alarm signal has been triggered on the control panel. | Check that: • The impeller rotates freely. • The sensor indicators do not indicate an alarm. • The overload protection is not tripped. If the problem still persists: Contact the local sales and service representative. |
| The pump does not start automatically, but can be started manually. | Check that: • The start level regulator is functioning. Clean or replace if necessary. • All connections are intact. • The relay and contactor coils are intact. • The control switch (Man/Auto) makes contact in both positions. Check the control circuit and functions. |
| The installation is not receiving voltage. | Check that: • The main power switch is on. • There is control voltage to the start equipment. • The fuses are intact. • There is voltage in all phases of the supply line. • All fuses have power and that they are securely fastened to the fuse holders. • The overload protection is not tripped. • The motor cable is not damaged. |
| The impeller is stuck. | Clean: • The impeller • The sump in order to prevent the impeller from clogging again. |

Always state the serial number of your product, see Product Description (page 11).

### 7.2 The pump does not stop when a level sensor is used

| Cause | Remedy |
| --- | --- |
| The pump is unable to empty the sump to the stop level. | Check that: • There are no leaks from the piping and/or discharge connection. • The impeller is not clogged. • The non-return valve(s) are functioning properly. • The pump has adequate capacity. For information: Contact the local sales and service representative. |
| There is a malfunction in the level-sensing equipment. | • Clean the level regulators. • Check the functioning of the level regulators. • Check the contactor and the control circuit. • Replace all defective items. |
| The stop level is set too low. | Raise the stop level. |

Always state the serial number of your product, see Product Description (page 11).

### 7.3 The pump starts-stops-starts in rapid sequence

| Cause | Remedy |
| --- | --- |
| The pump starts due to back-flow which fills the sump to the start level again. | Check that: • The distance between the start and stop levels is sufficient. • The non-return valve(s) work(s) properly. • The length of the discharge pipe between the pump and the first non-return valve is sufficiently short. |
| The self-holding function of the contactor malfunctions. | Check: • The contactor connections. • The voltage in the control circuit in relation to the rated voltages on the coil. • The functioning of the stop-level regulator. • Whether the voltage drop in the line at the starting surge causes the contactor's self-holding malfunction. |

Always state the serial number of your product, see Product Description (page 11).

### 7.4 The pump runs but the motor protection trips

| Cause | Remedy |
| --- | --- |
| The motor protection is set too low. | Set the motor protection according to the data plate and if applicable the cable chart. |
| The impeller is difficult to rotate by hand. | • Clean the impeller. • Clean out the sump. • Check that the impeller is properly trimmed. |
| The drive unit is not receiving full voltage on all three phases. | • Check the fuses. Replace fuses that have tripped. • If the fuses are intact, notify a certified electrician. |
| The phase currents vary, or they are too high. | Contact the local sales and service representative. |
| The insulation between the phases and ground in the stator is defective. | 1. Use an insulation tester. With a 1000 V DC megger, check that the insulation between the phases and between any phase and ground is > 5 megohms. 2. If the insulation is less: Contact the local sales and service representative. |
| The density of the pumped fluid is too high. | Make sure that the maximum density is 1100 kg/m3 (9.2 lb/US gal) • Change the impeller, or • Change to a more suitable pump. • Contact the local sales and service representative. |
| There is a malfunction in the overload protection. | Replace the overload protection. |

Always state the serial number of your product, see Product Description (page 11).

### 7.5 The pump delivers too little or no water

| Cause | Remedy |
| --- | --- |
| The impeller rotates in the wrong direction. | • If it is a 3-phase pump, transpose two phase leads. • If it is a 1-phase pump: Contact the local sales and service representative. |
| One or more of the valves are set in the wrong positions. | • Reset the valves that are set in the wrong position. • Replace the valves, if necessary. • Check that all valves are correctly installed according to media flow. • Check that all valves open correctly. |
| The impeller is difficult to rotate by hand. | • Clean the impeller. • Clean out the sump. • Check that the impeller is properly trimmed. |
| The pipes are obstructed. | Clean out the pipes to ensure a free flow. |
| The pipes and joints leak. | Find the leaks and seal them. |
| There are signs of wear on the impeller, pump, and casing. | Replace the worn parts. |
| The liquid level is too low. | • Check that the level sensor is set correctly. • Depending on the installation type, add a means for priming the pump, such as a foot valve. |

Always state the serial number of your product, see Product Description (page 11).

## 中文翻译（项目翻译，非 Xylem 官方中文版）

### 7.1 泵不启动

| 原因 | 处置 |
| --- | --- |
| 控制柜面板已触发报警信号。 | 检查：叶轮能否自由转动；传感器指示是否未显示报警；过载保护是否未跳闸。若问题仍然存在：联系当地销售或服务代表。 |
| 泵不能自动启动，但可以手动启动。 | 检查：启动液位调节器是否工作，必要时清洁或更换；所有接线是否完好；继电器和接触器线圈是否完好；控制开关（手动/自动）在两个位置是否都接通。检查控制回路和功能。 |
| 装置没有收到电压。 | 检查：主电源开关是否合上；启动设备是否有控制电压；熔断器是否完好；供电线路三相是否都有电压；所有熔断器是否带电并牢固固定在熔断器座上；过载保护是否未跳闸；电机电缆是否损坏。 |
| 叶轮卡住。 | 清理：叶轮；集水井（防止叶轮再次堵塞）。 |

联系或报修时始终提供产品序列号，见第 11 页产品描述。

### 7.2 使用液位传感器时泵不停止

| 原因 | 处置 |
| --- | --- |
| 泵无法把集水井抽到停止液位。 | 检查：管道和/或排出连接是否无泄漏；叶轮是否未堵塞；止回阀是否正常工作；泵的能力是否足够。需要了解信息时：联系当地销售或服务代表。 |
| 液位检测设备故障。 | 清洁液位调节器；检查液位调节器功能；检查接触器和控制回路；更换所有损坏件。 |
| 停止液位设得太低。 | 调高停止液位。 |

联系或报修时始终提供产品序列号，见第 11 页产品描述。

### 7.3 泵快速循环启停（启动-停止-启动）

| 原因 | 处置 |
| --- | --- |
| 泵因回流而启动，回流把集水井重新灌到启动液位。 | 检查：启动液位和停止液位之间的距离是否足够；止回阀是否正常工作；泵与第一个止回阀之间的排出管长度是否足够短。 |
| 接触器自保持功能失灵。 | 检查：接触器接线；控制回路电压与线圈额定电压的关系；启停液位调节器功能；启动冲击时线路电压降是否导致接触器自保持失灵。 |

联系或报修时始终提供产品序列号，见第 11 页产品描述。

### 7.4 泵在运行但电机保护跳闸

| 原因 | 处置 |
| --- | --- |
| 电机保护整定值设得太低。 | 按铭牌（如适用，并按电缆表）设置电机保护。 |
| 用手盘叶轮很困难。 | 清理叶轮；清理集水井；检查叶轮是否修整正确。 |
| 驱动单元三相没有收到全电压。 | 检查熔断器，更换已动作的熔断器；熔断器完好则通知持证电工。 |
| 相电流不一致或过高。 | 联系当地销售或服务代表。 |
| 定子相间和对地绝缘损坏。 | 1. 用绝缘测试仪，以 1000 V DC 兆欧表检查相间及任意相对地绝缘是否 > 5 MΩ。2. 若绝缘低于该值：联系当地销售或服务代表。 |
| 输送液体的密度过高。 | 确认最大密度为 1100 kg/m³（9.2 lb/US gal）；更换叶轮，或改用更合适的泵，或联系当地销售或服务代表。 |
| 过载保护装置本身故障。 | 更换过载保护。 |

联系或报修时始终提供产品序列号，见第 11 页产品描述。

### 7.5 泵出水量太少或不出水

| 原因 | 处置 |
| --- | --- |
| 叶轮转向错误。 | 三相泵：互换两根相线；单相泵：联系当地销售或服务代表。 |
| 一个或多个阀门位置不对。 | 把位置不对的阀门复位；必要时更换阀门；按介质流向检查所有阀门是否安装正确；检查所有阀门是否都能正常开启。 |
| 用手盘叶轮很困难。 | 清理叶轮；清理集水井；检查叶轮是否修整正确。 |
| 管道堵塞。 | 清理管道，保证流通顺畅。 |
| 管道和接头泄漏。 | 找出泄漏并密封。 |
| 叶轮、泵和泵壳有磨损迹象。 | 更换磨损零件。 |
| 液位太低。 | 检查液位传感器设定是否正确；按安装型式增加引水措施，例如底阀。 |

联系或报修时始终提供产品序列号，见第 11 页产品描述。

## 项目备注（非原文）

- 本手册为英文 IOM `894445_22.0_en-US_2013-11_IOM.3202`（72 页）。ManualsLib 收录的在线版不带可下载 PDF 原件；逐页文本来自 ManualsLib 页面，文档号/版本/版权取自 PDF 第 72 页页脚。
- 第 46 页冷却液用量列出的型号为 3202.090/.095/.180/.185/.350/.390/.660/.670 与 3202.800/.810/.820/.830/.840/.850/.860/.870（16 个）；第 17 页防爆批准列表为 3202.090/.095/.390/.670/.810/.830/.850/.870（8 个）。技术规格书 883455_6.0（第三方托管，仅作对照，不作故障表来源）列 14 个型号，比 IOM 少 .840/.850，多出 .350/.390 的 Chopper 分类说明；另见 3202 零件清单（Flygt 3202 Parts List，https://www.pompdirect-onderdelen.nl/uploads/downloads/flygt-n3202-onderdelenlijst.pdf，仅作对照）：其水力部件分组把 3202.350/390/840/850 合在 F_（MT/HT/SH）液压组下，提示 .840/.850 可能也是 F（Chopper）型；两处列表差异与 .840/.850 归类见 A3 疑点。
- 3202 为 N 泵 + F 泵合册：IOM 故障表为全系列共用，未按 N/F 拆表；Xylem 官方 N 3202 产品页另提到 "Chopper ring for wastewater applications with long fibers and other hard-to-pump solids" 为可选项，不能据此改写本 IOM 故障表。
- 本手册的密封腔/检查腔工作介质为 coolant（70% 水 + 30% 丙二醇），不是油；全手册无油室、油位、换油内容。
- 第 7 章各节未印节号，本文件按章 7 内出现顺序编号 7.1–7.5（见上）。