# Hach pHD 模拟式差分 pH/ORP 传感器用户手册摘录（英文原版，04/2025 Edition 6）

- 文档：`pHD Analog Differential pH/ORP Sensors` User Manual（封面标题；多语合订本）
- 原厂/品牌：Hach（哈希）
- 封面文档号：`DOC343.97.80076`（官方 PDF 文件名 `DOC3439780076_6ed.pdf`）
- 版次/日期：`04/2025, Edition 6`
- 语言：多语种合订本（英文、法文、西班牙文、葡萄牙文、中文、日文、韩文、泰文）；本摘录只取英文部分（PDF p1–p25，印刷页同号；PDF 共 190 页）
- 官方 PDF 直链：https://cdn.hach.com/7FYZVWYB/at/r4npbp8v9wkcm5jp8vnfh/DOC3439780076_6ed.pdf
- 摘录日期：2026-12-30
- 来源性质：Hach 官方域名 cdn.hach.com 公开下载的原厂完整 User Manual PDF（`official_pdf`）。
- 说明：本文件摘录英文封面、目录、规格、安全信息、安装、操作、校准、维护、第 6 章故障排查及第 7 章备件/附件，非全文；`quote` 一律取本文件英文原文，`validate.py` 校验 `quote` 以本文件原文去空白后子串匹配。第 6 章含 6.1 Intermittent data、6.2 Test the pH sensor、6.3 Test the ORP sensor、6.4 Diagnostics/Test menu（表 4）、6.5 Error list（表 5，19 行）、6.6 Warning list（表 6，21 行）、6.7 Event list（表 7）。表 5/表 6 为“信息/描述/处置”三列表；6.1 是校准期间数据日志不写数的说明，6.2/6.3 是校准失败后的传感器检查步骤，6.4 是诊断菜单，6.7 是事件日志，均不单独作为故障原因行；表 6 的 `Temperature is out of range.` 处置单元格原表空白，照录并注明。
- 覆盖边界：只收 **Hach pHD Analog Differential pH/ORP 传感器本体**（pH 玻璃过程电极/参比系统/盐桥/标准室液、ORP 金或铂过程电极、NTC 300 Ω 温度元件、传感器电缆与连接器、传感器本体；手册实际所列的 pH/ORP 模块 `LXZ525.99.D0003`、sc digital gateway `6120500` 只作传感器到控制器的信号转接接口，不把控制器主机当传感器本体；盐桥、标准室液、凝胶粉、校准缓冲液/ORP 标准液、安装硬件/护套/插入式带球阀安装件等按手册第 7 章列为耗材/附件）。不并入 SC200/SC1000/SC4500 等控制器或变送器主机、pH/ORP 变送器、便携式/实验室/笔式 pH 计、余氯/浊度/电导率/COD/氨氮等其他分析仪、独立清洗系统、采样泵/采样系统、PLC/控制柜、加药装置、调节阀；控制器仅作报警显示、诊断菜单、输出保持和通知查看的人机界面背景，控制器主机故障/继电器/通信报警不并入。
- 主源选择理由：Hach 官方 cdn.hach.com 的 `DOC343.97.80076`（04/2025 Edition 6）是完整 User Manual，英文部分 25 页，含第 6.5 节表 5 Error list（19 条错误信息/阈值/处置）与第 6.6 节表 6 Warning list（21 条警告/阈值/处置），并有 6.2/6.3 万用表检查步骤、第 5 章维护和第 7 章备件清单，可逐行核对。未选 Hach pHD sc 数字差分传感器 `DOC023.98.80683`（04/2025 Edition 2）是因为实际下载到的该版为精简 Installation Manual（英文仅 p3–p14），正文明确另供 expanded user manual，且无故障/错误表；本轮不拼版，不改用其规格阈值。备选 WTW SensoLyt 700 IQ F `ba77084e01`（01/2015，31 页）虽有第 7 章故障排查和第 9 章消息代码，但结构为电极支架+选配组合电极、故障行更少，未选、未拼入本摘录。

## 1. 用途、原理与成套组成（PDF p3–p5、p8）

- 产品定位原文（p5）：`This sensor is designed to work with a controller for data collection and operation. Different controllers can be used with this sensor. This document assumes sensor installation and use with an SC4500 Controller. To use the sensor with other controllers, refer to the user manual for the controller that is used.`
- 传感器型式（p5 图 1）：`Insertion`（可在不停工艺流情况下拆装）、`Convertible`（管道三通或敞口水池浸没）、`Sanitary`（2 英寸卫生三通）、`Convertible—LCP type`。手册未给出各型式的订货号与全部尺寸组合，不自行编造型号-型式映射。
- 测量原理/结构（p3、p6、p8）：pH 传感器为差分式玻璃过程电极（p6 安全提示明确 `The process electrode at the pH sensor tip has a glass bulb, which can break.`），ORP 传感器为金或铂过程电极（p6：`The gold or platinum process electrode at the tip of the ORP sensor has a glass shank (hidden by the salt bridge), which can break.`）；传感器内设标准室液和盐桥（p16 可更换盐桥和标准室液；p24 备件列 PEEK/Ryton/LCP/PPS 盐桥），带 NTC 300 Ω 温度元件；传感器为模拟信号，经 SC Controller 内的 pH/ORP 模块或外接 sc digital gateway 转为数字信号（p8：`The sensor module converts the analog signal from the sensor to a digital signal.`；`The digital gateway converts the analog signal from the sensor to a digital signal.`）。
- 湿部件材质（p3）：`PEEK or PPS Polyphenylensulfid (PVDF) body, glass process electrode, titanium ground electrode and FKM/FPM O-ring seals`；可选耐 HF 玻璃过程电极时为 `316 stainless steel ground electrode and perfluoroelastomer wetted O-rings`。
- 传感器电缆（p3）：pHD 为 5 芯加 2 屏蔽，6 m（20 ft）；LCP 型为 5 芯加 1 屏蔽，3 m（10 ft）。控制器/仪表电缆与延长距离以 p3 的 transmission distance 为准，不套用其他品牌。
- 校准方式（p4）：`1- or 2-point automatic or manual`。pH 用 1/2 点缓冲液自动或手动校准（p11–13），ORP 用 1 点手动校准（p13–14）。手册列缓冲液 pH 4/7/10、DIN 19267（1.09/4.65/6.79/9.23/12.75）、NIST（4.00/6.00/9.00），ORP 200 mV/600 mV 标准液（p11、p24）。
- 第 7 章所列传感器侧耗材/附件（p24–25）：pH 4/7/10 缓冲液（500 mL，2283449/2283549/2283649）、ORP 200 mV/600 mV 标准液（25M2A1001-115/25M2A1002-115）；PEEK/Ryton/LCP/PPS 盐桥及标准室液 `25M1A1025-115`、凝胶粉 `25M8A1002-101`；pH/ORP 模块 `LXZ525.99.D0003`、sc digital gateway `6120500`；卫生/卡箍/流通/插入/浸没安装硬件及传感器护套（PEEK `1000F3374-002`、PPS `1000F3374-003`）。具体安装硬件是否计入整机组成由主审裁定，不把选配当标配。

## 2. 主要参数与安全提示（PDF p3–p4、p6、p10–p16）

- 量程：pH 传感器 `-2 to 14 pH`（括号 `or 2.00 to 14.00`；脚注 1 说明多数 pH 应用在 2.5–12.5，宽量程玻璃电极在该范围工作良好，低于 2 或高于 12 需联系厂家）；ORP 传感器 `-1500 to +1500 mV`。
- 分辨率：pH 传感器 `±0.01 pH`；ORP 传感器 `±0.5 mV`（原文标为 Resolution，照录，不改写为精度/重复性）。手册未单列线性度、重复性、响应时间 t90/t99、防护等级 IP 等参数，不自行补造。
- 温度：工作温度 `5 to 105 °C (23 to 221 °F)`；储存温度 `4 to 70 °C (40 to 152 °F), 0 to 95% relative humidity, non-condensing`；温度元件 `NTC 300 Ω thermistor`；温度补偿 `Automatic from -10 to 105 °C (14.0 to 221 °F) with NTC 300 Ω thermistor, Pt 1000 Ω RTD, or Pt 100 Ω RTD temperature element, or manually fixed at a user-entered temperature`。
- 压力/流速：最大流速 `3 m/s (10 ft/s) maximum`；压力限值 `6.9 bar at 105 °C (100 psi at 221 °F)`。
- 传输距离：`100 m (328 ft) maximum`；加接线盒 `1000 m (3280 ft) maximum with a termination box`。
- 安装要求（p6）：传感器至少 `15° above horizontal` 安装；浸没安装时距曝气池壁至少 `508 mm (20 inches)`、浸入工艺液至少 `508 mm (20 inches)`；投入工艺水前取下保护帽并保留；投入前校准。
- 校准提醒/更换提醒默认值（p10 表 2，仅 sc digital gateway 连接菜单）：`Last calibration` 默认 60 天；`Sensor days` 默认 365 天。二者为控制器里的提醒间隔默认值，不是电极保证寿命/强制更换周期，不写成通用寿命。
- 维护周期（p16 表 3）：清洁传感器——1 年或必要时；更换盐桥——1 年或必要时；校准——按监管机构要求或经验。p16 另说明：清洁后校准失败时，更换盐桥和标准室液；短期停用（超过 1 小时）用 pH 4 缓冲液或蒸馏水装满保护帽保持电极与液接界湿润；长期停用每 2–4 周重复短期存放步骤。
- 安全警示（p4–p6、p15、p24，均按原文）：`Multiple hazards. Only qualified personnel must conduct the tasks described in this section of the document.`；`Explosion hazard. Do not connect or disconnect the instrument unless the environment is known to be non-hazardous.`；`Fluid pressure hazard. Removal of a sensor from a pressurized vessel can be dangerous. Reduce the process pressure to below 7.25 psi (50 kPa) before removal.`；`Chemical exposure hazard. Obey laboratory safety procedures and wear all of the personal protective equipment appropriate to the chemicals that are handled. Refer to the current safety data sheets (MSDS/SDS) for safety protocols.`；`Chemical exposure hazard. Dispose of chemicals and wastes in accordance with local, regional and national regulations.`；`Personal injury hazard. Broken glass can cause cuts. Use tools and personal protective equipment to remove broken glass.`；`The process electrode at the pH sensor tip has a glass bulb, which can break. Do not hit or push on the glass bulb.`；`The gold or platinum process electrode at the tip of the ORP sensor has a glass shank (hidden by the salt bridge), which can break. Do not hit or push on the glass shank.`；`Personal injury hazard. Use of non-approved parts may cause personal injury, damage to the instrument or equipment malfunction.`。
- 安全边界：手册未给出 LOTO 挂牌上锁、有限空间、化学品具体浓度/温度、防爆区域接线步骤、接地电阻等详细条款；A 区只照录手册现有警示，B 阶段按项目规则补适用安全条文，不把外部条文冒充手册原文。

## 3. 故障排查/诊断步骤摘录（PDF p15、p19–p20）

- 阻抗测量（p15 4.4）：`To increase the reliability of the pH measurement system, the controller determines the impedance of the glass electrodes. This measurement is taken every minute. During diagnostics, the pH measurement reading will be on hold for five seconds. If an error message appears, refer to Error list on page 20 for more details.`（原文如此；阻抗功能菜单标 `Impedance status`，只对 pH 传感器）。
- pH 传感器检查（p19 6.2）：校准失败先完成第 5 章维护；传感器放入 pH 7 缓冲液待温度平衡；断开红/绿/黄/黑线，测黄-黑线电阻应 `250 and 350 ohms at approximately 25 ºC`；测红（+）/绿（–）直流 mV 应在 `–50 and + 50 mV`；换 pH 4 或 pH 10 缓冲液，与 pH 7 读数差约 `160 mV`；`If the difference is less than 160 mV, call technical support.`；若 pH 7 读数超出 ±50 mV，手册要求清洁、更换盐桥和标准室液。
- ORP 传感器检查（p19 6.3）：把传感器放入 200 mV ORP 标准液；黄-黑线电阻应 `250 and 350 ohms at approximately 25 ºC`；红（+）/绿（–）直流 mV 应在 `160 and 240 mV`；超出范围联系技术支持。
- 诊断/测试菜单（p20 表 4）：`Diagnostics/Test` 可看 Module information、Sensor information、Last calibration、Calibration history、Reset calibration history（仅服务用）、Impedance status、Sensor signals (or Signals)、Sensor days (or Counter)。该表是诊断菜单说明，不是故障原因表；其 `Sensor days` 计数在更换传感器/盐桥后复位。
- 6.1 Intermittent data（p19）：`During calibration, no data is sent to the data log. Thus, the data log can have areas in which the data is intermittent.` 这是校准期间数据日志不记录的行为说明，不是故障原因，不立故障行。
- 6.7 Event list（p22–23 表 7）：记录 Calibration ready、The calibration is OK、Slope is too high/low、Offset value is too high/low、The calibration failed、The reading is unstable、配置变更、上电、ADC failure、Flash erase、温度高低、各类校准起止等事件；表 7 仅为事件日志/描述，无独立可能原因与处置列，不单独作故障原因行；其中与表 5/表 6 重名的斜率/偏移/ADC 等不重复计行。

## 4. 英文部分原文（PDF p1、p3–p25，逐页照录）

与 `quote` 核对以下方原文为准；表格单元格逐页抽取，原表跨页的 `(continued)` 保留。

### PDF p1 原文

`	ext
DOC343.97.80076
pHD Analog Differential pH/ORP Sensors
04/2025, Edition 6
User Manual
Manuel d'utilisation
Manual del usuario
Manual do Usuário
用户手册
取扱説明書
사용 설명서
คู่มือผู้ใช้
`

### PDF p3 原文

`	ext
Table of Contents
1 Specifications on page 3
2 General information on page 4
3 Installation on page 6
4 Operation on page 8
5 Maintenance on page 15
6 Troubleshooting on page 19
7 Replacement parts and accessories on page 24
Section 1 Specifications
Specifications are subject to change without notice.
The product has only the approvals listed and the registrations, certificates and declarations officially
provided with the product. The usage of this product in an application for which it is not permitted is
not approved by the manufacturer.
Specification Details
Dimensions (length/diameter) pHD: 271 mm (10.7 in.)/35 mm (1.4 in.); 1-in. NPT; LCP (liquid crystal polymer):
187 mm (7.35 in.)/51 mm (2 in.); 1-½ in. NPT
Weight 316 g (11 oz)
Pollution degree 2 
Overvoltage category I
Protection class III
Altitude 2000 m (6562 ft) maximum
Operating temperature 5 to 105 °C (23 to 221 °F)
Storage temperature 4 to 70 °C (40 to 158 °F), 0 to 95% relative humidity, non-condensing
Wetted materials PEEK or PPS Polyphenylensulfid (PVDF) body, glass process electrode, titanium
ground electrode and FKM/FPM O-ring seals
Note: The pH sensor with optional HF-resistant glass process electrode has 316 stainless steel
ground electrode and perfluoroelastomer wetted O-rings.
Measuring range pH sensor: -2 to 14 pH 1 (or 2.00 to 14.00)
ORP sensor: -1500 to +1500 mV
Sensor cable pHD: 5-conductor (plus 2 shields), 6 m (20 ft); LCP: 5-conductor (plus 1 shield),
3 m (10 ft)
Components Corrosion-resistant materials, fully-submersible
Resolution pH sensor: ±0.01 pH
ORP sensor: ±0.5 mV
Maximum flow rate 3 m/s (10 ft/s) maximum
Pressure limit 6.9 bar at 105 °C (100 psi at 221 °F)
Transmission distance 100 m (328 ft) maximum
1000 m (3280 ft) maximum with a termination box
Temperature element NTC 300 Ω thermistor for automatic temperature compensation and analyzer
temperature readout
1 Most pH applications are in the 2.5 to 12.5 pH range. The pHD Differential pH sensor with the
wide-range glass process electrode operates very well in this range. Some industrial
applications require accurate measurement and control below 2 or above 12 pH. In these
special cases, please contact the manufacturer for further details.
English   3
`

### PDF p4 原文

`	ext
Specification Details
Temperature compensation Automatic from -10 to 105 °C (14.0 to 221 °F) with NTC 300 Ω thermistor, Pt
1000 Ω RTD, or Pt 100 Ω RTD temperature element, or manually fixed at a user-
entered temperature
Calibration methods 1- or 2-point automatic or manual
Sensor interface Modbus RTU from sc digital gateway or pH/ORP module
Certifications Listed by ETL (US/Canada) for use in Class 1, Division 2, Groups A, B, C, D,
Temperature Code T4 - Hazardous Locations with Hach SC Controller.
Conforms to: CE, UKCA, FCC, ISED, ACMA, KC, CMIM, NM
Section 2 General information
In no event will the manufacturer be liable for damages resulting from any improper use of product or
failure to comply with the instructions in the manual. The manufacturer reserves the right to make
changes in this manual and the products it describes at any time, without notice or obligation.
Revised editions are found on the manufacturer’s website.
2.1 Safety information
The manufacturer is not responsible for any damages due to misapplication or misuse of this product
including, without limitation, direct, incidental and consequential damages, and disclaims such
damages to the full extent permitted under applicable law. The user is solely responsible to identify
critical application risks and install appropriate mechanisms to protect processes during a possible
equipment malfunction.
Please read this entire manual before unpacking, setting up or operating this equipment. Pay
attention to all danger and caution statements. Failure to do so could result in serious injury to the
operator or damage to the equipment.
If the equipment is used in a manner that is not specified by the manufacturer, the protection
provided by the equipment may be impaired. Do not use or install this equipment in any manner
other than that specified in this manual.
2.1.1 Use of hazard information
D A N G E R 
Indicates a potentially or imminently hazardous situation which, if not avoided, will result in death or serious injury.
W A R N I N G 
Indicates a potentially or imminently hazardous situation which, if not avoided, could result in death or serious
injury.
C A U T I O N 
Indicates a potentially hazardous situation that may result in minor or moderate injury.
N O T I C E 
Indicates a situation which, if not avoided, may cause damage to the instrument. Information that requires special
emphasis.
2.1.2 Precautionary labels
Read all labels and tags attached to the instrument. Personal injury or damage to the instrument
could occur if not observed. A symbol on the instrument is referenced in the manual with a
precautionary statement.
4   English
`

### PDF p5 原文

`	ext
This symbol, if noted on the instrument, references the instruction manual for operation and/or safety
information.
Electrical equipment marked with this symbol may not be disposed of in European domestic or public
disposal systems. Return old or end-of-life equipment to the manufacturer for disposal at no charge to
the user.
2.2 Product overview
This sensor is designed to work with a controller for data collection and operation. Different
controllers can be used with this sensor. This document assumes sensor installation and use with an
SC4500 Controller. To use the sensor with other controllers, refer to the user manual for the
controller that is used.
Optional equipment, such as mounting hardware for the sensor, is supplied with installation
instructions. Several mounting options are available, allowing the sensor to be adapted for use in
many different applications.
2.3 Sensor styles
The sensor is available in different styles. Refer to Figure 1.
Figure 1   Sensor styles
1   Insertion—allows removal without stopping the
process flow
3   Sanitary—for install in a 2-inch sanitary tee
2   Convertible—for a pipe tee or immersion in an open
vessel
4   Convertible—LCP type
English   5
`

### PDF p6 原文

`	ext
Section 3 Installation
3.1 Mounting
W A R N I N G 
Explosion hazard. For installation in hazardous (classified) locations, refer to the instructions and
control drawings in the controller Class 1, Division 2 documentation. Install the sensor according to
local, regional and national codes. Do not connect or disconnect the instrument unless the
environment is known to be non-hazardous.
W A R N I N G 
Explosion hazard. Make sure that the mounting hardware for the sensor has a temperature and
pressure rating sufficient for the mounting location.
C A U T I O N 
Personal injury hazard. Broken glass can cause cuts. Use tools and personal protective equipment to
remove broken glass.
N O T I C E 
The process electrode at the pH sensor tip has a glass bulb, which can break. Do not hit or push on the glass
bulb.
N O T I C E 
The gold or platinum process electrode at the tip of the ORP sensor has a glass shank (hidden by the salt bridge),
which can break. Do not hit or push on the glass shank.
• Install the sensor where the sample that comes into contact with the sensor is representative of
the entire process.
• Refer to Replacement parts and accessories on page 24 for the available mounting hardware.
• Refer to the instructions supplied with the mounting hardware for installation information.
• Install the sensor at least 15° above horizontal.
• For immersion installations, put the sensor at least 508 mm (20 inches) from the aeration basin
wall and immerse the sensor at least 508 mm (20 inches) into the process.
• Remove the protective cap before the sensor is put into the process water. Keep the protective
cap for future use.
• (Optional) If the process water is near the boiling temperature, add gel powder2 to the standard
cell solution in the sensor. Refer to step 2 of Replace the salt bridge on page 16. Do not replace
the salt bridge.
• Calibrate the sensor before use.
For examples of sensors in different applications, refer to Figure 2 and Figure 3.
2 The gel powder decreases the evaporation rate of the standard cell solution.
6   English
`

### PDF p7 原文

`	ext
Figure 2   Mounting examples (1)
1   Sanitary mount 3   Flow-through mount
2   Union mount 4   Flow-through mount—LCP sensor
English   7
`

### PDF p8 原文

`	ext
Figure 3  Mounting examples (2)
1   PVS insertion mount 3   Immersion mount
2   Insertion mount 4   Immersion mount, ball float
3.2 Connect the sensor to an SC Controller
Use one of the options that follows to connect the sensor to an SC Controller:
• Install a sensor module in the SC Controller. Then, connect the bare wires of the sensor to the
sensor module. The sensor module converts the analog signal from the sensor to a digital signal.
• Connect the bare wires of the sensor to an sc digital gateway, then connect the sc digital gateway
to the SC Controller. The digital gateway converts the analog signal from the sensor to a digital
signal.
Refer to the instructions supplied with the sensor module or sc digital gateway. Refer to Replacement
parts and accessories on page 24 for ordering information.
Section 4 Operation
4.1 User navigation
Refer to the controller documentation for the touchscreen description and navigation information.
4.2 Configure the sensor
Use the Settings menu to enter identification information for the sensor and to change options for
data handling and storage.
1. Select the main menu icon, then select Devices. A list of all of the available devices shows.
2. Select the device and select Device menu > Settings.
3. Select an option.
• For sensors connected to a pH/ORP module, refer to Table 1.
8   English
`

### PDF p9 原文

`	ext
• For sensors connected to an sc digital gateway, refer to Table 2.
Table 1  Sensors connected to pH/ORP module
Option Description
Name Changes the name for the device at the top of the
measurement screen. The name is limited to
16 characters in any combination of letters, numbers,
spaces or punctuation.
Sensor S/N Lets the user enter the serial number of the sensor.
The serial number is limited to 16 characters in any
combination of letters, numbers, spaces or punctuation.
Format For pH sensors only—Changes the number of decimal
places that are shown on the measurement screen to
XX.XX (default) or XX.X
Temperature Sets the temperature units to °C (default) or °F.
Temperature element pH sensors—Sets the temperature element for
automatic temperature compensation to PT100,
PT1000 or NTC300 (default). If no element is used, the
type can be set to Manual and a value for temperature
compensation can be entered (default: 25 °C).
ORP sensors—Temperature compensation is not
used. A temperature element can be connected to the
controller to measure temperature.
Filter Sets a time constant to increase signal stability. The
time constant calculates the average value during a
specified time—0 (no effect, default) to 60 seconds
(average of signal value for 60 seconds). The filter
increases the time for the device signal to respond to
actual changes in the process.
Pure H2O compensation For pH sensors only—Adds a temperature-dependent
correction to the measured pH value for pure water with
additives. Options: None (default), Ammonia,
Morpholine or User defined.
For process temperatures above 50 °C, the correction
at 50 °C is used. For user-defined applications, a linear
slope (default: 0 pH/°C) can be entered.
ISO point For pH sensors only—Sets the isopotential point where
the pH slope is independent of temperature. Most
sensors have an isopotential point of 7.00 pH (default).
However, sensors for special applications may have a
different isopotential value.
Data logger interval Sets the time interval for sensor and temperature
measurement storage in the data log—5, 30 seconds,
1, 2, 5, 10, 15 (default), 30, 60 minutes.
Reset to default values Sets the Settings menu to the factory default settings
and resets the counters. All device information is lost.
Table 2  Sensors connected to sc digital gateway
Option Description
Name Changes the name that corresponds to the sensor on
the top of the measurement screen. The name is
limited to 12 characters in any combination of letters,
numbers, spaces or punctuation.
Select sensor Selects the type of sensor (pH or ORP).
English   9
`

### PDF p10 原文

`	ext
Table 2  Sensors connected to sc digital gateway (continued)
Option Description
Format Refer to Table 1.
Temperature Refer to Table 1.
Data logger interval Sets the time interval for sensor and temperature
measurement storage in the data log—5, 10, 15,
30 seconds, 1, 5, 10, 15 (default), 30 minutes, 1, 2, 6,
12 hours.
Alternating current frequency Selects the power line frequency to get the best noise
rejection. Options: 50 or 60 Hz (default).
Filter Refer to Table 1.
Temperature element Refer to Table 1.
Select standard buffer For pH sensors only—Sets the pH buffers used for auto
correction calibration. Options: 4.00, 7.00,
10.00 (default set) or DIN 19267 (pH 1.09, 4.65, 6.79,
9.23, 12.75)
Note: Other buffers can be used if the 1-or 2-point manual
correction is selected for calibration.
Pure H2O compensation Refer to Table 1.
1-,2-,3- or 4-point matrix correction can also be
selected. The 1-,2-,3- or 4-point matrix correction are
compensation methods pre-programmed in the
firmware.
Last calibration Sets a reminder for the next calibration (default:
60 days). A reminder to calibrate the sensor shows on
the display after the selected interval from the date of
the last calibration.
For example, if the date of the last calibration was June
15 and Last calibration is set to 60 days, a calibration
reminder shows on the display on August 14. If the
sensor is calibrated before August 14, on July 15, a
calibration reminder shows on the display on
September 13.
Sensor days Sets a reminder for sensor replacement (default:
365 days). A reminder to replace the sensor shows on
the display after the selected interval.
The Sensor days counter shows on the
Diagnostics/Test > Counter menu.
When the sensor is replaced, reset the Sensor days
counter on the Diagnostics/Test > Counter menu.
Impedance limits Sets the low and high impedance limits for the Active
electrode and Reference electrode.
Reset setup Sets the Settings menu to the factory default settings
and resets the counters. All device information is lost.
4.3 Calibrate the sensor
W A R N I N G 
Fluid pressure hazard. Removal of a sensor from a pressurized vessel can be dangerous. Reduce
the process pressure to below 7.25 psi (50 kPa) before removal. If this is not possible, use extreme
caution. Refer to the documentation supplied with the mounting hardware for more information.
10   English
`

### PDF p11 原文

`	ext
W A R N I N G 
Chemical exposure hazard. Obey laboratory safety procedures and wear all of the personal protective
equipment appropriate to the chemicals that are handled. Refer to the current safety data sheets
(MSDS/SDS) for safety protocols.
C A U T I O N 
Chemical exposure hazard. Dispose of chemicals and wastes in accordance with local, regional and
national regulations.
4.3.1 About sensor calibration
Calibration adjusts the sensor reading to match the value of one or more reference solutions. The
sensor characteristics slowly shift over time and cause the sensor to lose accuracy. The sensor must
be calibrated regularly to maintain accuracy. The calibration frequency varies with the application and
is best determined by experience.
A temperature element is used to provide pH readings that are automatically adjusted to 25 °C for
temperature changes that affect the active and reference electrode. This adjustment can be manually
set by the customer if the process temperature is constant.
During calibration, no data is sent to the data log. Thus, the data log can have areas in which the
data is intermittent.
4.3.2 Change calibration options
For sensors connected to a pH/ORP module, the user can set a reminder or include an operator ID
with calibration data from the Calibration options menu.
Note: This procedure is not applicable to sensors connected to an sc digital gateway.
1. Select the main menu icon, then select Devices. A list of all of the available devices shows.
2. Select the device and select Device menu > Calibration.
3. Select Calibration options.
4. Select an option.
Option Description
Select standard
buffer
For pH sensors only—Sets the pH buffers used for auto correction calibration. Options:
4.00, 7.00, 10.00 (default set), DIN 19267 (pH 1.09, 4.65, 6.79, 9.23, 12.75) or NIST
4.00, 6.00, 9.00 
Note: Other buffers can be used if the 1-or 2-point value calibration is selected for
calibration.
Calibration
reminder
Sets a reminder for the next calibration (default: Off). A reminder to calibrate the sensor
shows on the display after the selected interval from the date of the last calibration.
For example, if the date of the last calibration was June 15 and Last calibration is set to
60 days, a calibration reminder shows on the display on August 14. If the sensor is
calibrated before August 14, on July 15, a calibration reminder shows on the display on
September 13.
Operator ID for
calibration
Includes an operator ID with calibration data—Yes or No (default). The ID is entered
during the calibration.
4.3.3 pH calibration procedure
Calibrate the pH sensor with one or two reference solutions (1-point or 2-point calibration). Standard
buffers are automatically recognized.
1. Put the sensor in the first reference solution (a buffer or sample of known value). Make sure that
the sensor portion of the probe is fully immersed in the liquid (Figure 4).
English   11
`

### PDF p12 原文

`	ext
Figure 4  Sensor in reference solution
2. Wait for the sensor and solution temperature to equalize. This can take 30 minutes or more if the
temperature difference between the process and reference solution is significant.
3. Select the main menu icon, then select Devices. A list of all of the available devices shows.
4. Select the device and select Device menu > Calibration.
5. Select the type of calibration:
Option Description
1-point buffer calibration
(or 1-point auto
correction)
Use one buffer for calibration (e.g., pH 7). The sensor automatically identifies
the buffer during calibration.
Note: Make sure to select the buffer set in the Calibration > Calibration options
> Select standard buffer menu (or Settings > Select standard buffer menu).
2-point buffer calibration
(or 2-point auto
correction)
Use two buffers for calibration (e.g., pH 7 and pH 4). The sensor automatically
identifies the buffers during calibration.
Note: Make sure to select the buffer set in the Calibration > Calibration options
> Select standard buffer menu (or Settings > Select standard buffer menu).
1-point value calibration
(or 1-point manual
correction)
Use one sample of a known value (or one buffer) for calibration. Determine the
pH value of the sample with a different instrument. Enter the pH value during
calibration.
2-point value calibration
(or 2-point manual
correction)
Use two samples of known value (or two buffers) for calibration. Determine the
pH value of the samples with a different instrument. Enter the pH values during
calibration.
6. Select the option for the output signal during calibration:
Option Description
Active The instrument sends the current measured output value during the calibration procedure.
Hold The device output value is held at the current measured value during the calibration procedure.
Transfer A preset output value is sent during calibration. Refer to the controller user manual to change the
preset value.
7. With the sensor in the first reference solution, push OK.
The measured value is shown.
8. Wait for the value to stabilize and push OK.
Note: The screen may advance to the next step automatically.
9. If applicable, enter the pH value and push OK.
Note: If the reference solution is a buffer, find the pH value on the buffer bottle for the temperature of the buffer.
If the reference solution is a sample, determine the pH value of the sample with a different instrument.
10. For a 2-point calibration, measure the second reference solution as follows:
a. Remove the sensor from the first solution and rinse with clean water.
b. Put the sensor in the next reference solution, then push OK.
12   English
`

### PDF p13 原文

`	ext
c. Wait for the value to stabilize and push OK.
Note: The screen may advance to the next step automatically.
d. If applicable, enter the pH value and push OK.
11. Review the calibration result:
• "The calibration was successfully completed."—The device is calibrated and ready to measure
samples. The slope and/or offset values are shown.
• "The calibration failed." —The calibration slope or offset is outside of accepted limits. Repeat
the calibration. Clean the device if necessary.
12. Push OK.
13. Return the sensor to the process and push OK.
The output signal returns to the active state and the measured sample value is shown on the
measurement screen.
4.3.4 ORP calibration procedure
Calibrate the ORP sensor with one reference solution (1-point calibration).
1. Put the sensor in the reference solution (a reference solution or sample of known value). Make
sure that the sensor portion of the probe is fully immersed in the solution (Figure 5).
Figure 5  Sensor in reference solution
2. Select the main menu icon, then select Devices. A list of all of the available devices shows.
3. Select the device and select Device menu > Calibration.
4. Select 1-point value calibration (or 1-point manual correction).
5. Select the option for the output signal during calibration:
Option Description
Active The instrument sends the current measured output value during the calibration procedure.
Hold The device output value is held at the current measured value during the calibration procedure.
Transfer A preset output value is sent during calibration. Refer to the controller user manual to change the
preset value.
6. With the sensor in the reference solution or sample, push OK.
The measured value is shown.
7. Wait for the value to stabilize and push OK.
Note: The screen may advance to the next step automatically.
8. If a sample is used for calibration, measure the ORP value of the sample with a secondary
verification instrument. Enter the measured value, then push OK.
9. If a reference solution is used for calibration, enter the ORP value marked on the bottle. Push OK.
English   13
`

### PDF p14 原文

`	ext
10. Review the calibration result:
• "The calibration was successfully completed."—The device is calibrated and ready to measure
samples. The slope and/or offset values are shown.
• "The calibration failed." —The calibration slope or offset is outside of accepted limits. Repeat
the calibration. Clean the device if necessary.
11. Push OK.
12. Return the sensor to the process and push OK.
The output signal returns to the active state and the measured sample value is shown on the
measurement screen.
4.3.5 Temperature calibration
The instrument is calibrated at the factory for accurate temperature measurement. The temperature
can be calibrated to increase accuracy.
1. Put the sensor in a container of water.
2. Measure the temperature of the water with an accurate thermometer or independent instrument.
3. Select the main menu icon, then select Devices. A list of all of the available devices shows.
4. Select the device and select Device menu > Calibration.
5. For sensors connected to a pH/ORP module, do the steps that follow:
a. Select 1-point temperature calibration.
b. Wait for the value to stabilize, then push OK.
c. Enter the exact value and push OK.
6. For sensors connected to an sc digital gateway, do the steps that follow:
a. Select Temperature adjustment.
b. Wait for the value to stabilize, then push OK.
c. Select Edit Temperature.
d. Enter the exact value and push OK.
7. Return the sensor to the process and push the home icon.
4.3.6 Exit calibration procedure
1. To exit a calibration, push the back icon.
2. Select an option, then push OK.
Option Description
Quit calibration
(or Cancel)
Stop the calibration. A new calibration must start from the beginning.
Return to calibration Return to the calibration.
Leave calibration
(or Exit)
Exit the calibration temporarily. Access to other menus is allowed. A calibration for a
second sensor (if present) can be started.
4.3.7 Reset the calibration
The calibration can be reset to the factory default settings. All sensor information is lost.
1. Select the main menu icon, then select Devices. A list of all of the available devices shows.
2. Select the device and select Device menu > Calibration.
3. Select Reset to default calibration values or Reset to calibration defaults (or Reset setup),
then push OK.
4. Push OK again.
14   English
`

### PDF p15 原文

`	ext
4.4 Impedance measurements
To increase the reliability of the pH measurement system, the controller determines the impedance of
the glass electrodes. This measurement is taken every minute. During diagnostics, the pH
measurement reading will be on hold for five seconds. If an error message appears, refer to Error list
on page 20 for more details.
To enable or disable the sensor impedance measurement:
1. Select the main menu icon, then select Devices. A list of all of the available devices shows.
2. Select the device and select Device menu > Diagnostics/Test.
3. For sensors connected to a pH/ORP module, select Impedance status.
4. For sensors connected to an sc digital gateway, select Signals > Impedance status.
5. Select Enabled or Disabled and push OK.
To see the active and reference electrode impedance readings, select Sensor signals (or Signals)
and push OK.
4.5 Modbus registers
A list of Modbus registers is available for network communication. Refer to the manufacturer's
website for more information.
Section 5 Maintenance
W A R N I N G 
Multiple hazards. Only qualified personnel must conduct the tasks described in this section of the
document.
W A R N I N G 
Explosion hazard. Do not connect or disconnect the instrument unless the environment is known to
be non-hazardous. Refer to the controller Class 1, Division 2 documentation for hazardous location
instructions.
W A R N I N G 
Fluid pressure hazard. Removal of a sensor from a pressurized vessel can be dangerous. Reduce
the process pressure to below 7.25 psi (50 kPa) before removal. If this is not possible, use extreme
caution. Refer to the documentation supplied with the mounting hardware for more information.
W A R N I N G 
Chemical exposure hazard. Obey laboratory safety procedures and wear all of the personal protective
equipment appropriate to the chemicals that are handled. Refer to the current safety data sheets
(MSDS/SDS) for safety protocols.
C A U T I O N 
Chemical exposure hazard. Dispose of chemicals and wastes in accordance with local, regional and
national regulations.
English   15
`

### PDF p16 原文

`	ext
5.1 Maintenance schedule
Table 3 shows the recommended schedule of maintenance tasks. Facility requirements and
operating conditions may increase the frequency of some tasks.
Table 3  Maintenance schedule
Maintenance task 1 year As necessary
Clean the sensor on page 16 X
Replace the salt bridge on page 16 X
Calibrate the sensor on page 10 Set by regulatory agencies or experience
5.2 Clean the sensor
Pre-requisite: Prepare a mild soap solution with a non-abrasive dishwashing detergent that does not
contain lanolin. Lanolin leaves a film on the electrode surface that can degrade the sensor
performance.
Examine the sensor periodically for debris and deposits. Clean the sensor when there is a buildup of
deposits or when performance has degraded.
1. Use a clean, soft cloth to remove loose debris from the end of the sensor. Rinse the sensor with
clean, warm water.
2. Soak the sensor for 2 to 3 minutes in the soap solution.
3. Use a soft bristle brush to scrub the entire measuring end of the sensor.
4. If debris remains, soak the measuring end of the sensor in a dilute acid solution such as < 5%
HCl for a maximum of 5 minutes.
5. Rinse the sensor with water and then return to the soap solution for 2 to 3 minutes.
6. Rinse the sensor with clean water.
Note: Sensors with antimony electrodes for HF applications may require additional cleaning. Contact technical
support.
Always calibrate the sensor after maintenance procedures are done.
5.3 Replace the salt bridge
Replace the salt bridge and the standard cell solution at 1 year intervals or when calibration fails after
the sensor has been cleaned.
Note: A video that shows how to replace the salt bridge is available on www.Hach.com. Go to the salt bridge
webpage and click the Video tab.
Items to collect:
• Adjustable crescent wrench
• Large tweezers
• Salt bridge
• Standard cell solution
• Gel powder3, ⅛ teaspoon
1. Clean the sensor. Refer to Clean the sensor on page 16.
2. Replace the salt bridge and the standard cell solution. Refer to the illustrated steps that follow.
If the reservoir for the standard cell solution contains a gel (not usual), use a jet of water from a
water pik-type device to remove the old gel at illustrated step 2.
3 (Optional) Add gel powder to the standard cell solution if the process water is near the boiling
temperature. The gel powder decreases the evaporation rate of the standard cell solution.
16   English
`

### PDF p17 原文

`	ext
(Optional) If the process water is near the boiling temperature, add gel powder to the new
standard cell solution at illustrated step 4 as follows:
a. Pour 1 level bottle cap (⅛ teaspoon) of gel powder into the reservoir for the standard cell
solution.
b. Pour a small amount of fresh standard cell solution into the reservoir.
c. Mix with the powder until the solution becomes thick.
d. Add small amounts of solution and mix until the gel level is at the bottom of the salt bridge
threads.
e. Check for proper gel level by installing and removing the new salt bridge. A salt bridge
impression should remain on the gel surface.
3. Calibrate the sensor.
English   17
`

### PDF p18 原文

`	ext
18   English
`

### PDF p19 原文

`	ext
5.4 Prepare for storage
For short-term storage (when the sensor is out of the process for more than one hour), fill the
protective cap with pH 4 buffer or distilled water and put the cap back on the sensor. Keep the
process electrode and reference junction salt bridge moist to avoid slow response when the sensor is
returned to operation.
For extended storage, repeat the short-term storage procedure every 2 to 4 weeks, depending on the
environmental conditions. Refer to Specifications on page 3 for the storage temperature limits.
Section 6 Troubleshooting
6.1 Intermittent data
During calibration, no data is sent to the data log. Thus, the data log can have areas in which the
data is intermittent.
6.2 Test the pH sensor
Pre-requisites: Two pH buffers and a multimeter.
If a calibration fails, first complete the maintenance procedures in Maintenance on page 15.
1. Put the sensor in a pH 7 buffer solution and wait for the temperature of the sensor and buffer to
reach room temperature.
2. Disconnect the red, green, yellow and black sensor wires from the module or digital gateway.
3. Measure the resistance between the yellow and black wires to verify the operation of the
temperature element. The resistance should be between 250 and 350 ohms at approximately
25 ºC.
If the temperature element is good, reconnect the yellow and black wires to the module.
4. Measure the DC mV with the multimeter (+) lead connected to the red wire and the (–) lead
connected to the green wire. The reading should be between –50 and + 50 mV.
If the reading is outside of these limits, clean the sensor and change the salt bridge and standard
cell solution.
5. With the multimeter still connected the same way, rinse the sensor with water and put it in a pH
4 or pH 10 buffer solution. Wait for the temperature of the sensor and buffer to reach room
temperature.
6. Compare the mV reading in the pH 4 or 10 buffer to the reading in the pH 7 buffer. The reading
should differ by approximately 160 mV.
If the difference is less than 160 mV, call technical support.
6.3 Test the ORP sensor
Pre-requisites: 200 mV ORP reference solution, multimeter.
If a calibration fails, first complete the maintenance procedures in Maintenance on page 15.
1. Put the sensor in a 200 mV reference solution and wait for the temperature of the sensor and
solution to reach room temperature.
2. Disconnect the red, green, yellow and black sensor wires from the module or digital gateway.
3. Measure the resistance between the yellow and black wires to verify the operation of the
temperature element. The resistance should be between 250 and 350 ohms at approximately
25 ºC.
If the temperature element is good, reconnect the yellow and black wires to the module.
4. Measure the DC mV with the multimeter (+) lead connected to the red wire and the (–) lead
connected to the green wire. The reading should be between 160 and 240 mV.
If the reading is outside of these limits, call technical support.
English   19
`

### PDF p20 原文

`	ext
6.4 Diagnostics/Test menu
The Diagnostics/Test menu shows current and historical information about the sensor. Refer to 
Table 4. Push the main menu icon, then select Devices. Select the device and select Device menu
> Diagnostics/Test.
Table 4   Diagnostics/Test menu
Option Description
Module information For sensors connected to a pH/ORP module only—Shows the version and the serial
number for the sensor module.
Sensor information For sensors connected to a pH/ORP module—Shows the sensor name and the serial
number entered by the user.
For sensors connected to an sc digital gateway—Shows the sensor model number, and
the sensor name entered by the user and the sensor serial number. Shows the software
version and driver version installed.
Last calibration For sensors connected to a pH/ORP module only—Shows the number of days since the
last calibration was done.
Calibration history For sensors connected to a pH/ORP module—Shows the calibration slope and date of
the previous calibrations.
For sensors connected to an sc digital gateway—Shows the calibration slope and date of
the last calibration.
Reset calibration
history
For sensors connected to a pH/ORP module only—For service use only
Impedance status For pH sensors only—Refer to Impedance measurements on page 15.
Sensor signals
(or Signals)
For pH sensors connected to a pH/ORP module only—Shows the current reading in mV.
For pH sensors connected to an sc digital gateway—Shows the current reading in mV
and the analog to digital converter counters.
If Impedance status is set to Enabled, shows the active and reference electrode
impedances.
Sensor days
(or Counter)
For sensors connected to a pH/ORP module—Shows the number of days that the
sensor has been in operation.
For sensors connected to an sc digital gateway—Shows the number of days that the
sensor and electrode(s) have been in operation. The Electrode days counter is reset to
zero when the firmware identifies that a defective electrode has been replaced with an
electrode that operates correctly.
To reset the Sensor days counter to zero, select Reset.
Reset the Sensor days counter when the sensor (or salt bridge) is replaced.
6.5 Error list
When an error occurs, the reading on the measurement screen flashes and all outputs are held when
specified in the Controller > Outputs menu. The screen changes to red. The diagnostics bar shows
the error. Push on the diagnostic bar to show the errors and warnings. As an alternative, push the
main menu icon, then select Notifications > Errors.
A list of possible errors is shown in Table 5.
Table 5  Error list
Error Description Resolution
pH value is too high! The measured pH is > 14. Calibrate or replace the sensor.
ORP value is too high! The measured ORP value is
> 2100 mV.
20   English
`

### PDF p21 原文

`	ext
Table 5  Error list (continued)
Error Description Resolution
pH value is too low! The measured pH is < 0. Calibrate or replace the sensor.
ORP value is too low! The measured ORP value is
< –2100 mV.
Offset value is too high. The offset is > 9 (pH) or 200 mV
(ORP).
Follow the maintenance procedures for
the sensor and then repeat the
calibration, or replace the sensor.
Offset value is too low. The offset is < 5 (pH) or –200 mV
(ORP).
Slope is too high. The slope is > 62 (pH)/1.3 (ORP). Repeat the calibration with a fresh buffer
or sample, or replace the sensor.
Slope is too low. The slope is < 50 (pH)/0.7 (ORP). Clean the sensor, then repeat the
calibration, or replace the sensor.
Temperature is too high! The measured temperature is >130 °C. Make sure that the correct temperature
element is selected.
Temperature is too low! The measured temperature is
< –10 °C.
ADC failure The analog to digital conversion failed. Power off and power on the controller.
Contact technical support.
Active electrode impedance
is too high!
The active electrode impedance is >
900 MΩ.
The sensor is in air. Return the sensor to
the process.
Active electrode impedance
is too low!
The active electrode impedance is <
8 MΩ.
The sensor is damaged or dirty. Contact
technical support.
Reference electrode
impedance is too high!
The reference electrode impedance is
> 900 MΩ.
Buffer leaked or evaporated. Contact
technical support.
Reference electrode
impedance is too low!
The reference electrode impedance is
< 8 MΩ.
The reference electrode is damaged.
Contact technical support.
The difference between the
buffers is too small!
The buffers for 2-point auto correction
have the same value.
Complete the steps in Test the pH
sensor on page 19.
Sensor is missing. The sensor is missing or disconnected. Examine the wiring and connections for
the sensor and for the module (or digital
gateway).
Temperature sensor is
missing!
The temperature sensor is missing. Examine the wiring for the temperature
sensor. Make sure that the correct
temperature element is selected.
Glass impedance is too low. The glass bulb is broken or reached
end of life.
Replace the sensor. Contact technical
support.
6.6 Warning list
A warning does not affect the operation of menus, relays and outputs. The screen changes to an
amber color. The diagnostics bar shows the warning. Push on the diagnostic bar to show the errors
and warnings. As an alternative, push the main menu icon, then select Notifications > Warnings.
A list of possible warnings is shown in Table 6.
Table 6  Warning list
Warning Description Resolution
pH is too high. The measured pH is > 13. Calibrate or replace the sensor.
ORP value is too high. The measured ORP value is > 2100 mV.
English   21
`

### PDF p22 原文

`	ext
Table 6  Warning list (continued)
Warning Description Resolution
pH is too low. The measured pH is < 1. Calibrate or replace the sensor.
ORP value is too low. The measured ORP value is
< –2100 mV.
Offset value is too high. The offset is > 8 (pH) or 200 mV (ORP). Follow the maintenance procedures for
the sensor and then repeat the
calibration.Offset value is too low. The offset is < 6 (pH) or –200 mV
(ORP).
Slope is too high. The slope is > 60 (pH)/1.3 (ORP). Repeat the calibration with a fresh
buffer or sample.
Slope is too low. The slope is < 54 (pH)/0.7 (ORP). Clean the sensor, then repeat the
calibration.
Temperature is too high. The measured temperature is > 100 °C. Make sure the right temperature
element is used.
Temperature is too low. The measured temperature is < 0 °C.
Temperature is out of
range.
The measured temperature is > 100 °C
or < 0 °C.
Calibration is overdue. The Cal Reminder time has expired. Calibrate the sensor.
The device is not
calibrated.
The sensor has not been calibrated. Calibrate the sensor.
Flash failure The external flash memory failed. Contact technical support.
Active electrode impedance
is too high.
The active electrode impedance is >
800 MΩ.
The sensor is in air. Return the sensor
to the process.
Active electrode impedance
is too low.
The active electrode impedance is <
15 MΩ.
The sensor is damaged or dirty. Contact
technical support.
Reference electrode
impedance is too high.
The reference electrode impedance is >
800 MΩ.
Buffer leaked or evaporated. Contact
technical support.
Reference electrode
impedance is too low.
The reference electrode impedance is <
15 MΩ.
The reference electrode is damaged.
Contact technical support.
Replace a sensor. The Sensor days counter is more than
the interval selected for sensor
replacement. Refer to Configure the
sensor on page 8.
Replace the sensor (or salt bridge).
Reset the Sensor days counter on the
Diagnostics/Test > Reset menu (or
Diagnostics/Test > Counter menu.
Calibration is in progress… A calibration was started but not
completed.
Return to calibration.
Temperature is not
calibrated.
The temperature sensor is not
calibrated.
Do a temperature calibration.
6.7 Event list
The diagnostic bar shows current activities such as configuration changes, alarms, warning
conditions, etc. A list of possible events is shown in Table 7. Previous events are recorded in the
22   English
`

### PDF p23 原文

`	ext
event log, which can be downloaded from the controller. Refer to the controller documentation for
data retrieval options.
Table 7  Event list
Event Description
Calibration ready The sensor is ready for calibration.
The calibration is OK. The current calibration is good.
The time has expired. The stabilization time during calibration expired.
There is no buffer available. No buffer is detected.
Slope is too high. The calibration slope is above the upper limit.
Slope is too low. The calibration slope is below the lower limit.
Offset value is too high. The calibration offset value for the sensor is above the upper
limit.
Offset value is too low. The calibration offset value for the sensor is below the lower
limit.
The calibration points are too close for a
correct calibration.
The calibration points are too similar in value for a 2-point
calibration.
The calibration failed. The calibration failed.
The calibration is high. The calibration value is above the upper limit.
The reading is unstable. The reading during calibration was unstable.
Change in configuration float value The configuration was changed—floating point type.
Change in configuration text value The configuration was changed—text type.
Change in configuration The configuration was reset to the default options.
Power is on. The power was turned on.
ADC failure The analog to digital conversion failed (hardware failure).
Flash erase The flash memory was erased.
Temperature The recorded temperature is too high or too low.
Start of 1-point manual calibration Start of 1-point sample calibration
Start of 1-point auto calibration Start of 1-point buffer calibration for pH
Start of 1-point temperature calibration Start of 1-point temperature calibration
Start of 2-point manual calibration Start of 2-point sample calibration for pH
Start of 2-point auto calibration Start of 2-point buffer calibration for pH
End of 1-point manual calibration End of 1-point sample calibration
End of 1-point auto calibration End of 1-point buffer calibration for pH
End of 1-point temperature calibration End of 1-point temperature calibration
End of 2-point manual calibration End of 2-point sample calibration for pH
End of 2-point auto calibration End of 2-point buffer calibration for pH
English   23
`

### PDF p24 原文

`	ext
Section 7 Replacement parts and accessories
W A R N I N G 
Personal injury hazard. Use of non-approved parts may cause personal injury, damage to the
instrument or equipment malfunction. The replacement parts in this section are approved by the
manufacturer.
Note: Product and Article numbers may vary for some selling regions. Contact the appropriate distributor or refer to
the company website for contact information.
Consumables
Description Quantity Item no.
Buffer Solution, pH 4, red 500 mL 2283449 
Buffer Solution, pH 7, yellow 500 mL 2283549 
Buffer Solution, pH 10, blue 500 mL 2283649 
ORP Reference Solution, 200 mV 500 mL 25M2A1001-115 
ORP Reference Solution, 600 mV 500 mL 25M2A1002-115 
Replacement parts-pH sensors
Description Quantity Item no.
Salt Bridge, PEEK, PVDF outer-junction, with FPM/FKM O-rings 1 SB-P1SV
Salt Bridge, PEEK, PVDF outer-junction, with perfluoroelastomer O-
rings 1 SB-P1SP4
Salt Bridge, PEEK, ceramic outer-junction, with FPM/FKM O-rings 1 SB-P2SV
Salt Bridge, Ryton, PVDF outer-junction, with FPM/FKM O-rings 1 SB-R1SV
Standard cell solution 500 mL 25M1A1025-115 
Gel powder for standard cell solution 2 g 25M8A1002-101 
LCP and PPS sensors
Description Item no.
Salt Bridge, LCP/PVDF, with O-ring 60-9765-000-001 
Salt Bridge, LCP/Ceramic, with O-ring 60-9765-010-001 
Salt Bridge, PPS/ PVDF, with O-ring 60-9764-000-001 
Salt Bridge, PPS/Ceramic, with O-ring 60-9764-020-001 
Accessories
Description Item no.
pH/ORP module LXZ525.99.D0003 
sc digital gateway for differential pH/ORP sensor 6120500 
4 Use SB-P1SP when FPM/FKM material is not chemically compatible with the chemicals in the
application.
24   English
`

### PDF p25 原文

`	ext
Accessories (continued)
Description Item no.
Sanitary mount hardware, 316 stainless steel, includes 2-inch sanitary tee and heavy-
duty clamp
Note: Cap and EPDM compound gasket are supplied with the sensor.
MH018S8SZ
Union mount hardware, CPVC (chlorinated polyvinyl chloride), includes 1½-inch
standard tee, union pipe with adapter, sealing hub, lock ring and FPM/FKM O-ring 6131300 
Union mount hardware, 316 stainless steel, includes 1½-inch standard tee, union pipe
with adapter, sealing hub, lock ring and FPM/FKM O-ring 6131400 
Flow-through mount hardware, CPVC, includes 1-inch standard tee MH334N4NZ
Flow-through mount hardware, 316 stainless steel, includes 1-inch standard tee MH314N4MZ
Insertion mount hardware, CPVC, includes 1½-inch ball valve, 1½-inch NPT close
nipple, sensor adapter with two FPM/FKM O-rings and wiper, extension pipe, pipe
adapter, back tube and lock ring
5646400 
Insertion mount hardware, 316 stainless steel, includes 1½-inch ball valve, 1½-inch
NPT close nipple, sensor adapter with two FPM/FKM O-rings and wiper, extension
pipe, pipe adapter, back tube and lock ring
5646450 
Immersion mount hardware, standard, CPVC, includes 1-inch by 4 ft pipe and 1-inch x
1-inch NPT coupling MH434A00B
Immersion mount hardware, standard, 316 stainless steel, includes 1-inch by 4 ft pipe
and 1-inch x 1-inch NPT coupling MH414A00B
Immersion mount hardware, handrail, includes 1½ inch by 7.5 ft CPVC pipe and pipe
clamp assembly MH236B00Z
Immersion mount hardware, chain, 316 stainless steel, includes stainless steel bail,
nuts and washers
Note: For stainless steel sensor use only. Does not include chain.
2881900 
Immersion mount hardware, ball float, includes 1½ inch by 7.5 ft CPVC pipe, ball float
assembly and pipe clamp assembly 6131000 
Safety lock for quick-connect fitting, Class 1 Div 2 installations 6139900 
Sensor guard, convertible style sensor, PEEK 1000F3374-002 
Sensor guard, convertible style sensor, PPS 1000F3374-003 
English   25
`



## 5. 第 6 章故障/错误/警告表逐行清单（A2 对照）

### 5.1 Table 5 Error list（6.5 节，19 行，p20–21）

### Error list（6.5，表 5）

| cause_key | 原文 Error/Warning（逐字） | 原文 Description（逐字） | 原文 Resolution（逐字） | 项目译文（现象/判据/处置） | 页码/表位 |
|---|---|---|---|---|---|
| 6.5-r1 | `pH value is too high!` | `The measured pH is > 14.` | `Calibrate or replace the sensor.` | 实测 pH > 14。 校准或更换传感器。 | p20–21 表 5 |
| 6.5-r2 | `ORP value is too high!` | `The measured ORP value is > 2100 mV.` | `Calibrate or replace the sensor.` | 实测 ORP > 2100 mV。 校准或更换传感器。 | p20–21 表 5 |
| 6.5-r3 | `pH value is too low!` | `The measured pH is < 0.` | `Calibrate or replace the sensor.` | 实测 pH < 0。 校准或更换传感器。 | p20–21 表 5 |
| 6.5-r4 | `ORP value is too low!` | `The measured ORP value is < –2100 mV.` | `Calibrate or replace the sensor.` | 实测 ORP < –2100 mV。 校准或更换传感器。 | p20–21 表 5 |
| 6.5-r5 | `Offset value is too high.` | `The offset is > 9 (pH) or 200 mV (ORP).` | `Follow the maintenance procedures for the sensor and then repeat the calibration, or replace the sensor.` | 偏移值过高：pH > 9 或 ORP > 200 mV。 按手册维护程序维护传感器后重新校准，或更换传感器。 | p20–21 表 5 |
| 6.5-r6 | `Offset value is too low.` | `The offset is < 5 (pH) or –200 mV (ORP).` | `Follow the maintenance procedures for the sensor and then repeat the calibration, or replace the sensor.` | 偏移值过低：pH < 5 或 ORP < –200 mV。 按手册维护程序维护传感器后重新校准，或更换传感器。 | p20–21 表 5 |
| 6.5-r7 | `Slope is too high.` | `The slope is > 62 (pH)/1.3 (ORP).` | `Repeat the calibration with a fresh buffer or sample, or replace the sensor.` | 斜率过高：pH > 62 或 ORP > 1.3。 用新鲜缓冲液或样品重新校准，或更换传感器。 | p20–21 表 5 |
| 6.5-r8 | `Slope is too low.` | `The slope is < 50 (pH)/0.7 (ORP).` | `Clean the sensor, then repeat the calibration, or replace the sensor.` | 斜率过低：pH < 50 或 ORP < 0.7。 清洗传感器后重新校准，或更换传感器。 | p20–21 表 5 |
| 6.5-r9 | `Temperature is too high!` | `The measured temperature is >130 °C.` | `Make sure that the correct temperature element is selected.` | 实测温度 >130 °C。 确认选用了正确的温度元件。 | p20–21 表 5 |
| 6.5-r10 | `Temperature is too low!` | `The measured temperature is < –10 °C.` | `Make sure that the correct temperature element is selected.` | 实测温度 < –10 °C。 确认选用了正确的温度元件。 | p20–21 表 5 |
| 6.5-r11 | `ADC failure` | `The analog to digital conversion failed.` | `Power off and power on the controller. Contact technical support.` | 模数转换失败（ADC 故障）。 将控制器断电再上电；联系技术支持。 | p20–21 表 5 |
| 6.5-r12 | `Active electrode impedance is too high!` | `The active electrode impedance is > 900 MΩ.` | `The sensor is in air. Return the sensor to the process.` | 工作电极阻抗过高：> 900 MΩ。 传感器在空气中；将传感器放回工艺介质。 | p20–21 表 5 |
| 6.5-r13 | `Active electrode impedance is too low!` | `The active electrode impedance is < 8 MΩ.` | `The sensor is damaged or dirty. Contact technical support.` | 工作电极阻抗过低：< 8 MΩ。 传感器损坏或脏污；联系技术支持。 | p20–21 表 5 |
| 6.5-r14 | `Reference electrode impedance is too high!` | `The reference electrode impedance is > 900 MΩ.` | `Buffer leaked or evaporated. Contact technical support.` | 参比电极阻抗过高：> 900 MΩ。 缓冲/标准液泄漏或蒸发；联系技术支持。 | p20–21 表 5 |
| 6.5-r15 | `Reference electrode impedance is too low!` | `The reference electrode impedance is < 8 MΩ.` | `The reference electrode is damaged. Contact technical support.` | 参比电极阻抗过低：< 8 MΩ。 参比电极损坏；联系技术支持。 | p20–21 表 5 |
| 6.5-r16 | `The difference between the buffers is too small!` | `The buffers for 2-point auto correction have the same value.` | `Complete the steps in Test the pH sensor on page 19.` | 2 点自动校准所用缓冲液差值过小（缓冲液同值）。 按 p19“Test the pH sensor”步骤检查。 | p20–21 表 5 |
| 6.5-r17 | `Sensor is missing.` | `The sensor is missing or disconnected.` | `Examine the wiring and connections for the sensor and for the module (or digital gateway).` | 传感器缺失（未连接或断线）。 检查传感器以及模块（或数字网关）的接线和连接。 | p20–21 表 5 |
| 6.5-r18 | `Temperature sensor is missing!` | `The temperature sensor is missing.` | `Examine the wiring for the temperature sensor. Make sure that the correct temperature element is selected.` | 温度传感器缺失。 检查温度传感器接线，确认选用了正确的温度元件。 | p20–21 表 5 |
| 6.5-r19 | `Glass impedance is too low.` | `The glass bulb is broken or reached end of life.` | `Replace the sensor. Contact technical support.` | 玻璃阻抗过低：玻璃球泡破碎或已到寿命终了。 更换传感器；联系技术支持。 | p20–21 表 5 |

### 5.2 Table 6 Warning list（6.6 节，21 行，p21–22）

### Warning list（6.6，表 6）

| cause_key | 原文 Error/Warning（逐字） | 原文 Description（逐字） | 原文 Resolution（逐字） | 项目译文（现象/判据/处置） | 页码/表位 |
|---|---|---|---|---|---|
| 6.6-r1 | `pH is too high.` | `The measured pH is > 13.` | `Calibrate or replace the sensor.` | 实测 pH > 13。 校准或更换传感器。 | p21–22 表 6 |
| 6.6-r2 | `ORP value is too high.` | `The measured ORP value is > 2100 mV.` | `Calibrate or replace the sensor.` | 实测 ORP > 2100 mV。 校准或更换传感器。 | p21–22 表 6 |
| 6.6-r3 | `pH is too low.` | `The measured pH is < 1.` | `Calibrate or replace the sensor.` | 实测 pH < 1。 校准或更换传感器。 | p21–22 表 6 |
| 6.6-r4 | `ORP value is too low.` | `The measured ORP value is < –2100 mV.` | `Calibrate or replace the sensor.` | 实测 ORP < –2100 mV。 校准或更换传感器。 | p21–22 表 6 |
| 6.6-r5 | `Offset value is too high.` | `The offset is > 8 (pH) or 200 mV (ORP).` | `Follow the maintenance procedures for the sensor and then repeat the calibration.` | 偏移值过高：pH > 8 或 ORP > 200 mV。 按手册维护程序维护传感器后重新校准。 | p21–22 表 6 |
| 6.6-r6 | `Offset value is too low.` | `The offset is < 6 (pH) or –200 mV (ORP).` | `Follow the maintenance procedures for the sensor and then repeat the calibration.` | 偏移值过低：pH < 6 或 ORP < –200 mV。 按手册维护程序维护传感器后重新校准。 | p21–22 表 6 |
| 6.6-r7 | `Slope is too high.` | `The slope is > 60 (pH)/1.3 (ORP).` | `Repeat the calibration with a fresh buffer or sample.` | 斜率过高：pH > 60 或 ORP > 1.3。 用新鲜缓冲液或样品重新校准。 | p21–22 表 6 |
| 6.6-r8 | `Slope is too low.` | `The slope is < 54 (pH)/0.7 (ORP).` | `Clean the sensor, then repeat the calibration.` | 斜率过低：pH < 54 或 ORP < 0.7。 清洗传感器后重新校准。 | p21–22 表 6 |
| 6.6-r9 | `Temperature is too high.` | `The measured temperature is > 100 °C.` | `Make sure the right temperature element is used.` | 实测温度 > 100 °C。 确保使用了正确的温度元件。 | p21–22 表 6 |
| 6.6-r10 | `Temperature is too low.` | `The measured temperature is < 0 °C.` | `Make sure the right temperature element is used.` | 实测温度 < 0 °C。 确保使用了正确的温度元件。 | p21–22 表 6 |
| 6.6-r11 | `Temperature is out of range.` | `The measured temperature is > 100 °C or < 0 °C.` | （原表 Resolution 单元格空白） | 温度超出范围：> 100 °C 或 < 0 °C。 原表未给处置；照录空白，不自行补处置。 | p21–22 表 6 |
| 6.6-r12 | `Calibration is overdue.` | `The Cal Reminder time has expired.` | `Calibrate the sensor.` | 校准逾期（校准提醒时间已到）。 校准传感器。 | p21–22 表 6 |
| 6.6-r13 | `The device is not calibrated.` | `The sensor has not been calibrated.` | `Calibrate the sensor.` | 设备未校准（传感器尚未校准）。 校准传感器。 | p21–22 表 6 |
| 6.6-r14 | `Flash failure` | `The external flash memory failed.` | `Contact technical support.` | 外部闪存故障。 联系技术支持。 | p21–22 表 6 |
| 6.6-r15 | `Active electrode impedance is too high.` | `The active electrode impedance is > 800 MΩ.` | `The sensor is in air. Return the sensor to the process.` | 工作电极阻抗过高：> 800 MΩ。 传感器在空气中；将传感器放回工艺介质。 | p21–22 表 6 |
| 6.6-r16 | `Active electrode impedance is too low.` | `The active electrode impedance is < 15 MΩ.` | `The sensor is damaged or dirty. Contact technical support.` | 工作电极阻抗过低：< 15 MΩ。 传感器损坏或脏污；联系技术支持。 | p21–22 表 6 |
| 6.6-r17 | `Reference electrode impedance is too high.` | `The reference electrode impedance is > 800 MΩ.` | `Buffer leaked or evaporated. Contact technical support.` | 参比电极阻抗过高：> 800 MΩ。 缓冲/标准液泄漏或蒸发；联系技术支持。 | p21–22 表 6 |
| 6.6-r18 | `Reference electrode impedance is too low.` | `The reference electrode impedance is < 15 MΩ.` | `The reference electrode is damaged. Contact technical support.` | 参比电极阻抗过低：< 15 MΩ。 参比电极损坏；联系技术支持。 | p21–22 表 6 |
| 6.6-r19 | `Replace a sensor.` | `The Sensor days counter is more than the interval selected for sensor replacement. Refer to Configure the sensor on page 8.` | `Replace the sensor (or salt bridge). Reset the Sensor days counter on the Diagnostics/Test > Reset menu (or Diagnostics/Test > Counter menu.` | 更换传感器（传感器运行天数超过设定更换间隔）。 更换传感器（或盐桥）；在 Diagnostics/Test > Reset（或 Counter）菜单复位 Sensor days 计数器。原文末括号未闭合，照录。 | p21–22 表 6 |
| 6.6-r20 | `Calibration is in progress…` | `A calibration was started but not completed.` | `Return to calibration.` | 校准进行中（已开始但未完成）。 返回校准继续完成。 | p21–22 表 6 |
| 6.6-r21 | `Temperature is not calibrated.` | `The temperature sensor is not calibrated.` | `Do a temperature calibration.` | 温度未校准（温度传感器未校准）。 做温度校准。 | p21–22 表 6 |

### 5.3 不单独立原因行的内容（照录备查）

- 6.1 Intermittent data（p19）：`During calibration, no data is sent to the data log. Thus, the data log can have areas in which the data is intermittent.` 属校准期间数据记录行为，不是故障原因。
- 6.2 / 6.3 Test the pH / ORP sensor（p19）：校准失败后的检查步骤（电阻 250–350 Ω at approximately 25 ºC；pH 7 偏移 –50…+50 mV；pH 4/10 跨度差约 160 mV；ORP 200 mV 标准液读数 160–240 mV），用作 B 阶段 `confirm` 依据，不另造故障行。
- 6.4 Diagnostics/Test menu（p20 表 4）：诊断/历史信息菜单，不是故障原因表。
- 6.7 Event list（p22–23 表 7）：事件日志（含 `Slope is too high.`、`Slope is too low.`、`Offset value is too high.`、`Offset value is too low.`、`The calibration failed.`、`The reading is unstable.`、`ADC failure`、`Flash erase`、`Temperature` 等）；无独立原因与处置列，不重复立行，不与表 5/6 叠加计数。



## 6. 摘录备注

- 表 5/表 6 原表为三列，部分单元格为纵向合并（如 Error list 的 pH/ORP 高低共用同一处置、Offset 高低共用同一处置、温度高低共用同一处置；Warning list 同理）；本清单逐条展开到每个信息行，处置按原合并单元格照录，不把合并处置改写为原文没有的单独建议。
- 表 6 的 `Temperature is out of range.` 在原表 p22 的 Resolution 单元格为空白；照录并注，不自行补处置。
- 表 6 的 `Replace a sensor.` 的处置原文 `Reset the Sensor days counter on the Diagnostics/Test > Reset menu (or Diagnostics/Test > Counter menu.` 末括号未闭合，原文如此照录。
- 所有 quote 均取本文件英文原文；项目译文仅用于理解，不是官方中文版。安全与作业以英文原文及现场规程为准。
