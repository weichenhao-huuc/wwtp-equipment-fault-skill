# Hach LDO sc Model 2 荧光法溶解氧传感器用户手册摘录（英文原版，01/2025 Edition 7）

- 文档：`LDO sc Model 2 Sensor` User Manual（封面标题）
- 原厂/品牌：Hach（哈希）
- 封面文档号：`DOC343.98.80170`（官方 PDF 文件名 `DOC3439880170_7ed.pdf`；任务单写作 `DOC343.9880170`）
- 版次/日期：`01/2025, Edition 7`
- 语言：多语种合订本（25 种语言）；本摘录只取英文部分（PDF p1–p19，印刷页 1–19）
- 页数：PDF 共 454 页；英文部分 p1–p19
- 官方 PDF 直链：https://cdn.hach.com/7FYZVWYB/at/vn438hmnx8jkkn7s5b65kw7/DOC3439880170_7ed.pdf
- 摘录日期：2026-12-30
- 来源性质：Hach 官方域名 cdn.hach.com 公开下载的原厂完整 PDF（`official_pdf`）。
- 说明：本文件只摘录英文封面、目录、规格、安全信息、安装/操作/校准/维护及第 10 章故障排查与备件页，非全文；`quote` 一律取本文件英文原文，`validate.py` 校验 `quote` 以本文件原文去空白后子串匹配。第 10 章含 10.1 诊断/测试菜单、10.2 Errors（表 3）、10.3 Warning list（表 4）、10.4 Event list（表 5）；表 5 只是事件记录（改单位/改盐度/改默认值等），不是故障原因与处置，不立条目。表 4 中 EEPROM setup error 与 EEPROM error 共用一个合并的定义/处置单元格，照录并注；Table 3 的 RED AMPL LOW 与 BLUE AMPL LOW 为同一单元格内的“或”关系，共用 3 条可能原因。
- 覆盖边界：只收 **Hach LDO sc Model 2 荧光法溶解氧传感器本体**（传感器帽、温度传感器、1-inch NPT 安装螺纹、快速接头电缆；标准型、海水型及 `9020000-C1D2` Class 1 Division 2 型；含手册所列校准袋、更换传感器帽组件、延长电缆/数字接线盒/安装硬件等附件接口）。不并入 SC200/SC1000/SC4500 控制器或变送器主机、独立清洗系统（air blast cleaning system 仅作为附件列出，不立条目）、采样泵/采样系统、PLC/控制柜、加药装置、鼓风机/曝气器/曝气盘、便携式/实验室溶解氧仪（HQd/LDO101/LBOD 等）、BOD 培养箱、pH/ORP、余氯、浊度、COD/氨氮分析仪；控制器只作为报警显示、诊断菜单和输出保持的人机界面背景，控制器主机故障/继电器/通信报警不并入。
- 主源选择理由：官方原厂完整 PDF（454 页多语版，英文部分 19 页），含完整第 10 章故障/错误/警告原因与处置表，可逐行核对；`DOC343.98.80170`（封面印刷号，文件名 `DOC3439880170`）与同版 144 页 `DOC343.97.80170`（文件名 `DOC3439780170`）英文内容一致，正式摘录采用任务单指定文档号对应的 454 页版。备选 E+H Oxymax、Xylem/YSI FDO、WTW FDO 未取得可与本表同样完整的公开逐行故障表，不做跨品牌拼表。

## 1. 手册适用范围与主源结论

- 手册定位原文（PDF p6）：`This sensor is designed to work with a controller for data collection and operation.`；`The primary applications for this sensor are municipal and industrial wastewater applications.`
- 原理/组成原文（PDF p6–7）：`LDO sensor technology does not consume oxygen, and can measure DO concentration in low or no-flow applications.`；图 1 列出 `Sensor cap`、`Temperature sensor`、`1-inch NPT`、`Connector, quick-connect (standard)`。
- 故障表完整性结论：第 10.2 节表 3 给出错误信息/可能原因/处置 3 条原因行；第 10.3 节表 4 给出 9 条警告行（其中 2 条 EEPROM 合并定义、红/蓝幅值低 2 行指向表 3）；均可逐行核对。10.4 表 5 为事件记录，不作故障表。

## 2. 英文部分原文（PDF p1、p3–p19，逐页照录）

### PDF p1 原文

```text
DOC343.98.80170
LDO sc Model 2 Sensor
01/2025, Edition 7
User Manual
Benutzerhandbuch
Manuale utente
Manuel d'utilisation
Manual del usuario
Manual do utilizador
Návod k použití
Brugervejledning
Gebruikershandleiding
Instrukcja obsługi
Bruksanvisning
Käyttöohje
Ръководство за потребителя
Felhasználói kézikönyv
Manual de utilizare
Naudotojo vadovas
Руководство пользователя
Kullanıcı Kılavuzu
Návod na použitie
Navodila za uporabo
Korisnički priručnik
Εγχειρίδιο χρήστη
Kasutusjuhend
Priručnik za korisnika
دليل
 
المستخدم
```

### PDF p3 原文

```text
Table of Contents
1
Specifications on page 3
2
General information on page 4
3
Electrical installation on page 8
4
Sensor installation options on page 10
5
Operation on page 10
6
Calibration on page 12
7
Sensor data and event logs on page 15
8
Modbus registers on page 15
9
Maintenance on page 15
10
Troubleshooting on page 16
11
Replacement parts and accessories on page 19
Section 1 Specifications
Specifications are subject to change without notice.
The product has only the approvals listed and the registrations, certificates and declarations officially
provided with the product. The usage of this product in an application for which it is not permitted is
not approved by the manufacturer.
Specification
Details
Wetted materials
Standard sensor, Standard Class 1-Div 2 sensor
•
CPVC, sensor end and cable end
•
Polyurethane, over-molding on cable end and cable jacket
•
316 stainless steel body and screws
•
FPM/FKM O-ring
•
PPO nut on the cable end
Seawater sensor, Seawater Class 1-Div 2 sensor
•
CPVC, sensor end and cable end
•
Polyurethane, over-molding on cable end and cable jacket
•
PVC seawater body
•
Seawater epoxy sealant
•
PPO nut on the cable end
IP classification
IP68 
Wetted materials (sensor cap)
Acrylic
Sensor cable
10 m (30 ft) integral cable with quick disconnect plug (all sensor types)
Up to 100 m possible with extension cables (non-Class I, Division 2 sensor
types only)
SC200 and SC4500 Controllers: Up to 400 m with digital termination box
(non-Class I, Division 2 sensor types only)
Weight
1.0 kg (2 lb, 3 oz)
Dimensions
Standard sensor (diameter x length): 49.53 x 255.27 mm (1.95 x 10.05 in.)
Seawater sensor (diameter x length): 60.45 x 255.27 mm (2.38 x 10.05 in.)
Power requirements
12 VDC, 0.25 A, 3 W
Range
0 to 20 ppm (0 to 20 mg/L)
0 to 200% saturation
Accuracy
Below 5 ppm: ± 0.05 ppm
Above 5 ppm: ± 0.1 ppm
Repeatability
± 0.1 ppm (mg/L)
English   3
```

### PDF p4 原文

```text
Specification
Details
Response time
T90<40 seconds
T95<60 seconds
Resolution
0.01 ppm (mg/L); 0.1% saturation
Temperature range
0 to 50 °C (32 to 122 °F)
Temperature accuracy
± 0.2 °C (± 0.36 °F)
Interferences
No interferences from the following: H2S, pH, K+, Na+, Mg2+, Ca2+, NH4+,
Al3+, Pb2+, Cd2+, Zn2+, Cr (total), Fe2+, Fe3+, Mn2+, Cu2+, Ni2+, Co2+, CN–,
NO3 –, SO42–, S2–, PO43–, Cl–, Anion Active Tensides, Crude Oils, Cl2 <
4 ppm
Storage temperature
–20 to 70 °C (–4 to 158 °F)
Maximum temperature
0 to 50 °C (32 to 122 °F)
Hazardous location classification
(9020000-C1D2 sensor only)
Class I Division 2, Groups A–D, T4 / Class I, Zone 2 Group 2C, T4 
Note: This product does not fulfill the requirements of the 94/9/EC Directive (ATEX
Directive).
Certifications (9020000-
C1D2 sensor only)
ETL listed to ANSI/ISA, CSA and FM standards for use in hazardous
location.
Note: This product does not fulfill the requirements of the 94/9/EC Directive (ATEX
Directive).
Minimum flow rate
Not required
Calibration/verification
Factory calibrated and ready to use
Air calibration: One point, 100% water-saturated air
Sample calibration: Comparison with standard instrument
Immersion depth and pressure
limits
Pressure Limits at 34 m (112 ft.), 345 kPa (50 psi) maximum; accuracy may
not be maintained at this depth
Warranty
Sensor: 3 years against manufacturing defects
Sensor cap: 2 years against manufacturing defects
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
4   English
```

### PDF p5 原文

```text
2.2 Use of hazard information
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
2.3 Precautionary labels
Read all labels and tags attached to the instrument. Personal injury or damage to the instrument
could occur if not observed. A symbol on the instrument is referenced in the manual with a
precautionary statement.
This is the safety alert symbol. Obey all safety messages that follow this symbol to avoid potential
injury. If on the instrument, refer to the instruction manual for operation or safety information.
This symbol indicates the presence of a light source that may have the potential to cause minor eye
injury. Obey all messages that follow this symbol to avoid potential eye injury.
This symbol indicates the presence of devices sensitive to Electro-static Discharge (ESD) and
indicates that care must be taken to prevent damage with the equipment.
Electrical equipment marked with this symbol may not be disposed of in European domestic or public
disposal systems. Return old or end-of-life equipment to the manufacturer for disposal at no charge to
the user.
2.4 EMC compliance
C A U T I O N
 
This equipment is not intended for use in residential environments and may not provide adequate protection to
radio reception in such environments.
CE (EU)
The equipment meets the essential requirements of EMC Directive 2014/30/EU.
UKCA (UK)
The equipment meets the requirements of the Electromagnetic Compatibility Regulations 2016 (S.I.
2016/1091).
Canadian Radio Interference-Causing Equipment Regulation, ICES-003, Class A:
Supporting test records reside with the manufacturer.
This Class A digital apparatus meets all requirements of the Canadian Interference-Causing
Equipment Regulations.
English   5
```

### PDF p6 原文

```text
Cet appareil numérique de classe A répond à toutes les exigences de la réglementation canadienne
sur les équipements provoquant des interférences.
FCC Part 15, Class "A" Limits
Supporting test records reside with the manufacturer. The device complies with Part 15 of the FCC
Rules. Operation is subject to the following conditions:
1. The equipment may not cause harmful interference.
2. The equipment must accept any interference received, including interference that may cause
undesired operation.
Changes or modifications to this equipment not expressly approved by the party responsible for
compliance could void the user's authority to operate the equipment. This equipment has been tested
and found to comply with the limits for a Class A digital device, pursuant to Part 15 of the FCC rules.
These limits are designed to provide reasonable protection against harmful interference when the
equipment is operated in a commercial environment. This equipment generates, uses and can
radiate radio frequency energy and, if not installed and used in accordance with the instruction
manual, may cause harmful interference to radio communications. Operation of this equipment in a
residential area is likely to cause harmful interference, in which case the user will be required to
correct the interference at their expense. The following techniques can be used to reduce
interference problems:
1. Disconnect the equipment from its power source to verify that it is or is not the source of the
interference.
2. If the equipment is connected to the same outlet as the device experiencing interference, connect
the equipment to a different outlet.
3. Move the equipment away from the device receiving the interference.
4. Reposition the receiving antenna for the device receiving the interference.
5. Try combinations of the above.
2.5 Icons used in illustrations
Manufacturer supplied parts
Use fingers only
Do not use tools
2.6 Product overview
D A N G E R
 
Chemical or biological hazards. If this instrument is used to monitor a treatment process and/or
chemical feed system for which there are regulatory limits and monitoring requirements related to
public health, public safety, food or beverage manufacture or processing, it is the responsibility of the
user of this instrument to know and abide by any applicable regulation and to have sufficient and
appropriate mechanisms in place for compliance with applicable regulations in the event of
malfunction of the instrument.
This sensor is designed to work with a controller for data collection and operation. The sensor can be
used with several controllers. Refer to the controller-specific user manual for more information.
The primary applications for this sensor are municipal and industrial wastewater applications. LDO
sensor technology does not consume oxygen, and can measure DO concentration in low or no-flow
applications. Refer to Figure 1.
This equipment is suitable for use in non-hazardous locations or Class 1, Division 2, Groups A, B, C,
D Hazardous Locations with specified sensors and options when installed per the Hazardous
Location Installation Control Drawing. Always refer to the Control Drawing and applicable electrical
code regulations for proper installation instructions.
6   English
```

### PDF p7 原文

```text
Use only a hazardous location certified sensor and cable lock in hazardous locations. The hazardous
location certified version of this product does not fulfill the requirements of the 94/9/EC Directive
(ATEX Directive).
Figure 1  LDO sensor
1   Sensor cap
3   1-inch NPT
2   Temperature sensor
4   Connector, quick-connect (standard)
2.7 Product components
Make sure that all components shown in Figure 2 have been received. If any items are missing or
damaged, contact the manufacturer or a sales representative immediately.
Figure 2  Product components
1   LDO sc Model 2 sensor
2   Calibration bags (2x)
English   7
```

### PDF p8 原文

```text
Section 3 Electrical installation
3.1 Connect the sensor to a quick-connect fitting (non-hazardous loca-
tion)
1. Connect the sensor cable to the quick-connect fitting of the SC Controller. Refer to Figure 3.
Retain the connector cap to seal the connector opening in case the sensor must be removed.
2. If power is set to on when the sensor is connected:
• SC200 Controller—Select TEST/MAINT > SCAN SENSORS.
• SC1000 Controller—Select SYSTEM SETUP > DEVICE MANAGEMENT > SCANNING FOR
NEW DEVICES.
• SC4500 Controller—No action is necessary. The controller automatically detects new devices.
Figure 3  Connect the sensor to a quick-connect fitting
3.2 Connect the sensor to a quick-connect fitting (hazardous location)
D A N G E R
 
Explosion hazard. Do not connect or disconnect electrical components or circuits to the equipment
unless power has been removed or the area is known to be non-hazardous.
The SC line of controllers are suitable for use in Class 1, Division 2, Groups A, B, C, D Hazardous
Locations. Sensors suitable for Class 1, Division 2, Groups A, B, C, D Hazardous Locations are
clearly marked as certified for Class 1, Division 2 Hazardous Locations.
1. Remove power to the controller.
2. Connect the sensor cable to the quick-connect fitting of the SC Controller. Refer to Figure 3
on page 8.
3. Install a cable lock on the connector. Refer to Figure 4.
4. Supply power to the controller.
8   English
```

### PDF p9 原文

```text
Figure 4  Install the cable lock
3.3 Extension cables
Extension cables are available. Refer to Replacement parts and accessories on page 19.
• SC4500 and SC200 Controllers—400 m (1312 ft)
• SC1000 Controller—100 m (328 ft)
SC200 and SC4500 Controllers—Use a digital termination box if the cable length is more than 100 m
(328 ft). Refer to Replacement parts and accessories on page 19.
3.4 Connect a sensor cable with bare-wires (non-hazardous location)
D A N G E R
 
Electrocution hazard. Always remove power to the instrument before making electrical connections.
D A N G E R
 
Electrocution hazard. High voltage wiring for the controller is connected behind the high voltage
barrier in the controller enclosure. The barrier must remain in place except when installing modules,
or when a qualified installation technician is wiring for power, relays or analog and network cards.
N O T I C E
 
Hard-wiring the sensor to the controller is not an approved method for Class I, Division 2 Hazardous Locations.
If the sensor cable does not have a quick-connect connector1, connect the bare wires of the sensor
cable to the controller as follows:
Note: A sensor cable with bare wires cannot be connected to an SC1000 Controller.
1. Find the conduit wiring kit (9222400) in the shipping carton for the SC200 Controller.
The kit contains four splice connectors.
2. Follow the instructions supplied in the conduit wiring kit to connect the sensor cable to the
controller.
1 For example, if a digital termination box and bulk 4-wire shield cable is used to increase the
sensor cable length.
English   9
```

### PDF p10 原文

```text
Section 4 Sensor installation options
The installation and accessory options available for the sensor are supplied with installation
instructions in the hardware kit. Figure 5 shows several installation options. To order installation
hardware, refer to Replacement parts and accessories on page 19.
Figure 5  Installation options
1   Pole mount
4   Chain mount
2   Float mount
5   Union mount (not seawater sensor compatible)
3   Air blast system mount (not seawater sensor
compatible)
Section 5 Operation
5.1 User navigation
Refer to the controller documentation for keypad description and navigation information.
On the SC200 Controller or SC1000 Controller, push the RIGHT arrow key multiple times to show
more information on the home screen and to show a graphical display.
On the SC4500 Controller, swipe on the main screen to the left or right to show more information on
the home screen and to show a graphical display.
5.2 Configure the sensor
Select the sensor name that is shown on the display. Configure the settings for measurements,
cleaning reminders, data handling and storage.
1. Go to the configuration menu:
• SC4500 Controller—Select the tile of the device, then select Device menu > Settings.
10   English
```

### PDF p11 原文

```text
• SC200 and SC1000 Controllers—Go to the main menu, then select SENSOR SETUP > [select
instrument] > CONFIGURE.
2. Select an option.
Option
Description
Name
(or EDIT NAME)
Changes the name that corresponds to the sensor on the measurement screen.
The name is limited to 16 characters in any combination of letters, numbers,
spaces or punctuation.
Unit
(or SET UNITS)
Temperature (or TEMPERATURE)—Sets the temperature units to °C (default) or
°F.
Measurement (or MAIN MEASURE)—Sets the measurement units to mg/L, ppm
(default) or %.
Altitude/Pressure (or ALT/PRESS)—Sets the units for atmospheric pressure to
altitude (m or ft) or pressure (mmHg or torr).
Altitude/Pressure
(or ALT/PRESS)
Note: Use the Unit (or SET UNITS) option to change the units entered for
Altitude/Pressure (or ALT/PRESS).
Enter the altitude or atmospheric pressure. This value must be accurate to
complete % saturation measurements and calibration in air. Default: 0 ft (sea
level).
Use only absolute pressure, not adjusted. If the absolute air pressure is not
known, enter the altitude. The manufacturer recommends the use of absolute or
actual air pressure as a best practice.
Salinity
(or SALINITY)
Sets the salinity correction value—0.00 (default) to 250.00 parts per thousand
(‰). Refer to Identify the salinity correction value on page 11
Signal average
(or SIGNAL AVERAGE)
Sets a time constant to increase signal stability. The time constant calculates the
average value during a specified time—0 (no average) to 999 seconds (average
of signal value for 999 seconds). Default: 60 seconds.
The Signal average (or SIGNAL AVERAGE) setting increases the time for the
device signal to respond to actual changes in the process.
Cleaning interval
(or CLEAN INTRVL)
Sets the interval for the cleaning reminder (default: 0 days).
The Days remaining to clean (or DAYS TO CLEAN) counter is automatically set
to the Cleaning interval (or CLEAN INTRVL) value (e.g., 30 days). The Days
remaining to clean (or DAYS TO CLEAN) counter is shown on the
Diagnostics/Test (or DIAG/TEST) menu.
To disable the reminder, set to 0.
Reset cleaning interval
(or RESET CLN INTRVL)
Sets the Days remaining to clean (or DAYS TO CLEAN) counter back to the
Cleaning interval (or CLEAN INTRVL) value.
Data logger interval
(or LOG SETUP)
Sets the time interval for data storage in the data log—30 seconds, 1, 2, 5, 10,
15 (default), 30 or 60 minutes
Reset
(or SET DEFAULTS)
Sets the sensor settings back to the factory default settings. Does not change the
calibration slope or offset.
5.2.1
Identify the salinity correction value
Dissolved oxygen measurements in saline samples can show an apparent DO value that is very
different from the actual DO value. To correct for the influence of dissolved salts in a sample, enter a
salinity correction factor.
Note: If the presence or amount of salinity in the process is unknown, consult with the treatment facility engineering
staff.
1. Use a conductivity meter to measure the conductivity of the sample in mS/cm at a reference
temperature of 20 °C (68 °F).
2. Use Table 1 to estimate the salinity correction factor in parts per thousand (‰) saturation.
Note: The chloride ion concentration, in g/kg is equal to the chlorinity of the sample. Salinity is calculated with
the formula: Salinity = 1.80655 × chlorinity.
English   11
```

### PDF p12 原文

```text
Salinity can be calculated with the relationship in section 2520 B of Standard Methods for the
Examination of Water and Wastewater.2
Table 1  Salinity saturation (‰) per conductivity value (mS/cm)
mS/cm
‰
mS/cm
‰
mS/cm
‰
mS/cm
‰
5 
3 
16 
10 
27 
18 
38 
27 
6 
4 
17 
11 
28 
19 
39 
28 
7 
4 
18 
12 
29 
20 
40 
29 
8 
5 
19 
13 
30 
21 
42 
30 
9 
6 
20 
13 
31 
22 
44 
32 
10 
6 
21 
14 
32 
22 
46 
33 
11 
7 
22 
15 
33 
23 
48 
35 
12 
8 
23 
15 
34 
24 
50 
37 
13 
8 
24 
17 
35 
25 
52 
38 
14 
9 
25 
17 
36 
25 
54 
40 
15 
10 
26 
18 
37 
26 
5.3 System configuration
Refer to the controller documentation for system configuration, general controller settings and setup
for outputs and communications.
Section 6 Calibration
The sensor is calibrated to specification at the factory. The manufacturer does not recommend
calibration unless periodically required by regulatory agencies. If calibration is required, let the sensor
come to equilibrium with the process before calibration. Do not calibrate the sensor at setup.
Table 2 shows the calibration options.
Table 2  Calibration options
Option
Description
Air calibration
(or AIR CAL)
Recommended calibration method. This calibration modifies the calibration slope.
Calibration
(or SAMPLE CAL)
Calibration by comparison with a hand-held DO meter. This calibration modifies the
calibration offset.
Reset calibration
(or RESET DFLT CAL)
Resets the calibration gain (slope) and offset to the factory default. Default: gain=1.0,
default offset=0.0 
2 Standard Methods for the Examiniation of Water and Wastewater, 20th Edition. Editors Lenore
S. Clesceri, Arnold E. Greenberg and Andrew D. Eaton, p. 2-48-2-29 (1998). The relationship
between Chlorinity and Oxygen Solubitity is provided in the same reference in 4500-O:I p. 4-131.
12   English
```

### PDF p13 原文

```text
6.1 Calibrate with air
Notes:
• Make sure that calibration bag has water inside.
• Make sure that the seal between the calibration bag and the sensor body is tight.
• Make sure that the sensor is dry when it is calibrated.
• Make sure the air pressure/elevation setting is accurate for the calibration location.
• Allow enough time for the sensor temperature to stabilize to the temperature of the calibration bag
location. A large difference in temperature between the process and the calibration location can
take up to 15 minutes to stabilize.
1. Remove the sensor from the process. Use a wet cloth to clean the sensor.
2. Put the entire sensor in a calibration bag with 25-50 mL of water. Make sure that the sensor cap
is not in contact with the water inside the calibration bag and that no water drops are on the
sensor cap (Figure 6).
3. Use a rubber band, tie or hand to create a tight seal around the sensor body.
4. Let the instrument stabilize for 15 minutes before calibration. Keep the calibration bag out of
direct sunlight during stablization.
5. Make sure that the ALT/PRESS setting is set correctly in the sensor settings. Refer to Configure
the sensor on page 10.
6. Go to the calibration menu:
• SC4500 Controller—Select the tile of the device, then select Device menu > Calibration.
• SC200 and SC1000 Controllers—Go to the main menu, then select SENSOR SETUP > [select
instrument] > CALIBRATE.
7. Select Air calibration (or AIR CAL).
8. Select the option for the output signal during calibration:
Option
Description
Active
(or ACTIVE)
The instrument sends the current measured output value during the calibration procedure.
Hold
(or HOLD)
The sensor output value is held at the current measured value during the calibration
procedure.
Transfer
(or TRANSFER)
A preset output value is sent during calibration. Refer to the controller user manual to
change the preset value.
9. Push OK (or enter).
10. Wait for 15 minutes with the sensor in the bag, so the sensor can adjust to the ambient
temperature.
11. When the reading is stable, push OK (or enter).
12. Review the calibration result:
• "Task was succesfully completed." (or "COMPLETE")—The sensor is calibrated and ready
to measure samples. The slope value is shown.
• "The calibration failed." (or "CAL FAIL")—The calibration slope or offset is outside of
accepted limits. Repeat the calibration. Clean the sensor if necessary. Refer to Clean the
sensor on page 16.
13. Push OK (or enter).
14. Return the sensor to the process, then push OK (or enter).
The output signal returns to the active state and the measured sample value is shown on the
measure screen.
English   13
```

### PDF p14 原文

```text
Figure 6  Air calibration procedure
6.2 Calibrate with the sensor in the process
Calibrate the sensor while the sensor is in the process. A second sensor attached to a hand-held
meter is necessary.
1. Put the second sensor into the process as near as possible to the first sensor.
2. Wait for the DO value to stabilize on the hand-held meter.
3. Go to the calibration menu:
• SC4500 Controller—Select the tile of the device, then select Device menu > Calibration.
• SC200 and SC1000 Controllers—Go to the main menu, then select SENSOR SETUP > [select
instrument] > CALIBRATE.
4. Select Calibration (or SAMPLE CAL).
5. Select the option for the output signal during calibration:
Option
Description
Active
(or ACTIVE)
The instrument sends the current measured output value during the calibration procedure.
Hold
(or HOLD)
The sensor output value is held at the current measured value during the calibration
procedure.
Transfer
(or TRANSFER)
A preset output value is sent during calibration. Refer to the controller user manual to
change the preset value.
6. With the sensor in the sample, push OK (or enter).
7. When the reading is stable, push OK (or enter).
8. Enter the measurement from the second sensor.
9. Push OK (or enter).
10. Review the calibration result:
• "Task was succesfully completed." (or "COMPLETE")—The sensor is calibrated and ready
to measure samples. The offset value is shown.
• "The calibration failed." (or "CAL FAIL")—The calibration slope or offset is outside of
accepted limits. Repeat the calibration. Clean the sensor if necessary. Refer to Clean the
sensor on page 16.
11. Push OK (or enter).
The output signal returns to the active state and the measured sample value is shown on the
measure screen.
14   English
```

### PDF p15 原文

```text
6.3 Exit calibration procedure
1. To exit a calibration, push back.
2. Select an option.
Option
Description
Cancel
(or ABORT)
Stop the calibration. A new calibration must start from the beginning.
Return to calibration
(or BACK TO CAL)
Return to the calibration.
Exit
(or LEAVE)
Exit the calibration temporarily. Access to other menus is allowed. A calibration for a
second sensor (if present) can be started.
SC200 and SC1000 Controller—To return to the calibration, push menu and select
SENSOR SETUP > [Select Sensor].
6.4 Set to factory calibration
To set the sensor back to the factory calibration:
1. Go to the calibration menu:
• SC4500 Controller—Select the tile of the device, then select Device menu > Calibration.
• SC200 and SC1000 Controllers—Go to the main menu, then select SENSOR SETUP > [select
instrument] > CALIBRATE.
2. Select Reset calibration (or RESET DFLT CAL).
Section 7 Sensor data and event logs
The SC Controller provides a data log and an event log for each sensor. The data log stores the
measurement data at selected intervals (user configurable). The event log shows the events that
have occurred.
The data log and event log can be saved in CSV format. Refer to the controller documentation for
instructions.
Section 8 Modbus registers
A list of Modbus registers is available for network communication. Refer to the manufacturer's
website for more information.
Section 9 Maintenance
D A N G E R
 
Multiple hazards. Only qualified personnel must conduct the tasks described in this section of the
document.
D A N G E R
 
Explosion hazard. Do not connect or disconnect electrical components or circuits to the equipment
unless power has been switched off or the area is known to be non-hazardous.
D A N G E R
 
Explosion hazard. Substitution of components may impair suitability for Class 1, Division 2. Do not
replace any component unless power has been switched off and the area is known to be non-
hazardous.
English   15
```

### PDF p16 原文

```text
N O T I C E
 
The hazardous location certified version of this product does not fulfill the requirements of the 94/9/EC Directive
(ATEX Directive).
9.1 Maintenance schedule
N O T I C E
 
Do not disassemble the sensor for maintenance or cleaning.
The maintenance schedule shows minimum intervals for regular maintenance tasks. Perform
maintenance tasks more frequently for applications that cause electrode fouling.
Maintenance task
Recommended minimum frequency
Clean the sensor on page 16
90 days
Inspect the sensor for damage
90 days
Replace the sensor cap on page 16
2 years
Calibration on page 12
As recommended by regulatory agencies
9.2 Set or change the clean interval
Application conditions may need shorter or longer durations between manual sensor cleanings. The
default clean interval is 0 days. To change the cleaning interval, refer to Cleaning interval (or CLEAN
INTRVL) in Configure the sensor on page 10.
9.3 Clean the sensor
Clean the exterior of the sensor with a soft, wet cloth.
Note: If the sensor cap must be removed for cleaning, do not expose the interior of the cap to direct sunlight for
extended periods of time.
9.4 Replace the sensor cap
W A R N I N G
 
Potential explosion hazard. The sensor setup cap is not rated for hazardous location use.
Replacement sensor caps and setup caps are shipped with installation instructions. Refer to the
included instructions to change the cap. After the new sensor cap is installed, make sure that the lot
number on the sensor cap is the same lot number that is read by Modbus. The sensor uses the
calibration information from the sensor cap.
For best performance and accuracy, replace the sensor cap:
• Every two years, or more frequently if necessary
• When routine inspection shows significant erosion of the sensor cap
Section 10 Troubleshooting
10.1 Sensor diagnostic and test menu
1. Go to the diagnostics/test menu:
• SC4500 Controller—Select the tile of the device, then select Device menu >
Diagnostics/Test.
16   English
```

### PDF p17 原文

```text
• SC200 and SC1000 Controllers—Go to the main menu, then select SENSOR SETUP > [select
instrument] > DIAG/TEST.
2. Select an option.
Option
Description
Sensor information
(or SENSOR INFO)
Shows the software version and driver version installed.
Serial number
(or SERIAL NUMBER)
Shows the serial number of the sensor.
Gain correction
(or GAIN CORR)
Adjusts the calibration gain (slope) value (0.50 to 1.5).
Offset correction
(or OFFSET CORR)
Adjusts the calibration offset value (–3.00 to +3.00).
Phase diagnostics
(or PHASE DIAG)
Shows the phase for total, red and blue wavelengths. Updates once per second.
Amplitude diagnostics
(or AMPL DIAG)
Shows the amplitude for red and blue wavelengths. Updates once per second.
Days remaining to clean
(or DAYS TO CLEAN)
Shows the number of days until the next scheduled manual cleaning.
Sensor life
(or SENSOR LIFE)
Shows the number of days until the next scheduled sensor cap replacement.
Service
(or SERVICE)
For Service use only
10.2 Errors
When an error occurs, measurements stop, the measurement screen flashes and all outputs are held
as specified in the controller menu. To show the errors:
• SC4500 Controller—Select the red measurement screen or the small red arrow, or go to the main
menu and select Notifications > Errors.
• SC200 and SC1000 Controllers—Go to the main menu, then select DIAGNOSTICS > [select
instrument] > ERROR LIST.
A list of possible errors is shown in Table 3.
Table 3  Error messages
Error
Possible cause
Resolution
Red amplitude is too low. (value is below 0.01)
(or RED AMPL LOW)
Or
Blue amplitude is too low. (value is below 0.01)
(or BLUE AMPL LOW)
The sensor cap is not
installed, or is not installed
correctly.
Remove the sensor cap and
install it again.
The light path is blocked in
the sensor cap.
Inspect the inside of the sensor
cap and lens.
The sensor is not operating
correctly.
Make sure that the LED is
flashing. Contact the
manufacturer.
10.3 Warning list
When a warning occurs, a warning icon flashes and a message is shown on the bottom of the
controller display. A warning does not affect the operation of the relays and outputs. To show the
warnings:
• SC4500 Controller—Select the yellow measurement screen or the small yellow arrow, or go to the
main menu and select Notifications > Warnings.
English   17
```

### PDF p18 原文

```text
• SC200 and SC1000 Controllers—Go to the main menu, then select DIAGNOSTICS > [select
instrument] > WARNING LIST.
A list of possible warnings is shown in Table 4.
Table 4  Warning messages
Warning
Definition
Resolution
EEPROM setup error
(or EE SETUP ERR)
Storage is corrupt. The
values have been set to
the factory default.
Contact technical support.
EEPROM error
(or EE RSRVD ERR)
Temperature < 0 °C
(or TEMP < 0 °C)
The process temperature
is below 0 °C (32 °F)
Increase the process temperature or
stop use until the process
temperature is in the sensor
specification range.
Temperature > 50 °C
(or TEMP > 50 °C)
The process temperature
is above 50 °C (120 °F)
Decrease the process temperature
or stop use until the process
temperature is in the sensor
specification range.
Red amplitude is too low.
(or RED AMPL LOW)
Value falls below 0.03 
Refer to Errors on page 17.
Red amplitude is too high.
(or RED AMPL HIGH)
Value is greater than
0.35 
Call technical support.
Blue amplitude is too low.
(or BLUE AMPL LOW)
Value is below 0.03 
Refer to Errors on page 17.
Blue amplitude is too high.
(or BLUE AMPL HIGH)
Value is greater than
0.35 
Call technical support.
Sensor cap lot code missing.
(or CAP CODE FAULT)
The sensor cap code has
become corrupt. The
code has been reset
automatically to the
default cap and lot codes.
Complete the sensor setup cap
procedure. If no setup cap is
available for the sensor cap, call
technical support.
10.4 Event list
Events are saved to the event log and are not shown on the controller. Refer to the controller
documentation for instructions on how to download the event log. Table 5 shows the events that are
logged.
Table 5  Event list
Event
Description
Altitude/Pressure units
(or ALT/PRESS UNITS)
Atmospheric pressure or altitude units were changed.
Altitude/Pressure
(or ALT/PRESS)
The altitude or atmospheric pressure was changed.
Temperature
(or TEMP UNITS)
The temperature units were changed.
Measurement unit
(or SET UNITS)
The measurement units were changed.
Salinity
(or SALINITY)
The salinity correction value was changed.
18   English
```

### PDF p19 原文

```text
Table 5  Event list (continued)
Event
Description
Set defaults
(or SET DEFAULTS)
The sensor settings were set to the default values.
Cleaning interval
(or CLEAN INTRVL)
The time between sensor cleaning has changed.
Section 11 Replacement parts and accessories
W A R N I N G
 
Personal injury hazard. Use of non-approved parts may cause personal injury, damage to the
instrument or equipment malfunction. The replacement parts in this section are approved by the
manufacturer.
Note: Product and Article numbers may vary for some selling regions. Contact the appropriate distributor or refer to
the company website for contact information.
Replacement items
Description
Item no.
Calibration bag
5796600 
Replacement Sensor Cap Kit
9021100 
Accessories
Description
Item no.
Digital extension cable, 1 m (3.2 ft)
6122400 
Digital extension cable, 7.7 m (25 ft)
5796000 
Digital extension cable, 15 m (50 ft)
5796100 
Digital extension cable, 31 m (101 ft)
5796200 
Cable lock for sensor connector, C1D2 hazardous locations
6139900 
Digital termination box for SC200 and SC4500 Controllers
5867000 
Digital extension cable with cable lock, 1 m (3.2 ft)
6122401 
Digital extension cable with cable lock, 7.7 m (25 ft)
5796001
Digital extension cable with cable lock, 15 m (50 ft)
5796101
Digital extension cable with cable lock, 31 m (101 ft)
5796201
High output air blast cleaning system, 115 V (not rated for use in hazardous locations)
6860000 
High output air blast cleaning system, 230 V (not ATEX rated for use in hazardous locations)
6860100 
Hardware kit for pole mount (PVC)
9253000 
Hardware kit for float mount (PVC)
9253100 
Hardware kit for air blast mount
9253500 
Hardware kit for chain mount (stainless steel)
LZX914.99.11200 
Hardware kit for union mount
9257000 
English   19
```

