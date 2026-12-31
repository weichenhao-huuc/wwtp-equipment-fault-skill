# Hach 3400 系列接触式电导率传感器（Contacting Conductivity Sensors）用户手册摘录

- 文档号：`DOC023.98.80078`
- 标题：`Contacting Conductivity Sensors`
- 版本/日期：`02/2023, Edition 2`
- 语言/页数：多语合订本，PDF 共 446 页；英文部分为封面后 PDF p3–p19（印刷页 3–19），其余为德、意、法、西、葡等 24 种语言对照
- 原厂/品牌：Hach Company（哈希）
- 官方 URL：https://cdn.hach.com/7FYZVWYB/at/b4tfjqnx8qx6fx4rgvmgsc/DOC0239880078_2ed.pdf
- 摘录日期：2026-12-31
- 来源性质：Hach 官方域名 `cdn.hach.com` 直接托管的原厂完整多语 User Manual PDF，`official_pdf`（2026-12-31 本机下载核对：2,874,867 B，PDF 446 页）。
- 说明：本文件保留英文部分 PDF p3–p19 的完整原文（仅清理 PDF 自动换行/多余空行，不改词句），供逐字溯源；中文译文、A1/A2 汇总见共享施工单 A 区。quote 一律取本文件英文原文。
- 覆盖范围：Hach 接触式电导率传感器 3422 / 3433 / 3444 / 3455 系列本体及手册所列传感器侧组成（钛/石墨/316 不锈钢电极、PTFE/PEEK 绝缘、FKM/FPM 或全氟弹性体 O 形圈、Ryton 本体、Pt 1000 RTD 温度元件、传感器电缆、Modbus 数字接口/传感器模块或 sc digital gateway 接线、安装接口/压缩接头/流通池/浸没或卫生型安装硬件按手册所列）；支持 Conductivity（电导率）、TDS、Salinity（盐度）和 Resistivity（电阻率）四种测量模式，同一硬件按设置切换，不拆成多条系列。
- 边界：只收传感器本体及手册所列传感器侧组成；不并入 SC4500/SC 系列控制器主机、电导率模块（LXZ525.99.D0004）、sc digital gateway（6120700）、PLC/控制柜、采样泵/采样系统/独立过滤清洗恒温冷却脱气系统、加药装置、便携式/实验室/手持电导率仪、TDS 笔、盐度计、电阻率仪/台式电导率仪，以及 pH/ORP/余氯/浊度/溶解氧/COD/氨氮等其他分析仪。控制器只作为报警显示、诊断菜单、输出保持和数据记录的人机界面背景，不把控制器主机、继电器、通信/供电故障写成传感器本体原因。
- 主源选择说明：任务线索首选 Hach 3700 Series sc 感应式电导率传感器；本轮核查 3700 官方公开资料为 Basic User Manual（DOC023.97.80079，07/2018 Edition 3）或旧版/样册，只有安装、校准、维护和“间歇数据/测试传感器”等基础排查，没有按行可核对的完整错误/警告表，不满足逐行故障表门槛；按候选顺序改用官方完整 User Manual《Contacting Conductivity Sensors》（DOC023.98.80078，02/2023 Edition 2，覆盖 3422/3433/3444/3455 系列）作唯一 active 主源，不拼接 3700 或其他厂家/系列。所选主源第 6 章 Table 5 Error list 9 行（6.4-r1–r9）、Table 6 Warning list 11 行（6.5-r1–r11）共 20 条可逐行核对的原因/处置记录，满足门槛。
- 编号规则：`6.4-rN` = Section 6.4 Table 5 Error list 第 N 行；`6.5-rN` = Section 6.5 Table 6 Warning list 第 N 行；Table 7 Event list 为事件记录，不单独作为故障条目（其“The calibration failed.”等校准事件由 4.4.3/4.4.4 校准流程文字说明，未列处置表，不单立原因）。

## 手册英文原文 PDF p3

```text
Table of Contents
1 Specifications on page 3
2 General information on page 4
3 Installation on page 6
4 Operation on page 7
5 Maintenance on page 13
6 Troubleshooting on page 14
7 Replacement parts and accessories on page 18
Section 1 Specifications
Specifications are subject to change without notice.
Specification Details
Pollution degree 2 
Overvoltage category I
Protection class III
Altitude 2000 m (6562 ft) maximum
Operating temperature -20 to 60 °C (-4 to 140 °F)
Storage temperature -20 to 70 °C (-4 to 158 °F)
Weight Approximately 1 kg (2.2 lbs)
Wetted materials 3422 series—Titanium electrodes (316 stainless steel outer electrode for
extended sensor body style used with ball valve assembly), PTFE insulator,
and treated FKM/FPM O-ring seals
3433 series—Graphite electrodes, Ryton body, and FKM/FPM O-ring seals
3444 series—316 stainless steel and titanium electrodes, PEEK insulator,
and fluoroelastomer O-ring seals
3455 series—316 stainless steel electrodes, PTFE insulator, and
perfluoroelastomer O-ring seals
Sensor cable 4-conductor (plus 2 shields), 6 m (20 ft); rated at 150 °C (302 °F)
Measuring range Cell constant 0.05—0–100 μS/cm
Cell constant 0.5—0–1000 μS/cm
Cell constant 1—0–2000 μS/cm
Cell constant 5—0–10,000 μS/cm
Cell constant 10—0–200,000 μS/cm
Response time 90% of reading within 30 seconds of step change
Repeatability/precision
(0–20 μS/cm)
±0.1 μS/cm
Repeatability/precision
(20–200,000 μS/cm)
±0.5% of reading
Maximum flow rate 0–3 m/s (0–10 ft/s)
English   3
```

## 手册英文原文 PDF p4

```text
Specification Details
Temperature/pressure limit 3422 series—Kynar fitting: 150 °C at 1.7 bar (302 °F at 25 psi) or 36 °C at
10.3 bar (97 °F at 150 psi); stainless steel fitting: 150 °C at 13.7 bar (302 °F
at 200 psi); stainless steel ball valve: 125 °C at 10.3 bar (302 °F at 150 psi)
3433 series—150 °C at 6.8 bar (302 °F at 100 psi) or 20 °C at 13.7 bar
(68 °F at 200 psi)
3444 series— Integral cord grip: 200 °C at 20.7 bar (392 °F at 300 psi);
integral polypropylene J-box head: 92 °C at 20.7 bar (198 °F at 300 psi);
integral aluminum or 316 SS J-box head: 200 °C at 20.7 bar (392 °F at
300 psi)
3455 series—When used with manufacturer-supplied sanitary mount
hardware assemblies: 125 °C at 10.3 bar (257 °F at 150 psi). Other brands of
mounting hardware assemblies and sanitary clamps may decrease the rating.
Transmission distance 100 m (328 ft) maximum or 1000 m (3280 ft) maximum when used with a
termination box
Temperature measurement
range
-10 to 135 °C (14 to 275 °F)
Temperature element Pt 1000 RTD
Calibration methods Zero calibration, 1-point conductivity calibration, 1-point temperature
calibration
Sensor interface Modbus
Certifications Listed by ETL for use in Class I, Division 2, Groups A, B, C, D, temperature
code T4 hazardous locations with a Hach sc controller; Conforms to CE
Warranty 1 year; 2 years (EU)
Section 2 General information
In no event will the manufacturer be liable for damages resulting from any improper use of product or
failure to comply with the instructions in the manual. The manufacturer reserves the right to make
changes in this manual and the products it describes at any time, without notice or obligation.
Revised editions are found on the manufacturer’s website.
2.1 Safety information
The manufacturer is not responsible for any damages due to misapplication or misuse of this product
including, without limitation, direct, incidental and consequential damages, and disclaims such
damages to the full extent permitted under applicable law. The user is soley responsible to identify
critical application risks and install appropriate mechanisms to protect processes during a possible
equipment malfunction.
Please read this entire manual before unpacking, setting up or operating this equipment. Pay
attention to all danger and caution statements. Failure to do so could result in serious injury to the
operator or damage to the equipment.
Make sure that the protection provided by this equipment is not impaired. Do not use or install this
equipment in any manner other than that specified in this manual.
2.1.1 Use of hazard information
D A N G E R 
Indicates a potentially or imminently hazardous situation which, if not avoided, will result in death or serious injury.
W A R N I N G 
Indicates a potentially or imminently hazardous situation which, if not avoided, could result in death or serious
injury.
4   English
```

## 手册英文原文 PDF p5

```text
C A U T I O N 
Indicates a potentially hazardous situation that may result in minor or moderate injury.
N O T I C E 
Indicates a situation which, if not avoided, may cause damage to the instrument. Information that requires special
emphasis.
2.1.2 Precautionary labels
Read all labels and tags attached to the instrument. Personal injury or damage to the instrument
could occur if not observed. A symbol on the instrument is referenced in the manual with a
precautionary statement.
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
English   5
```

## 手册英文原文 PDF p6

```text
Figure 1  Sensor styles
1   Compression, 0.5-in. diameter 4   Sanitary (CIP) style
2   Compression, 0.75-in. diameter 5   Non-metallic general purpose
3   Compression, Teflon tip, 0.75-in. diameter 6   Boiler/condensate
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
• Install the sensor where the sample that comes into contact with the sensor is representative of
the entire process.
• Refer to Replacement parts and accessories on page 18 for the available mounting hardware.
• Refer to the instructions supplied with the mounting hardware for installation information.
• Calibrate the sensor before use. Refer to Calibrate the sensor on page 10.
For examples of sensors in different applications, refer to Figure 2. Mounting hardware for T-mount,
end of pipe immersion and wall insertion is customer-supplied.
Always consider the temperature and pressure rating of the mounting hardware that is used to install
the sensor. The hardware material usually limits the temperature and pressure rating of the system.
6   English
```

## 手册英文原文 PDF p7

```text
Figure 2  Mounting examples
1   Flow-thru T-mount, ¾ or ½-in.
NPT tee
4   End of pipe immersion 7   Ball valve insertion,
compression-style sensor with
extended sensor body2   Non-metallic sensor, flow-thru T-
mount, ¾-in. NPT
5   Sanitary (CIP) flange mount
3   Non-metallic sensor, end of pipe
immersion
6   Boiler wall insertion mount
3.2 Connect the sensor to an SC Controller
Use one of the options that follows to connect the sensor to an SC Controller:
• Install a sensor module in the SC Controller. Then, connect the bare wires of the sensor to the
sensor module. The sensor module converts the analog signal from the sensor to a digital signal.
• Connect the bare wires of the sensor to an sc digital gateway, then connect the sc digital gateway
to the SC Controller. The digital gateway converts the analog signal from the sensor to a digital
signal.
Refer to the instructions supplied with the sensor module or sc digital gateway.
Section 4 Operation
W A R N I N G 
Fire hazard. This product is not designed for use with flammable liquids.
4.1 User navigation
Refer to the controller documentation for the touchscreen description and navigation information.
English   7
```

## 手册英文原文 PDF p8

```text
4.2 Configure the sensor
Use the Settings menu to enter a sensor name and select the type of sensor. Change options for
measurement, calibration, data handling and storage.
1. Select the main menu icon, then select Devices. A list of all of the available devices shows.
2. Select the sensor and select Device menu > Settings.
3. Select an option.
• For sensors connected to a conductivity module, refer to Table 1.
• For sensors connected to an sc digital gateway, refer to Table 2.
Table 1  Sensors connected to conductivity module
Option Description
Name Changes the name that corresponds to the sensor on the top of the measurement
screen. The name is limited to 16 characters in any combination of letters, numbers,
spaces or punctuation.
Sensor S/N Lets the user enter the serial number of the sensor. The serial number is limited to
16 characters in any combination of letters, numbers, spaces or punctuation.
Measurement type Changes the measured parameter to Conductivity (default), TDS (total dissolved solids),
Salinity or Resistivity. When the parameter is changed, all other configured settings are
reset to the default values.
Format Changes the number of decimal places that are shown on the measurement screen to
Auto (default), X.XXX, XX.XX, XXX.X or XXXX. When Auto is selected, the decimal
places automatically change.
Unit Changes the units for the selected measurement—conductivity: μS/cm (default), mS/cm,
μS/m, mS/m or S/m; resistivity: MΩ (default), kΩ, Ωcm or Ωm; TDS: ppm (default) or ppb;
salinity: 0/00 (ppt)
Temperature Sets the temperature units to °C (default) or °F.
T-compensation Adds a temperature-dependent correction to the measured value—Linear (default:
2.0%/°C, 25 °C), Ammonia, Temperature compensation table, None, Natural water or
Pure water.
When Temperature compensation table is selected, the user can enter x,y (%/°C, °C)
points in ascending order.
Note: The Natural water and Pure water options are not available when the Measurement type setting is
set to TDS.
TDS (total dissolved
solids)
Note: The TDS (total dissolved solids) setting is only available when the Measurement type setting is
set to TDS.
Sets the factor that is used to convert conductivity to TDS—NaCl (default) or Custom
(enter a factor between 0.01 and 99.99 ppm/µS, default: 0.49 ppm/µS).
Cell constant
parameters
Select the cell constant K.—Sets the cell constant range to 0.05, 0.5, 1.0 (default), 5.00,
10.0, or 0.01, 0.1, 1.0 Polymetron.
Cell constant—Enters the actual certified K value from the label on the sensor cable.
When the certified K value is entered, the calibration curve is defined.
Cable length Sets the actual length of the sensor cable to improve measurement accuracy (default:
20 ft (Polymetron sensors default: 5 ft)).
Temperature
element
Sets the temperature element for automatic temperature compensation to PT100,
PT1000 (default) or Manual. If no element is used, set to Manual and set a value for
temperature compensation (default: 25 °C).
When Temperature element is set to PT100 or PT1000, refer to Adjust the T-factor for
non-standard cable lengths on page 10 to set the Temperature factor setting.
Note: If Temperature element is set to Manual and the sensor is replaced or the sensor days are reset,
Temperature element automatically changes back to the default setting (PT1000).
8   English
```

## 手册英文原文 PDF p9

```text
Table 1  Sensors connected to conductivity module (continued)
Option Description
Filter Sets a time constant to increase signal stability. The time constant calculates the average
value during a specified time—0 (no effect, default) to 200 seconds (average of signal
value for 200 seconds). The filter increases the time for the sensor signal to respond to
actual changes in the process.
Data logger interval Sets the time interval for sensor and temperature measurement storage in the data log—
5, 30 seconds or 1, 2, 5, 10, 15 (default), 30, 60 minutes
Reset to default
values
Sets the Settings menu to the factory default settings and resets the counters. All sensor
information is lost.
Table 2  Sensors connected to sc digital gateway
Option Description
Name Changes the name that corresponds to the sensor on the top of the measure screen. The
name is limited to 12 characters in any combination of letters, numbers, spaces or
punctuation.
Measurement type Changes the measured parameter to Conductivity (default), Resistivity, TDS (total
dissolved solids) or Salinity. When the parameter is changed, all other configured
settings are reset to the default values.
Unit Changes the units for the selected measurement—conductivity: μS/cm (default) or
mS/cm; resistivity: MΩ (default) or kΩ; TDS: ppm (default) or ppb; salinity: 0/00 (ppt)
Temperature Sets the temperature units to °C (default) or °F.
Format Changes the number of decimal places that are shown on the measurement screen to
X.XXX, XX.XX, XXX.X or XXXX (default).
Filter Sets a time constant to increase signal stability. The time constant calculates the average
value during a specified time—0 (no effect, default) to 60 seconds (average of signal
value for 60 seconds). The filter increases the time for the sensor signal to respond to
actual changes in the process.
Data logger interval Sets the time interval for sensor and temperature measurement storage in the data log—
Disabled, 5, 10, 15, 30 seconds, 1, 5, 10, 15 (default), 30 minutes or 1, 2, 6, 12 hours
TDS (total dissolved
solids)
Note: The TDS (total dissolved solids) setting is only available when the Measurement type setting is
set to TDS.
Sets the factor that is used to convert conductivity to TDS—NaCl (default) or User
defined entries (enter a factor between 0.01 and 99.99 ppm/µS, default: 0.492 ppm/µS).
Cell constant
parameters
Select the cell constant K.—Sets the cell constant range to 0.01, 0.05, 0.10, 0.5 (default),
1.0 HACH, 1.0 Polymetron, 5.00 or 10.0.
Cell constant—Enters the actual certified K value from the label on the sensor cable.
When the certified K value is entered, the calibration curve is defined.
T-compensation Adds a temperature-dependent correction to the measured value—Linear (default:
2.0%/°C, 25 °C), Ammonia, Natural water, User compensation table or None.
When User compensation table is selected, the user can enter x,y (%/°C, °C) points in
ascending order.
Note: The Natural water option is not available when the Measurement type setting is set to TDS.
Temperature sensor Sets the temperature element for automatic temperature compensation to Manual,
PT100 or PT1000 (default). If no element is used, set to Manual and set a value for
temperature compensation (default: 25 °C).
When Temperature sensor is set to PT100 or PT1000, refer to Adjust the T-factor for
non-standard cable lengths on page 10 to set the Factor selection setting.
Note: If Temperature sensor is set to Manual and the sensor is replaced or the sensor days are reset,
the Temperature sensor setting automatically changes back to the default setting (PT1000).
English   9
```

## 手册英文原文 PDF p10

```text
Table 2  Sensors connected to sc digital gateway (continued)
Option Description
Alternating current
frequency
Selects the power line frequency to get the best noise rejection. Options: 50 or 60 Hz
(default).
Reset setup Sets the Settings menu to the factory default settings and resets the counters. All sensor
information is lost.
4.3 Adjust the T-factor for non-standard cable lengths
When the sensor cable is extended or shortened from the standard 6 m (20 ft), the resistance of the
cable changes. This change reduces the accuracy of temperature measurements. To correct for this
difference, calculate a new T-factor.
1. Measure the temperature of a solution with the sensor and with an independent, reliable
instrument such as a thermometer.
2. Record the difference between the temperature measured from the sensor and from the
independent source (actual).
For example, if the actual temperature is 50 °C and the sensor reading is 53 °C, the difference is
3 °C.
3. Multiply this difference by 3.85 to get the adjustment value.
Example: 3 x 3.85 = 11.55.
4. Calculate a new T-factor:
• Sensor temperature > actual—add the adjustment value to the T-factor that is on the label on
the sensor cable
• Sensor temperature < actual—subtract the adjustment value from the T-factor that is on the
label on the sensor cable
5. Select Settings > Temperature element (or Temperature sensor) > Temperature factor (or
Factor selection) and enter the new T-factor.
4.4 Calibrate the sensor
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
4.4.1 About sensor calibration
Two methods can be used to calibrate the conductivity sensor:
• Dry cal—enter the unique cell constant K and T-factor from the sensor label in the Settings > Cell
constant parameters menu to define the calibration curve.
• Wet cal—use air (Zero Cal) and a reference solution or process sample of known value to define a
calibration curve. A reference solution calibration is recommended for best accuracy. When the
10   English
```

## 手册英文原文 PDF p11

```text
process sample is used, the reference value must be determined with a secondary verification
instrument. Be sure to enter the T-factor in Temperature element of the Settings menu for accurate
temperature compensation.
During calibration, data is not sent to the datalog. Thus, the datalog can have areas where the data is
intermittent.
4.4.2 Change calibration options
For sensors connected to a conductivity module, the user can set a reminder or include an operator
ID with calibration data from the Calibration options menu.
Note: This procedure is not applicable to sensors connected to an sc digital gateway.
1. Select the main menu icon, then select Devices. A list of all of the available devices shows.
2. Select the sensor and select Device menu > Calibration.
3. Select Calibration options.
4. Select an option.
Option Description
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
4.4.3 Zero calibration procedure
Use the zero calibration procedure to define the unique zero point of the conductivity sensor. The
zero point must be defined before the sensor is calibrated for the first time with a reference solution
or process sample.
1. Remove the sensor from the process. Wipe the sensor with a clean towel or use compressed air
to make sure the sensor is clean and dry.
2. Select the main menu icon, then select Devices. A list of all of the available devices shows.
3. Select the sensor and select Device menu > Calibration.
4. Select Zero calibration (or 0-point calibration).
5. Select the option for the output signal during calibration:
Option Description
Active The instrument sends the current measured output value during the calibration procedure.
Hold The sensor output value is held at the current measured value during the calibration procedure.
Transfer A preset output value is sent during calibration. Refer to the controller user manual to change the
preset value.
6. Hold the dry sensor in the air and push OK.
7. Do not push OK until the calibration result shows on the display.
8. Review the calibration result:
• "The calibration was successfully completed."—The sensor is calibrated and ready to measure
samples. The slope and/or offset values are shown.
• "The calibration failed." —The calibration slope or offset is outside of accepted limits. Repeat
the calibration with fresh reference solutions. Clean the sensor if necessary.
English   11
```

## 手册英文原文 PDF p12

```text
9. Push OK.
10. Proceed to the calibration with a reference solution or process sample.
4.4.4 Calibration with the process sample
The sensor can remain in the process sample, or a portion of the process sample can be removed
for calibration. The reference value must be determined with a secondary verification instrument.
Note: If the sensor is calibrated for the first time, be sure to complete the zero calibration first.
1. Select the main menu icon, then select Devices. A list of all of the available devices shows.
2. Select the sensor and select Device menu > Calibration.
3. Select Calibration (or 1-point value calibration).
Note: Use the Measurement type setting to change the parameter that is calibrated.
4. Select the option for the output signal during calibration:
Option Description
Active The instrument sends the current measured output value during the calibration procedure.
Hold The sensor output value is held at the current measured value during the calibration procedure.
Transfer A preset output value is sent during calibration. Refer to the controller user manual to change the
preset value.
5. With the sensor in the process sample, push OK.
The measured value is shown.
6. Wait for the value to stabilize and push OK.
Note: The screen may advance to the next step automatically.
7. Measure the conductivity (or other parameter) value with a secondary verification instrument. Use
the arrow keys to enter the measured value and push OK.
8. Review the calibration result:
• "The calibration was successfully completed."—The sensor is calibrated and ready to measure
samples. The slope and/or offset values are shown.
• "The calibration failed." —The calibration slope or offset is outside of accepted limits. Repeat
the calibration with fresh reference solutions. Clean the sensor if necessary.
9. Push OK to continue.
10. Return the sensor to the process and push OK.
The output signal returns to the active state and the measured sample value is shown on the
measurement screen.
4.4.5 Temperature calibration
The instrument is calibrated at the factory for accurate temperature measurement. The temperature
can be calibrated to increase accuracy.
1. Put the sensor in a container of water.
2. Measure the temperature of the water with an accurate thermometer or independent instrument.
3. Select the main menu icon, then select Devices. A list of all of the available devices shows.
4. Select the sensor and select Device menu > Calibration.
5. Select 1-point temperature calibration (or Temperature adjustment).
6. Enter the exact temperature value and push OK.
7. Return the sensor to the process.
12   English
```

## 手册英文原文 PDF p13

```text
4.4.6 Exit calibration procedure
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
4.4.7 Reset the calibration
The calibration can be reset to the factory default settings. All sensor information is lost.
1. Select the main menu icon, then select Devices. A list of all of the available devices shows.
2. Select the sensor and select Device menu > Calibration.
3. Select Reset to default calibration values or Reset to calibration defaults (or Reset setup),
then push OK.
4. Push OK again.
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
English   13
```

## 手册英文原文 PDF p14

```text
5.1 Clean the sensor
Pre-requisite: Prepare a mild soap solution with warm water and dishwashing detergent, Borax
hand soap or a similar soap.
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
Always calibrate the sensor after maintenance procedures are done.
Section 6 Troubleshooting
6.1 Intermittent data
During calibration, data is not sent to the datalog. Thus, the datalog can have areas where the data is
intermittent.
6.2 Test the conductivity sensor
If a calibration fails, first complete the maintenance procedures in Maintenance on page 13.
1. Disconnect the sensor wires.
2. Use an ohmmeter to test the resistance between the sensor wires as shown in Table 3.
Note: Be sure that the ohmmeter is set to its highest range for all infinite (open circuit) resistance readings.
Table 3  Conductivity resistance measurements
Measurement points Resistance
Between blue and white wires 1089–1106 ohms at 23–27 °C
Between red wire and sensor body Less than 5 ohms
Between black wire and inner electrode Less than 5 ohms
Between black and red wires Infinite (open circuit)
Between black and white wires Infinite (open circuit)
Between red and white wires Infinite (open circuit)
Between red and inner shield wires Infinite (open circuit)
Between black and inner shield wires Infinite (open circuit)
Between white and inner shield wires Infinite (open circuit)
Between outer and inner shield wires Infinite (open circuit)
If one or more of the measurements is incorrect, call technical support. Supply technical support with
the serial number of the sensor and the resistance values measured.
14   English
```

## 手册英文原文 PDF p15

```text
6.3 Diagnostics/Test menu
The Diagnostics/Test menu shows current and historical information about the sensor. Refer to 
Table 4. Push the main menu icon, then select Devices. Select the device and select Device menu
> Diagnostics/Test.
Table 4   Diagnostics/Test menu
Option Description
Module information For sensors connected to a conductivity module only—Shows the version and the serial
number of the conductivity module.
Sensor information For sensors connected to a conductivity module—Shows the sensor name and the
serial number entered by the user.
For sensors connected to an sc digital gateway—Shows the sensor model number and
the sensor serial number. Shows the software version and driver version installed.
Last calibration For sensors connected to a conductivity module only—Shows the number of days since
the last calibration was done.
Calibration history For sensors connected to a conductivity module—Shows the date and time of the
previous calibrations.
For sensors connected to an sc digital gateway—Shows a list of the calibrations and the
details for each calibration.
Reset the calibration
history
For sensors connected to a conductivity module only—For service use only
Sensor signals
(or Signals)
For sensors connected to a conductivity module only—Shows the current sensor signal
and the measurement range.
For sensors connected to an sc digital gateway—Shows the conductivity counter value
and temperature sensor resistance.
Sensor days
(or Counter)
Note: The Sensor days (or Counter) option is not available for contacting conductivity sensors that
are connected to an sc digital gateway.
Shows the number of days that the sensor has been in operation.
For sensors connected to an sc digital gateway—Select Counter to show the number of
days that the sensor has been in operation. To reset the counter to zero, select Reset.
Reset the Sensor days counter when the sensor is replaced.
Reset For sensors connected to a conductivity module only—Sets the Sensor days counter to
zero.
Reset the Sensor days counter when the sensor is replaced.
Factory calibration For sensors connected to a conductivity module only—For service use only
6.4 Error list
When an error occurs, the reading on the measurement screen flashes and all outputs are held when
specified in the Controller > Outputs menu. The screen changes to red. The diagnostics bar shows
the error. Push on the diagnostic bar to show the errors and warnings. As an alternative, push the
main menu icon, then select Notifications > Errors.
English   15
```

## 手册英文原文 PDF p16

```text
A list of possible errors is shown in Table 5.
Table 5  Error list
Error Description Resolution
Conductivity is too
high. • The measured value is not within the range selected for the
Conductivity unit setting.
• The measured value is >
2,000,000 µS/cm, 1,000,000 ppm or
20,000 ppt.
Make sure that the sensor is configured for the
correct cell constant.
Conductivity is too
low.
The measured value is < 0 µS/cm,
0 ppm or 0 ppt.
Make sure that the sensor is configured for the
correct cell constant.
Zero is too high. The zero calibration value is
> 500,000 counts.
Make sure that the sensor is held in air during
zero calibration and is not located near radio
frequency or electromagnetic interference.
Make sure that the cable is shielded by metal
conduit.
Zero is too low. The zero calibration value is
< –500,000 counts.
Temperature is too
high.
The measured temperature is
> 130 °C.
Make sure that the correct temperature
element is selected. Refer to Configure the
sensor on page 8.
Temperature is too
low.
The measured temperature is
< –10 °C.
ADC failure The analog to digital conversion failed. Power off and power on the controller. Contact
technical support.
Sensor is missing. The sensor is missing or disconnected. Examine the wiring and connections for the
sensor and for the module (or digital gateway).
Make sure that the terminal block is fully
inserted into the module, if applicable.
Measurement value
is out of range.
The sensor signal is outside of the
accepted limits for the cell constant
that is used (0.01 and 0.05:
100 µS/cm; 0.5: 1000 µS/cm; 1:
2000 µS/cm; 5: 10,000 µS/cm; 10:
200,000 µS/cm).
Make sure that the sensor is configured for the
correct cell constant.
6.5 Warning list
A warning does not affect the operation of menus, relays and outputs. The screen changes to an
amber color. The diagnostics bar shows the warning. Push on the diagnostic bar to show the errors
and warnings. As an alternative, push the main menu icon, then select Notifications > Warnings.
A list of possible warnings is shown in Table 6.
Table 6  Warning list
Warning Description Resolution
Zero is too high. The zero calibration value is
>300,000 counts.
Make sure that the sensor is held in air during
zero calibration and is not located near radio
frequency or electromagnetic interference.
Make sure that the cable is shielded by metal
conduit.
Zero is too low. The zero calibration value is
< –300,000 counts.
Temperature is too
high.
The measured temperature is >
100 °C.
Make sure that the sensor is configured for
the correct temperature element.
Temperature is too low. The measured temperature is < 0 °C.
Calibration is overdue. The Cal Reminder time has expired. Calibrate the sensor.
16   English
```

## 手册英文原文 PDF p17

```text
Table 6  Warning list (continued)
Warning Description Resolution
The device is not
calibrated.
The sensor has not been calibrated. Calibrate the sensor.
Replace a sensor. The Sensor days counter is more
than the interval selected for sensor
replacement. Refer to Configure the
sensor on page 8.
Replace the sensor. Reset the Sensor days
counter on the Diagnostics/Test > Reset
menu (or Diagnostics/Test > Counter menu.
Calibration is in
progress…
A calibration was started but not
completed.
Return to calibration.
Outputs on hold During calibration, the outputs were
set to hold for a selected time.
The outputs will become active after the
selected time period. As an alternative,
remove and then supply power to the
controller.
Linear temperature
compensation is out of
range.
The user-defined linear temperature
compensation is out of range.
The value must be between 0 and 4%/°C; 0 to
200 °C.
Temperature
compensation table is
out of range.
The user-defined temperature
compensation table is out of range.
The temperature is above or below the
temperature range defined by the table.
6.6 Event list
The diagnostic bar shows current activities such as configuration changes, alarms, warning
conditions, etc. A list of possible events is shown in Table 7. Previous events are recorded in the
event log, which can be downloaded from the controller. Refer to the controller documentation for
data retrieval options.
Table 7  Event list
Event Description
Calibration ready The sensor is ready for calibration.
The calibration is OK. The current calibration is good.
The time has expired. The stabilization time during calibration expired.
The calibration failed. The calibration failed.
The calibration is high. The calibration value is above the upper limit.
K is out of range. The cell constant K is out of range for the current calibration.
The reading is unstable. The reading during calibration was unstable.
Change in configuration float value The configuration was changed—floating point type.
Change in configuration text value The configuration was changed—text type.
Change in configurationint value The configuration was changed—integer value type.
Change in configuration The configuration was reset to the default options.
Power is on. The power was turned on.
ADC failure The analog to digital conversion failed (hardware failure).
Flash erase The flash memory was erased.
Temperature The recorded temperature is too high or too low (-20 to 200 °C).
The sample calibration was started. Start of calibration for conductivity
English   17
```

## 手册英文原文 PDF p18

```text
Table 7  Event list (continued)
Event Description
The sample calibration is completed. End of calibration for conductivity
The zero calibration was started. Start of zero calibration
The zero calibration is completed. End of zero calibration
Section 7 Replacement parts and accessories
W A R N I N G 
Personal injury hazard. Use of non-approved parts may cause personal injury, damage to the
instrument or equipment malfunction. The replacement parts in this section are approved by the
manufacturer.
Note: Product and Article numbers may vary for some selling regions. Contact the appropriate distributor or refer to
the company website for contact information.
Consumables
Description Quantity Item no.
Conductivity reference solution, 100 µS/cm 1 L 25M3A2000-100 
Conductivity reference solution, 500 µS/cm 1 L 25M3A2000-500 
Conductivity reference solution, 1000 µS/cm 1 L 25M3A2000-1000 
Conductivity reference solution, 1990 µS/cm 100 mL 210542 
Parts and accessories
Description Item no.
Conductivity module for SC4500 Controller LXZ525.99.D0004 
sc digital gateway for contacting conductivity sensor 6120700 
Fitting, compression, ½-inch PVDF 1000F1236-111 
Fitting, compression, ¾-inch PVDF 1000F1236-122 
Fitting, compression, ½-inch 316 stainless steel 4H1285 
Fitting, compression, ¾-inch 316 stainless steel 4H1135 
Flow chamber 1, low-volume, PVDF 1000G3316-101 
Flow chamber1, low-volume, 316 stainless steel 1000A3316-102 
Gasket, EDPM, for 1½-inch sanitary sensors 9H1381 
Gasket, EDPM, for 2-inch sanitary sensors 9H1327 
Gasket, FPM/FKM, for 1½-inch sanitary sensors 9H1383 
Gasket, FPM/FKM, for 2-inch sanitary sensors 9H1384 
Sanitary clamp, 1-½-inch heavy duty 9H1382 
Sanitary clamp, 2-inch heavy duty 9H1132 
1 For use with a 0.05 cell constant sensor only. Sample volume is limited to approximately 20 mL.
18   English
```

## 手册英文原文 PDF p19

```text
Parts and accessories (continued)
Description Item no.
Sanitary tee, 1½-inch 9H1388 
Sanitary tee, 2-inch 9H1310 
Accessories
Description Item no.
Digital extension cable, 1 m (3.2 ft) 6122400 
Digital extension cable, 7.7 m (25 ft) 5796000 
Digital extension cable, 15 m (50 ft) 5796100 
Digital extension cable, 30 m (100 ft) 5796200 
Accessories for C1D2 locations
Description Item no.
Digital extension cable with two connector safety locks, 1 m (3.2 ft) 6122401
Digital extension cable with two connector safety locks, 7.7 m (25 ft) 5796001
Digital extension cable with two connector safety locks, 15 m (50 ft) 5796101
Digital extension cable with two connector safety locks, 30 m (100 ft) 5796201
Safety lock for quick-connect fitting, Class 1 Division 2 installations 6139900 
English   19
```
