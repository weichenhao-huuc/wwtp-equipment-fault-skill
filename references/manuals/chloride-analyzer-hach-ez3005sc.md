# Hach EZ3005sc / EZ3000sc 在线 ISE 氯化物分析仪 手册摘录（英文原版 + 中文整理）

- 主源手册：Hach《EZ3000sc User Manual》，文档号 `DOC343.98.90845`（文件 `DOC3439890845.pdf`），`01/2026, Edition 1`，多语言（英文部分 PDF p1–63；德/西/法/意等其他语言自 p64 起，不纳入本摘录），PDF 共 316 页；发布方 Hach Company。
- 主源官方 URL：https://cdn.hach.com/7FYZVWYB/at/n8jqbb5jwb5pxjzpxxgm3m/DOC3439890845.pdf
- 型号/参数官方补充资料（仅用于确认 EZ3005sc 型号、量程、周期、环境与订货信息，不引入第二套故障表）：Hach《EZ3005sc Online ISE Chloride Analysis for Clean Water》技术数据表，`DOC053.52.35186.Mar26`（文件 `EZ3000_Series_Chloride_Analysers_DOC0535235186.pdf`），英文，4 页，官方 URL https://cdn.brandfolder.io/7FYZVWYB/as/nfq6pbxks2cgkbzxh788fq9/EZ3000_Series_Chloride_Analysers_DOC0535235186.pdf 。
- 来源性质：两份均为 Hach 官方公开 PDF（`official_pdf`，`cdn.hach.com` / Hach 官方 asset CDN `cdn.brandfolder.io`），2026-12-31 下载核对。主源手册为 EZ3000 系列 ISE 平台通用用户手册（覆盖 chloride / fluoride 离子选择性电极型），第 9 节 Troubleshooting 位于印刷页 60–62（PDF p60–62），包含 Table 10 Warning list（13 行）、Table 11 Error list（6 行）、Table 12 Prognosys messages（10 行）；数据表明确具体型号为 `EZ3005sc`、参数为 `Chloride`。
- 覆盖范围：只收 Hach EZ3005sc 在线 ISE 氯化物分析仪本体及手册实际所列分析仪侧组成（分析面板、micropump/微型泵、样品泵、氯离子电极、flow cell、加热块及加热块盖、磁力搅拌子、夹管阀/pinch valve、试剂/参比液/清洗液/样品/排液管路、试剂与参比液瓶、内置温度传感器/电子部件、保险丝、模拟量/继电器/通信接口、可选内置多流路接口配置仅限本体侧）。
- 边界：不并入 SC4500 控制器主机/显示与数据记录主机（仅作为手册界面、诊断菜单、报警/事件/服务日志的操作载体背景引用，控制器主机故障不立条）、PLC/控制柜、可选外置 Moduplex 多流路阀组（2/4/8 streams，APPAZ0080002/0004/0008）、可选 EZ9010/EZ9020/EZ9150/EZ9200/EZ9250 外置过滤/样品预处理/溢流面板、外置采样泵/管路/过滤/清洗/反冲洗/加药/投加系统、便携式/实验室/手持/台式氯化物或氯离子计/测定仪、氯离子选择电极单电极/探头、试纸/试剂盒/比色管、实验室分光光度计/比色计/离子色谱仪/自动电位滴定仪、余氯/总氯/游离氯/二氧化氯/氯酸盐/高氯酸盐分析仪、氟化物/钠/硬度/碱度/硅酸盐/磷酸盐/氨氮/总磷/总氮/COD/TOC/硝酸盐/亚硝酸盐/铁/锰/铝/浊度/悬浮物/溶解氧/电导率/pH/ORP 等其他参数分析仪、多参数平台其他参数通道。
- 故障表口径：主源手册第 9 节 Table 10 + Table 11 + Table 12 共 29 行全部逐行入表；其中 `Validation value is out of range!` 在 Warning list（p60）与 Error list（p61）重复，合并为 1 个原因（引用两表原文），故共 28 个 cause_key，合并为 16 条故障条目/28 条原因：sensor-signal-unstable 1、reagent-low-or-overdue 2、validation-out-of-range 1、mv-out-of-range 1、measurement-channel-out-of-range 8、electrode-temp-high-low 2、io-communication-failed 1、temperature-sensor-connection-failed 1、calibration-failed 1、replacement-due 4、instrument-error 1、measurement-system-error 1、measurement-error 1、instrument-warning 1、measurement-limit-warning 1、questionable-measurement 1。Table 12 的 Prognosys 消息按原文纳入诊断状态/维护提醒类条目；Table 12 中 `Measurement system error`、`Measurement error`、`Measurements within limits` 三行原文 Solution 栏为空，照原文保留为空，不补造处置；`Instrument error` / `Instrument warning` 为聚合入口消息，原文分别指向 Error list p61 / Warning list p60。
- 型号与主要参数（技术数据表 `DOC053.52.35186.Mar26` p2、p4，仅适用 EZ3005sc；与主源手册 p4–5 的通用平台规格并列照录，不一致处不统一）：
  - 参数：`Chloride`（氯化物）；型号 `EZ3005sc`；测量方法 `Discontinuous, direct measurement by combined Ion-Selective Electrode`（间断式、复合离子选择性电极直接测量）。
  - 量程：`2 - 100 mg/L Clˉ`、`5 - 250 mg/L Clˉ`、`10 - 500 mg/L Clˉ`、`20 - 1000 mg/L Clˉ`；检出限依次 `2 mg/L`、`5 mg/L`、`10 mg/L`、`20 mg/L`。
  - 精度：`Better than 2% full scale range for standard test solutions`；周期时间 `Default: 5 minutes`、`Continuous: 5 minutes`。
  - 样品：样品温度 `10 - 30 °C`；样品质量 `Maximum particle size 100 µm, < 0.1 g/L; Turbidity < 50 NTU`；流量 `100 - 300 mL/min`；样品压力 `By external overflow vessel (open to atmospheric pressure)`。
  - 干扰：`Bromide [(Br)-], sulphide [(S)²-], iodide [(I)-], cyanide [(CN)-] ions may interfere. Mercury [(Hg)+] must be absent. Ammonia [NH3] and thiosulphate [(S2O3)²-] may interfere. Fats, oil, proteins, surfactants and tar.`
  - 试剂/清洗/校准/验证：试剂要求 `Keep between 10 - 30 °C`；去离子水 `Does not apply`；自动清洗 `Yes; Frequency freely programmable: 6 hours, 12 hours, daily, weekly`；校准 `Automatic; 2-point; Frequency freely programmable: 6 hours, 12 hours, daily, weekly. Note: manufacturer recommends that a calibration is done when the reagents are replaced`；验证 `Automatic; Frequency freely programmable: 6 hours, 12 hours, daily, weekly`。
  - 环境/供电/输出：环境温度 `10 - 30 °C ± 4 °C deviation at 5 - 95% relative humidity (non-condensing)`；供电 `100 - 240 VAC, 50/60 Hz Max. power consumption: 120 VA`；仪表空气 `Dry and oil free according to ISA-S7.0.01-1996 ... Min. 0.2 bar - Max. 0.5 bar`；排液 `Atmospheric pressure, vented, min. Ø 32 mm`；接地 `Dry and clean earth pole with low impedance (< 1 Ohm) using an earth cable of > 2.5 mm²`；模拟输出 `Active 0 - 20 mA (or 4 - 20 mA) max. 500 Ohm load, standard 4, optional: 8`；继电器 `5 contacts, not user configurable: Malfuntion, maintenance, analysis ready, sample ready, sample ready (EZ9150)`（原文 `Malfuntion` 拼写照录）；Ethernet `Optional: Claros Ethernet connection and Modbus TCP/IP Ethernet connector; LAN version; 10/100 Mbps or Profinet or Ethernet IP`；RS485 `Profibus DP or Modbus RTU`；防护 `IP44`；尺寸（H x W x D）`688 mm x 460 mm x 340 mm`；重量 `Max. 35 kg`；认证 `CE, ETL certified to UL and CSA safety standards, UKCA`。
  - 主源手册 p4–5 通用平台规格：尺寸（W x H x D）`460 x 688 x 340 mm`；外壳 `IP44; ABS, PMMA and coated steel`；显示 `IP66, 3.5 inch TFT color display with capacitive touchpad`；重量 `40 kg (88 lb)`（与数据表 `Max. 35 kg` 不一致，照录不统一）；供电 `100 to 240 VAC ±10%, 50/60 Hz`，`120 VA maximum`；运行温度 `10 to 30 °C`、`5 to 95% relative humidity, non-condensing, non-corrosive`；样品入口 `One`；样品流量 `100 to 300 mL/min`；样品温度 `10 to 30 °C`；颗粒 `< 100 μm`、`< 0.1 g/L maximum`、浊度 `< 50 NTU`；仪表空气 `0.2 bar minimum; 0.5 bar maximum; dry and clean air`；模拟输出 `Eight 0–20 mA (or 4-20 mA) analog outputs maximum`；数字输入 `Seven digital inputs: Two digital inputs for remote start.`；数字输出 `Four energized digital outputs for the valves and pumps of the EZ9150 panel; eight energized digital outputs for the valves of the Moduplex panel; 24 VDC, 500 mA.`；继电器 `Five potential-free contact (FCT), maximum loading 24 VDC, 0.5 A (resistive load)`；Ethernet/RS485 同上；质保 `1 year (EU: 2 years)`。
  - 订货信息（数据表 p4）：`EZ3005.98 X X X X X`，量程 4 档、供电 `100 - 240 VAC, 50/60 Hz`、样流 `1 stream`、输出 4x mA / 8x mA / +Modbus RTU / +Modbus TCP/IP / +Profinet / +Profibus DP / +Ethernet/IP，含 SC4500 版本；可选 Moduplex 2/4/8 streams（APPAZ0080002/0004/0008）。
  - 维护计划（主源手册 Table 8，印刷页 50–51，按列位置核对）：1 天及按需：查看报警/警告（Show the alarms and warnings on page 29）、检查泄漏与故障（Examine for leaks and malfunctions on page 51）；30 天：准备/更换试剂（Prepare and replace the reagents on page 51）、校准（Do a calibration on page 46）；7 天与 30 天：清洁分析仪部件（Clean the analyzer components on page 52）；90 天：校准、更换管路（Replace the tubing on page 53）、清洁分析仪部件；6 个月：更换氯离子或氟离子电极（Replace the chloride or fluoride electrode on page 56）；1 年：校准、更换微型泵鸭嘴阀（Replace the micropump duckbills on page 54）；按需：清洁排液管（Clean the drain tubing on page 53）、更换保险丝（Replace the fuses on page 58）。手册提示 `Facility requirements and operating conditions can increase the frequency of some tasks.`；试剂寿命计数器可设置 14/28/56/84 天（p52）；更换试剂时不要混合新旧试剂（p51 NOTICE `Do not mix new reagent with old reagent.`）；试剂由用户提供，仅用认证公司或厂家专用试剂，或按随机机的 Method & Reagent Sheet 配制（手册未列氯化物试剂具体配方/浓度，不编造）。
  - 备件摘录（p62–63，仅 EZ3000sc Table 13/14 照录）：Chloride electrode `APPAF0001805`；Fluoride electrode `APPAF0001802`（不属本氯化物线）；Tubing 1/8-inch OD with one screw `APPAZ0015409`；EPDM duckbill for micropump 50 µL `APPAA0020290`；Micropump 50 µL PTFE-PEEK/EPDM 24 VDC manifold `APPAA0020210`；fuse 1 A T H250V UL `APPAL0010200`；fuse 3.15 A T H250V UL `APPAL0010352`；Pump head size 14 `APPAB0011101`；Tubing set Tygon EZ3000sc `APPAZ0001914`；Tubing set EZ3000sc 1-year operation `APPAZ0002430`；Tubing 1/8-inch OD white `APLZ0015408`；Pinch valve `APPAA0010115`；Magnetic stirrer bar 15 x 6.0 mm `APPAC0010001`。
  - 安全要点（主源手册原文照录，详见第 4 节）：仅合格人员执行安装、维护、故障排除；维护/维修前断电（p48 `Electrocution hazard. Remove power from the instrument before doing maintenance or service activities.`）；运动部件夹手危险；化学品暴露按实验室安全规程、穿戴 PPE、查阅 SDS/MSDS、废液按当地法规处置；可燃试剂防火防爆、通风、防静电；`Do not mix new reagent with old reagent.`（p51）；更换保险丝前断电，仅用同类型同额定电流（p58 DANGER）；F3 为 SC4500 控制器电源 1 A T、F4 为执行板电源 3.15 A T、F5 不使用；更换氯离子/氟离子电极（p56）计数器设 6 个月并校准，微泵鸭嘴阀（p55）计数设 1 年；p53 每 90 天更换样品/Ref1/Ref2/清洗液管路及排液管；试剂寿命计数器可设 14/28（默认）/56/84 天（p52）；安装于室内非危险、清洁干燥通风温控、远离直射阳光/热源（p8–9）。
- 安全门固定引 CJJ 60-2011 3.2.5 与 3.1.6，并在故障 YAML safety 中绑定本手册适用安全说明。

## 1. 章节结构（主源手册目录）
Section 1 Product overview（p3–5）；Section 2 Specifications（p4–5）；Section 3 General information / Safety / Product overview（p6 起）；Section 4 Installation（p8 起）；Section 5 User interface and navigation（p27）；Section 6 Startup（p29）；Section 7 Operation（p37）；Section 8 Maintenance（p48–59，含 8.2 Maintenance schedule Table 8 p50–51、8.3 leakage p51、8.4 reagents p51、8.6 tubing p53、8.7 duckbills p54、8.10 electrode p56、8.11 fuses p58、8.12 shut down p59）；Section 9 Troubleshooting（p60–62，9.1 Diagnostics Table 9 p60、9.2 Warning list Table 10 p60–61、9.3 Error list Table 11 p61、9.4 Prognosys messages Table 12 p62）；Section 10 Replacement parts（p62–63）。

## 2. 第 9 节 Troubleshooting 逐行清单（A2）
编号规则：`10-r<行号>` 为 Table 10 Warning list（p60–61），`11-r<行号>` 为 Table 11 Error list（p61），`12-r<行号>` 为 Table 12 Prognosys messages（p62），按主源手册印刷页表格行顺序编号。三表共 29 行；`Validation value is out of range!` 在 10-r3 与 11-r5 重复，合并为 1 个原因（`validation-out-of-range`），故 active 唯一 cause_key = 28，合并为 16 条故障条目/28 条原因。原文 Solution 空白的 12-r6、12-r7、12-r9 照原文留空不补造。

| cause_key | 表 | 消息/警告/错误（原文） | 可能原因（原文） | 纠正措施（原文） | 页码 | 归属 active 条目 |
|---|---|---|---|---|---|---|
| `10-r1` | Table 10 Warning | Examine sensor 1. | The standard deviation during measurement of mV1 and mV2 is too high (higher than 0.5 mV). Normal values are below 0.1 mV. | Examine the electrode operation and installation. Look for air bubbles on the electrode. Identify if the buffer was correctly added. Examine the electronics. | p60 | sensor-signal-unstable |
| `10-r2` | Table 10 Warning | Reagent level is low. | The reagent levels are below the warning level. | Replace the reagents. Refer to Prepare and replace the reagents on page 51. To make inactive, set the container volume to 0. | p60 | reagent-low-or-overdue |
| `10-r3` | Table 10 Warning | Validation value is out of range! | The measured validation values are above or below the specified limits. | Make sure that the tubing is correctly installed. Refer to Plumb the analyzer for the component test on page 22. Examine the analyzer operation (e.g., is the reference solution added to the flow cell). Make sure that the analyzer is calibrated. | p60 | validation-out-of-range（与 11-r5 重复合并） |
| `10-r4` | Table 10 Warning | mV values are out of range. | The mV value is not within the limits. | Examine the electrode. Examine the standard solutions. Identify if there was sample during the analysis. | p60 | mv-out-of-range |
| `10-r5` | Table 10 Warning | Measurement channel 1 out of range | The last measurement of Channel x is out of range. | Configure the measurement range. Refer to Configure the analyzer settings on page 37. | p61 | measurement-channel-out-of-range |
| `10-r6` | Table 10 Warning | Measurement channel 2 out of range | The last measurement of Channel x is out of range. | Configure the measurement range. Refer to Configure the analyzer settings on page 37. | p61 | measurement-channel-out-of-range |
| `10-r7` | Table 10 Warning | Measurement channel 3 out of range | The last measurement of Channel x is out of range. | Configure the measurement range. Refer to Configure the analyzer settings on page 37. | p61 | measurement-channel-out-of-range |
| `10-r8` | Table 10 Warning | Measurement channel 4 out of range | The last measurement of Channel x is out of range. | Configure the measurement range. Refer to Configure the analyzer settings on page 37. | p61 | measurement-channel-out-of-range |
| `10-r9` | Table 10 Warning | Measurement channel 5 out of range | The last measurement of Channel x is out of range. | Configure the measurement range. Refer to Configure the analyzer settings on page 37. | p61 | measurement-channel-out-of-range |
| `10-r10` | Table 10 Warning | Measurement channel 6 out of range | The last measurement of Channel x is out of range. | Configure the measurement range. Refer to Configure the analyzer settings on page 37. | p61 | measurement-channel-out-of-range |
| `10-r11` | Table 10 Warning | Measurement channel 7 out of range | The last measurement of Channel x is out of range. | Configure the measurement range. Refer to Configure the analyzer settings on page 37. | p61 | measurement-channel-out-of-range |
| `10-r12` | Table 10 Warning | Measurement channel 8 out of range | The last measurement of Channel x is out of range. | Configure the measurement range. Refer to Configure the analyzer settings on page 37. | p61 | measurement-channel-out-of-range |
| `10-r13` | Table 10 Warning | Electrode temperature is too high | The temperature of the electrode heating block is too high. | Examine the heater connections. Examine the temperature sensor and electrical connections. Identify if the ambient temperature is within the operating temperature limits. Refer to Specifications on page 4. | p61 | electrode-temp-high-low |
| `11-r1` | Table 11 Error | I/O communication has failed! | There is no connection to the remote IO components. | Make sure that the I/O components are energized. Reboot the power. Examine the connection line. | p61 | io-communication-failed |
| `11-r2` | Table 11 Error | Temperature sensor 1 connection has failed! | The temperature sensor is not connected correctly. | Make sure that the wires of the temperature sensor are connected. | p61 | temperature-sensor-connection-failed |
| `11-r3` | Table 11 Error | Reagent replacement is overdue! | The reagent levels are below the lower limit. | Replace the reagents. Refer to Prepare and replace the reagents on page 51. | p61 | reagent-low-or-overdue |
| `11-r4` | Table 11 Error | Parameter 1 calibration has failed! | The slope is out of range and/or the REF1 and REF2 solutions are out of range. | If a calibration failure occurs, the former calibration configurations are kept. Make sure that the tubing is correctly installed. Refer to Plumb the solutions and sample on page 35. Examine the analyzer operation (e.g., is the reference solution added to the flow cell). Make sure that the REF1 and REF2 solutions are for the correct range and correctly prepared. | p61 | calibration-failed |
| `11-r5` | Table 11 Error | Validation value is out of range! | The measured validation values above or below the specified limits. | Make sure that the tubing is correctly installed. Refer to Plumb the solutions and sample on page 35. Examine the analyzer operation (e.g., is the reference solution added to the flow cell). Make sure that the analyzer is calibrated. | p61 | validation-out-of-range（与 10-r3 重复合并） |
| `11-r6` | Table 11 Error | Electrode temperature is too low | The temperature of the electrode heating block is too low. | Examine the heater connections. Examine the temperature sensor and electrical connections. | p61 | electrode-temp-high-low |
| `12-r1` | Table 12 Prognosys | Tubing replacement | The days until the next tubing replacement is due. | Replace the tubing. Refer to Replace the tubing on page 53. | p62 | replacement-due |
| `12-r2` | Table 12 Prognosys | Micropump replacement | The days until the next duckbill replacement is due. | Replace the duckbills. Refer to Replace the micropump duckbills on page 54. | p62 | replacement-due |
| `12-r3` | Table 12 Prognosys | Chemicals replacement | The days until the next chemical replacement is due. | Replace the chemicals. Refer to Prepare and replace the reagents on page 51. | p62 | replacement-due |
| `12-r4` | Table 12 Prognosys | Electrode replacement | The days until the next electrode replacement is due. | Replace the electrode. Refer to Replace the chloride or fluoride electrode on page 56. | p62 | replacement-due |
| `12-r5` | Table 12 Prognosys | Instrument error | An instrument error occurred. | Refer to Error list on page 61. | p62 | instrument-error（聚合入口，指向 Table 11） |
| `12-r6` | Table 12 Prognosys | Measurement system error | A measurement system error occurred. | （原文空白，不补造） | p62 | measurement-system-error |
| `12-r7` | Table 12 Prognosys | Measurement error | A measurement error occurred. | （原文空白，不补造） | p62 | measurement-error |
| `12-r8` | Table 12 Prognosys | Instrument warning | An instrument warning occurred. | Refer to Warning list on page 60. | p62 | instrument-warning（聚合入口，指向 Table 10） |
| `12-r9` | Table 12 Prognosys | Measurements within limits | A warning has occurred for a measurement limit. | （原文空白，不补造） | p62 | measurement-limit-warning |
| `12-r10` | Table 12 Prognosys | Questionable measurement | The last measurement was done in a questionable environment. | When the environment is within the specifications, the warning will be erased with the subsequent measurement. | p62 | questionable-measurement |

统计：Table 10 13 行（10-r1–10-r13）+ Table 11 6 行（11-r1–11-r6）+ Table 12 10 行（12-r1–12-r10）= 29 行；10-r3 与 11-r5 重复合并后 active 唯一 cause_key = 28，归属 16 条故障条目/28 条原因。

## 3. 与近期 active 系列差异/阈值/传感器/疑点
- 近期 active 仪器线包括 `manganese-analyzer-hach-ez-sc`（Hach EZ sc 比色平台，EZ1025sc/EZ2725sc）、`fluoride-analyzer-thermo-orion-2109xp`（Thermo Orion 2109XP 氟离子选择电极分析仪）、`aluminum-analyzer-eh-ca80al`、`hardness-analyzer-eh-ca80ha`、`iron-analyzer-eh-ca80fe` 等；本线为 Hach EZ3000 ISE 平台的氯化物型号 EZ3005sc，故障表为 Warning/Error/Prognosys 三张消息表（共 29 行、28 个唯一原因），不借 EZ sc 比色平台或 E+H 湿化学平台的错误清单、量程、试剂牌号、维护周期或数值。
- 与 EZ sc 比色平台差异：EZ3005sc 为间断式复合 ISE 直接测量，非光度比色；故障消息含 `Examine sensor 1.`（mV1/mV2 标准差 >0.5 mV，正常应 <0.1 mV）、`mV values are out of range.`、`Electrode temperature is too high/too low`、`Temperature sensor 1 connection has failed!`、`Parameter 1 calibration has failed!`（斜率或 REF1/REF2 超限）、`Validation value is out of range!`，以及 Prognosys 的 `Tubing replacement`/`Micropump replacement`/`Chemicals replacement`/`Electrode replacement`/`Instrument error`/`Measurement system error`/`Measurement error`/`Instrument warning`/`Measurements within limits`/`Questionable measurement`；不套用比色平台的光度计/比色皿/搅拌器/分配器等消息。
- 与 Therm Orion 2109XP 氟化物 ISE 线差异：EZ3005sc 为 EZ3000 平台、温控电极加热块、5 分钟默认周期、2/5/10/20 mg/L 检出限及 2–100/5–250/10–500/20–1000 mg/L Clˉ 量程，故障表为 Hach Table 10/11/12；Thermo 2109XP 的故障表、量程、维护周期和备件不借入。EZ3000sc 手册为 chloride/fluoride 共用平台，只取氯化物型号 EZ3005sc 线；EZ3000sc 裸名同时可用于氟化物通道，不作为氯化物线单独别名，使用 `EZ3005sc` 或明确 `氯化物/chloride` 别名。
- 规格不一致/疑点：数据表重量 `Max. 35 kg`，主源手册 p5 重量 `40 kg (88 lb)`，二者不一致，照录不统一；数据表尺寸按 H x W x D `688 x 460 x 340 mm`，手册 p4 按 W x H x D `460 x 688 x 340 mm`，数值对应同一物理尺寸；数据表 `Sample inlets One` 而 p3/Moduplex 选配可扩 2/4/8 流路（channels 2–8 报警仅用于选配多流路配置，外置 Moduplex 阀组不并入本线本体）；数据表 `Demineralised water Does not apply`，试剂具体配方/浓度在主源手册未列，需按随机机 Method & Reagent Sheet，不编造；数据表继电器 5 个列 `Malfuntion`（原文拼写）照录；主源手册 `Parameter 1 calibration has failed!` 的 Solution 首句 `If a calibration failure occurs, the former calibration configurations are kept.` 照录，不能解释为校准失败后自动沿用新参数。
- 报警/诊断菜单（Table 9，p60）：Device Information、Signals、Counters、Historical data（每个类别最近 20 次测量，含 channel/date/time）；Warning list 在 SC4500 Controller 黄色测量屏幕/黄色小箭头或主菜单 Notifications > Warnings 查看；Error list 在红色测量屏幕/红色小箭头或 Notifications > Errors 查看；计数器在菜单引导维护完成后复位。SC4500 控制器主机故障/显示硬件/继电器/通信故障不纳入本线分析仪本体原因（只按控制器资料另行处理）。
- 空值处理：Table 12 的 `Measurement system error`、`Measurement error`、`Measurements within limits` 原文 Solution 栏为空，不补造具体处置；只能记录消息与诊断信息、按随机手册安全检查并联系 Hach 服务/厂家技术支持。`Electrode replacement` 的 Solution 文本提到 `chloride or fluoride electrode` 来自平台共用手册，用于 EZ3005sc 时按氯化物电极（APPAF0001805）执行，不套用氟化物电极 APPAF0001802。

---

## 4. 主源手册原文（Hach EZ3000sc User Manual，DOC3439890845.pdf，PDF p1–p63 英文逐页照录）

> 以下英文原文由 pymupdf 从 Hach 官方 PDF 逐页抽取；quote 以本段原文去空白后比较，中文解释见上文与故障 YAML。

### UM PDF p1

DOC343.98.90845
EZ3000sc
01/2026, Edition 1
User Manual
Benutzerhandbuch
Manual del usuario
Manuel d'utilisation
Manuale utente

### UM PDF p2

Table of Contents
English..............................................................................................................................3
Deutsch.......................................................................................................................... 64
Español........................................................................................................................ 127
Français....................................................................................................................... 190
Italiano.......................................................................................................................... 252
2

### UM PDF p3

Table of Contents
1
Product overview on page 3
2
Specifications on page 4
3
General information on page 6
4
Installation on page 8
5
User interface and navigation on page 27
6
Startup on page 29
7
Operation on page 37
8
Maintenance on page 48
9
Troubleshooting on page 60
10
Replacement parts on page 62
Section 1 Product overview
The Hach EZ3000sc analyzer is an online analyzer that measures one parameter in water samples
from industrial and environmental applications. Refer to Figure 1, Figure 2 and Figure 3.
The analyzer is an online analyzer that uses an ion selective electrode for general water analysis
(e.g., choride, fluoride). The analyzer has options for remote start, automatic validation, automatic
calibration, automatic cleaning and Modbus.
The sample water enters the analyzer through the sample tube. The pumps, valves and syringes in
the analyzer move the sample and reagents to the measuring cell on the analytics panel. When the
analysis is complete, the analyzer discards the sample through the drain tube. The analysis results
show on the display of the SC4500 Controller. The SC4500 Controller saves the analyzer data (data
log, event log, settings log and service log). Use the SC4500 Controller to operate and configure the
analyzer.
To increase the number of sample streams (channels) that the analyzer can measure (2, 4 or 8),
purchase the Moduplex multi-stream panel with the analyzer.
To precondition the sample (filtration, settling), purchase the EZ9010, EZ9020, EZ9150, EZ9200 or
EZ9250 filtration panel with the analyzer.
Figure 1  Product overview
1   Tubing for cleaning solution,
reference solutions and sample
3   SC4500 Controller
5   Analyzer door
2   M20 cable gland for the power
cord
4   USB port for data transfer
6   Door locks
English   3

### UM PDF p4

Figure 2  Product overview—Front view
1   Micropump
4   Sample pump
2   Reagent inlet tube
5   Flow cell
3   Electrode (chloride or fluoride)
6   Heating block cover
Figure 3  Product overview—Bottom view
1   Reagent tube
4   Air purge fitting (Figure 18
on page 27)
7   LAN1 Ethernet connector (Cloud
application)
2   Enclosure drain fitting (3/8-inch
OD)
5   Cable glands (Figure 8
on page 13)
8   LAN2 Ethernet connector
(Modbus TCP/IP, Profinet or
Ethernet IP)
3   Drain tube
6   Earth ground connection
Section 2 Specifications
Specifications are subject to change without notice.
Specification
Details
Dimensions (W x H x D)
460 x 688 x 340 mm (18.1 x 27.1 x 13.4 inches)
Enclosure
IP44; ABS, PMMA and coated steel
4   English

### UM PDF p5

Specification
Details
Display
IP66, 3.5 inch TFT color display with capacitive touchpad
Weight
40 kg (88 lb)
Power requirements
100 to 240 VAC ±10%, 50/60 Hz
Power consumption
120 VA maximum
Altitude
2000 m (6560 ft) maximum
Overvoltage category
II
Environmental conditions
Indoor use only
Pollution degree
2 
Operating temperature
10 to 30 °C (50 to 86 °F); 5 to 95% relative humidity, non-condensing, non-
corrosive
Storage temperature
-20 to 60 °C (-4 to 140 °F), 95% relative humidity, non-condensing
maximum
Sample inlets
One
Sample pressure
By external overflow vessel (open to atmospheric pressure)
Sample flow rate
100 to 300 mL/min
Sample temperature
10 to 30 °C (50 to 86 °F)
Sample quality
< 100 μm particles, < 0.1 g/L maximum
Turbidity < 50 NTU
Air purge for corrosive environments
0.2 bar (20 kPa or 3 psi) minimum; 0.5 bar (50 kPa or 7 psi) maximum; dry
and clean air
Drain
Atmospheric pressure, vented, minimum Ø 32 mm
Earth connection
Dry and clean grounding pole with low impedance (< 1 Ω) with an earth
cable of > 2.5 mm2 (13 AWG)
Analog outputs
Eight 0–20 mA (or 4-20 mA) analog outputs maximum
Note: The analog outputs supply the loop power. Power cannot supplied to the
contacts of the SCADA or PLC system.
Digital inputs
Seven digital inputs: Two digital inputs for remote start.
Digital outputs
Four energized digital outputs for the valves and pumps of the
EZ9150 panel; eight energized digital outputs for the valves of the
Moduplex panel; 24 VDC, 500 mA.
Relays
Five potential-free contact (FCT), maximum loading 24 VDC, 0.5 A
(resistive load)
Ethernet connections
Claros Ethernet connection and Modbus TCP/IP Ethernet connector; LAN
version; 10/100 Mbps, or Profinet or Ethernet IP
RS485 communications
Profibus DP or Modbus RTU
Certifications
CE, ETL certified to UL and CSA safety standards, UKCA
Warranty
1 year (EU: 2 years)
1 For information on Ethernet configuration and Modbus configuration, refer to the
SC4500 Controller documentation.
English   5

### UM PDF p6

Section 3 General information
In no event will the manufacturer be liable for direct, indirect, special, incidental or consequential
damages resulting from any defect or omission in this manual unless otherwise required by
applicable law or contract between the parties. The manufacturer reserves the right to make changes
in this manual and the products it describes at any time, without notice or obligation. Revised editions
are found on the manufacturer’s website.
3.1 Safety information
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
3.1.1
Use of hazard information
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
3.1.2
Precautionary labels
Read all labels and tags attached to the instrument. Personal injury or damage to the instrument
could occur if not observed. A symbol on the instrument is referenced in the manual with a
precautionary statement.
This is the safety alert symbol. Obey all safety messages that follow this symbol to avoid potential
injury. If on the instrument, refer to the instruction manual for operation or safety information.
This symbol identifies a risk of chemical harm and indicates that only individuals qualified and trained
to work with chemicals should handle chemicals or perform maintenance on chemical delivery
systems associated with the equipment.
This symbol indicates that a risk of electrical shock and/or electrocution exists.
This symbol indicates the presence of devices sensitive to Electro-static Discharge (ESD) and
indicates that care must be taken to prevent damage with the equipment.
6   English

### UM PDF p7

This symbol indicates that the marked item requires a protective earth connection. If the instrument is
not supplied with a ground plug on a cord, make the protective earth connection to the protective
conductor terminal.
Electrical equipment marked with this symbol may not be disposed of in European domestic or public
disposal systems. Return old or end-of-life equipment to the manufacturer for disposal at no charge to
the user.
3.1.3
Chemical and biological safety
D A N G E R
 
Chemical or biological hazards. If this instrument is used to monitor a treatment process and/or
chemical feed system for which there are regulatory limits and monitoring requirements related to
public health, public safety, food or beverage manufacture or processing, it is the responsibility of the
user of this instrument to know and abide by any applicable regulation and to have sufficient and
appropriate mechanisms in place for compliance with applicable regulations in the event of
malfunction of the instrument.
3.2 Icons used in illustrations
Manufacturer supplied parts
User supplied parts
Look
Do steps in reverse order
Use two people
Listen
Use fingers only
Do one of these options
3.3 Intended use
The Hach EZ-series analyzers are intended for use by individuals who have to continuously measure
water quality parameters in samples from industrial and environmental applications. The Hach EZ-
series analyzers do not treat or alter water and are not used to control procedures.
3.4 Product components
Make sure that all components have been received. Refer to Figure 4. If any items are missing or
damaged, contact the manufacturer or a sales representative immediately.
English   7

### UM PDF p8

Figure 4  Product components
1   EZ3000sc
5   Lock washers, M8 
9   Chloride or fluoride electrode
2   Power cord (USA and Canada)
6   Flat washers, M8 
10   Door key
3   Wall mounting brackets
7   Reagent bottle2
11   Drain tubing, ¼-inch OD, 1.5 m
(4.9 ft) and ferrule
4   Hex bolts, M8 x 16 
8   Power cord (EU)
Section 4 Installation
D A N G E R
 
Multiple hazards. Only qualified personnel must conduct the tasks described in this section of the
document.
4.1 Installation guidelines
W A R N I N G
 
Fire hazard. The user is responsible to make sure that sufficient precautions are taken when the
equipment is used with methods that use flammable liquids. Make sure to obey correct user
precautions and safety protocols. This includes, but is not limited to, spill and leak controls, proper
ventilation, no unattended use, and that the instrument is never left unattended while power is
applied.
C A U T I O N
 
Chemical exposure hazard. Obey laboratory safety procedures and wear all of the personal protective
equipment appropriate to the chemicals that are handled. Refer to the current safety data sheets
(MSDS/SDS) for safety protocols.
C A U T I O N
 
Chemical exposure hazard. Dispose of chemicals and wastes in accordance with local, regional and
national regulations.
• Install the analyzer indoors, in a non-hazardous environment.
• Install the analyzer in an environment that is protected from corrosive fluids.
2 The quantity and type of bottles supplied are different for each analyzer model.
8   English

### UM PDF p9

• Install the analyzer in a clean, dry, well-ventilated and temperature-controlled location.
• Install the analyzer as near to the sampling point as possible.
• Do not install the analyzer in direct sunlight or near a heat source.
• Make sure that there is sufficient clearance to make plumbing and electrical connections.
• Make sure to leave sufficient space in front of the analyzer to open the analyzer door. Refer to 
Analyzer dimensions on page 9.
• Make sure that the ambient conditions are within operating specifications. Refer to Specifications
on page 4.
Although the analyzer is not designed for use with flammable samples, some EZ-analyzers use
flammable reagents. Refer to the Method & Reagent Sheet of the applicable EZ series model for
more information on reagents used in the analyzer. If the analyzer uses flammable reagents, make
sure to obey the safety precautions that follow:
• Keep the analyzer away from heat, sparks and open flame.
• Do not eat, drink or smoke near the analyzer.
• Use a local exhaust ventilation system.
• Use spark and explosion-proof appliances and lighting system.
• Prevent electrostatic discharges. Refer to Electrostatic discharge (ESD) considerations
on page 13.
• Fully clean and dry the instrument before use.
• Wash hands before breaks and at the end of the working period.
• Remove contaminated clothing. Wash clothing before reuse.
• These fluids must be handled in accordance with local regulatory agency requirements on
permissible exposure limits.
4.2 Analyzer dimensions
Refer to Figure 5 for the analyzer dimensions.
English   9

### UM PDF p10

Figure 5  Analyzer dimensions
4.3 Mechanical installation
4.3.1
Attach the instrument to a wall
W A R N I N G
 
Personal injury hazard. Make sure that the wall mounting is able to hold 4 times the weight of the
equipment.
W A R N I N G
 
Personal injury hazard. Instruments or components are heavy. Use assistance to install or move.
10   English

### UM PDF p11

W A R N I N G
 
Personal injury hazard. The object is heavy. Make sure that the instrument is securely attached to a
wall, table or floor for a safe operation.
Use the supplied mounting brackets to attach the instrument upright and level on a flat, vertical wall
surface. Refer to Figure 6.
Install the instrument in a location and position where the user can easily disconnect the instrument
from the power source.
Make sure that there is sufficient clearance below the analyzer to install the bottles.
Mounting hardware is supplied by the user. Make sure that the wall fastener has sufficient load
bearing capacity (approximately 160 kg or 353 lbs). The mounting hardware must be approved for
the properties of the wall.
Figure 6  Wall mount
English   11

### UM PDF p12

4.3.2
Open the analyzer door
Use the supplied key to unlock the two locks on the side of the analyzer. Refer to Figure 7. Make
sure to close the door before operation to maintain the environmental rating of the enclosure and
safety rating.
Figure 7  Open the analyzer door
4.4 Electrical installation
D A N G E R
 
Electrocution hazard. Always remove power to the instrument before making electrical connections.
12   English

### UM PDF p13

4.4.1
Electrostatic discharge (ESD) considerations
N O T I C E
 
Potential Instrument Damage. Delicate internal electronic components can be damaged by static
electricity, resulting in degraded performance or eventual failure.
Refer to the steps in this procedure to prevent ESD damage to the instrument:
• Touch an earth-grounded metal surface such as the chassis of an instrument, a metal conduit or
pipe to discharge static electricity from the body.
• Avoid excessive movement. Transport static-sensitive components in anti-static containers or
packages.
• Wear a wrist strap connected by a wire to earth ground.
• Work in a static-safe area with anti-static floor pads and work bench pads.
4.4.2
Electrical access
Put the cables of the external devices through the cable glands. Refer to Figure 8. Keep the plugs in
the cable glands that are not used.
Figure 9 shows the components inside the analyzer. The power switch is a circuit breaker that
automatically cuts off the main power supply from the AC power line if an overcurrent (short circuit for
example) or overvoltage condition occurs.
Figure 8  Electrical access ports
1   M20 cable gland for the AC power cord
4   M25 cable glands
2   M20 cable glands
5   Plug for cable gland
3   M16 cable glands
English   13

### UM PDF p14

Figure 9  Electrical overview
1   Power switch
3   Receptacle for the power cord
5   Signal and control terminals
(refer to Figure 10 on page 15)
2   Fuse for the main power
4   Fuses
4.4.3
Connect the external devices
Connect the external devices that will be used with the analyzer to the signal and control terminals in
the analyzer. Refer to Figure 10 and Table 1.
14   English

### UM PDF p15

Figure 10  Signal and control terminals
1   Analog outputs (AO)
6   Moduplex panel connectors, digital outputs (STR)
2   Relays for alarms (FCT)
7   EZ9150 panel connectors, digital outputs (EXT)
3   Digital inputs, 24 VDC (DI)
8   EZ9150 panel connectors, digital outputs (DO)
4   Power supply for EZ9010 and EZ9020 filtration
units, 24 VDC / 1A
9   EZ9150 panel connectors, digital outputs (DO)
5   Profibus DP or Modbus RTU (RS485) (FB, P104)
English   15

### UM PDF p16

Table 1  Signal and control terminals—Descriptions
Pin
Description
AO1–AO8 
(P101)
Eight analog outputs to control external devices. Refer to Configure the analog outputs
on page 39.
FCT1–FCT5 
(P102)
Five relays (potential-free contacts). The loading maximum is 24 VDC, 0.5 A.
•
FCT1—Malfunction alarm terminal (low signal=alarm)
•
FCT2—Maintenance alarm terminal (low signal=maintenance mode; high signal=operation
mode)
•
FCT3—Analyzer ready terminal (high signal=waiting for the next analysis)3
•
FCT4—Sample ready, flushing terminal (high signal=sample is ready)4
•
FCT5—Sample ready EZ9150 terminal (high signal=During flushing and sampling of the
EZ9150)5
DI1–DI7 
(P103)
Seven digital inputs to control the analyzer remotely6.Connect the digital inputs to an external
potential-free contact (24 VDC) to trigger the analyzer to start a measurement for a channel.
•
DI1—Remote start for Channel 1 
•
DI2—Remote start for Channel 2 
If a high signal is supplied to both DI1 and DI2 at the same time, the analyzer alternates
between Channel 1 and Channel 2.
FB1–FB4 
(P104)
Profibus DP or Modbus RTU (RS485) connectors
Profibus DP:
•
FB1—A1 (input)
•
FB2—A2 (output)
•
FB3—B1 (input)
•
FB4—B2 (output)
•
SHL—Shield
Modbus RTU:
•
FB1—D (+)
•
FB2—D (-)
•
FB3—not used
•
FB4—not used
•
SHL—Shield
Refer to the SC4500 Controller documentation for Modbus configuration instructions and
telegram tags.
24VDC/1A
(P105)
24 V DC power supply for EZ9010 and EZ9020 filtration units
STR1–STR8 
(P106)
Eight digital outputs for the optional Moduplex panel. Connect the bare wires of each channel
valve on the Moduplex panel to the related STR connectors.
•
STR1—Channel 1 
•
STR2—Channel 2 
•
...
•
STR8—Channel 8 
3 A short, high signal occurs at the end of every analysis if the analyzer operates with a channel
sequence.
4 Operates when the flushing function is on. Optional: Use to start a pump or open a valve to fill
the overflow vessel.
5 Optional: Use to start a pump.
6 If the analyzer is in maintenance mode, remote control is disabled.
16   English

### UM PDF p17

Table 1  Signal and control terminals—Descriptions (continued)
Pin
Description
EXT9–EXT12 
(P107)
Four digital outputs for the optional EZ9150 filtration panel. Connect the electric valves and
pump on the EZ9150 filtration panel to the EXT connectors.
•
EXT9—Rinse valve
•
EXT10—Backflush valve
•
EXT11—Drain overflow valve
•
EXT12—Filtration pump
D01–D06 
(P108 and P109)
Six pneumatic valve outputs for the EZ9150 panel.
•
D01—Sample inlet valve
•
D02—Drain overflow valve
•
D03—Channel 1 valve
•
D04—Channel 2 valve
•
D05—Channel 3 valve
•
D06—Channel 4 valve
4.4.4
Connect to AC power
D A N G E R
 
Electrical shock and fire hazards. Make sure that the supplied cord and non‐locking plug meet the
applicable country code requirements.
• Make sure that a circuit breaker with sufficient electrical current capacity is installed in the power
line.
• Make sure that the circuit breaker or an emergency switch is installed near the analyzer so that the
analyzer can be immediately disconnected from the power supply if necessary.
• Connect equipment in accordance with local, state or national electrical codes.
• Install the supplied power cord through the cable gland that is on the side of the analyzer.
• Tighten the cable gland to hold the power cable securely and keep the environmental rating of the
enclosure.
Connect the analyzer to AC power with the supplied AC power cord. Refer to Table 2 and Figure 11.
N O T I C E
 
Do not set the power switch to on. Complete all of the electrical and plumbing connections before startup or
damage to the analyzer can occur.
Table 2  Wiring information—AC power
Terminal
Description
Cable color—North America and Canada
Cable color—EU
L
Hot/Line (L)
Black (1)
Brown
N
Neutral (N)
White (2)
Blue
Protective earth ground (PE)
Green with yellow stripe
Green with yellow stripe
English   17

### UM PDF p18

Figure 11  Connect to AC power
4.4.5
Connect to LAN1
Connect the analyzer to LAN1. Refer to Figure 12.
18   English

### UM PDF p19

Figure 12  Ethernet connections
1   Ethernet connector for LAN2 
2   Ethernet connector for LAN1 
4.4.6
Connect the Modbus TCP/IP, Profinet or Ethernet IP (optional)
Connect the analyzer to Modbus TCP/IP, Profinet or Ethernet IP as necessary with the
LAN2 connection. Refer to Figure 12 on page 19 for the location of the LAN2 connection. Refer to
the SC4500 Controller documentation for the Modbus configuration instructions and telegram tags.
4.5 Install the chloride or fluoride electrode
Install the chloride or fluoride electrode in the flow cell. Refer to the illustrated steps in Figure 13.
Figure 13  Install the chloride or fluoride electrode
English   19

### UM PDF p20

20   English

### UM PDF p21

4.6 Plumbing
4.6.1
Sample line guidelines
C A U T I O N
 
Fire hazard. This product is not designed for use with flammable samples.
Select a good, representative sampling point for the best instrument performance. The sample must
be representative of the entire system.
• Make sure that the sample flow is higher than the flow to the analyzer.
• Make sure that the sample line is at atmospheric pressure if the analyzer uses a peristaltic pump
to move the sample into the flow cell.
• Make sure that the sample line collects sample from a small overflow vessel near to the analyzer.
• Use the sample line that is supplied. Do not change the length of the sample line.
The sample in the overflow vessel must be continuously refreshed. If the size of solids in the sample
is too high, sample filtration is also recommended.
4.6.2
Drain line guidelines
W A R N I N G
 
Fire hazard. The user is responsible to make sure that sufficient precautions are taken when the
equipment is used with methods that use flammable liquids. Make sure to obey correct user
precautions and safety protocols. This includes, but is not limited to, spill and leak controls, proper
ventilation, no unattended use, and that the instrument is never left unattended while power is
applied.
C A U T I O N
 
Chemical exposure hazard. Dispose of chemicals and wastes in accordance with local, regional and
national regulations.
N O T I C E
 
Do not connect the drain lines to other lines because backpressure or damage to the analyzer can occur. Make
sure that the drain lines are open to air.
N O T I C E
 
To prevent backpressure and damage to the analyzer, make sure that the analyzer is higher than the facility
drain(s) used and that the drain line has a constant downward slope. Install the drain lines with a 2.54 cm (1 inch)
or more vertical decrease for each 0.3 m (1 ft) length of tubing.
The analyzer uses the drain line to release the sample and reagents after analysis. Correct
installation of the drain lines is important to make sure that all of the liquid is removed from the
instrument. Incorrect installation can cause liquid to go back into the instrument and cause damage.
A floor or sink drain is sufficient for the drain line. The recommended external diameter for the drain
tube is 32 mm. Refer to Figure 14.
• Make the drain lines as short as possible.
• Make sure that the drain is lower than the analyzer.
• Make sure that the drain lines have a constant slope down.
• Make sure that the drain lines do not have sharp bends and are not pinched.
• Make sure that the drain lines are open to air and are at zero pressure.
• Make sure that the drain lines are closed to the ambient of the installation room.
• Do not block or submerge the drain line.
English   21

### UM PDF p22

A water connection near to the analyzer is also recommended so that the drain sink and drain tubing
are regularly flushed with clean water to prevent blockage by crystallization.
Refer to the Method & Reagent Sheet of the applicable EZ series model for more information on
reagents used in the analyzer. If the analyzer uses flammable reagents, make sure to obey the
safety precautions that follow:
• Do not plumb the drain line to a floor drain.
• Dispose of waste in accordance with local, state and national environmental regulations.
Figure 14  Drain plumbing
1   Analyzer
3   Enclosure drain tubing
2   Drain tubing
4   Drain outlet to an external location
4.6.3
Plumb the analyzer for the component test
C A U T I O N
 
Fire hazard. This product is not designed for use with flammable liquids.
Before the analyzer with all of the reagents is put into operation, a component test with deionized
water must be done. Refer to the illustrated steps in Figure 15 and to Do the component tests
on page 30.
22   English

### UM PDF p23

1. Install the pinch valve tube as shown in illustrated step 1 of Figure 15.
a. Push the black button, then push the tubing into the valve.
b. Release the button when the tubing is correctly installed.
2. Plumb all of the analyzer liquid tubing to a large bottle of deionized water to do a test of the
components. Refer to the illustrated step 2 in Figure 15. The tubing is factory installed.
Figure 15  Plumb the analyzer for the component test
English   23

### UM PDF p24

1   Deionized water
4   Reference 1 solution (REF1)
tube
7   Reagent tubing
2   Cleaning solution tube
5   Sample inlet tube
3   Reference 2 solution (REF2)
tube
6   Drain tubing
4.6.4
Connect the Moduplex panel (optional)
Multiple sample streams (channels) can be measured with the Moduplex panel. If the analyzer was
purchased with the Moduplex panel, connect the Moduplex panel to the analyzer.
Pre-requisites:
• Attach the Moduplex panel on a wall near the analyzer. Do not mount the Moduplex panel above
the analyzer. Make sure that the sample outlet of the Moduplex panel is lower than the flow cell of
the analyzer. The manufacturer recommends that the Moduplex panel is installed on the left side
of the analyzer. Refer to Figure 16.
• Use the sample line that is supplied. Do not change the length of the sample line.
• Connect the STR1–STR8 (P106) connectors in the analyzer to the bare wires of the electric valves
on the Moduplex panel (e.g., connect STR1 to the Channel 1 valve). Refer to Figure 10
on page 15. There is one electric valve for each channel (sample source) connected to the
Moduplex. Refer to Figure 17.
1. Plumb the sample inlet fittings on the Moduplex panel to the different sample sources to be
measured. Refer to Figure 17.
2. Plumb the sample overflow fittings on the Moduplex panel to a drain. Refer to Figure 17.
24   English

### UM PDF p25

Figure 16  Moduplex wall mount
English   25

### UM PDF p26

Figure 17  Moduplex panel
1   Channel 1 
6   Sample outlet fitting/Sample inlet fitting to the
analyzer7
2   Channel 2 
7   Bare wires of the electrical valves
3   Channel 3 
8   Sample overflow fittings
4   Channel 4 
9   Vent tubing, 3/8-inch OD
5   Sample inlet fittings, 1/4-inch OD
4.6.5
Plumb the EZ9150 panel to the analyzer (optional)
To plumb the EZ9150 panel to the analyzer, refer to the user manual supplied with the
EZ9150 panel.
4.6.6
Connect the air purge (optional)
If the analyzer is installed in a corrosive environment, supply 0.2 bar (20 kPa or 3 psi) of clean air to
the air purge fitting. The air purge pressurizes the enclosure to keep unwanted material out of the
analyzer. Refer to Figure 18.
7 Use the sample line that is supplied. Do not change the length of the sample line. Do not
connect the sample inlet tube of the analyzer to the sample outlet fitting of the Moduplex panel
until the component tests are complete. Refer to Do the component tests on page 30.
26   English

### UM PDF p27

Figure 18  Connect the air purge
Section 5 User interface and navigation
N O T I C E
 
Do not use writing tips of pens or pencils or other sharp objects to make selections on the screen or damage to
the screen will occur.
Figure 19 shows an overview of the main screen. Refer to Table 3 for the descriptions of the icons in
the display.
The instrument display is a touchscreen. Only use a clean, dry finger tip to navigate the functions of
the touchscreen. To prevent unwanted touches, the screen automatically locks after a period of
inactivity. Touch the screen and swipe up to set the screen back to operation again.
Note: To disable the Screen lock setting (or adjust the Waiting time setting for the screen lock), go to the General
configuration menu.
English   27

### UM PDF p28

Figure 19   Main screen
1   Status bar
3   Measurement window: shows the device name and
a measurement, push on the tile to show the device
detail screen
2   Diagnostic bar: shows the system messages and
alarm conditions. Push the bar to see the system
errors and warnings. Shows pending tasks and
information about the system.
4   Carousel icon: swipe left or right on the screen to
show the other screen views.
Table 3  Icon descriptions
Icon
Description
Icon
Description
Push to show the main menu.
3G/4G signal strength. Shows when a
USB box with a cellular modem is
connected to the controller.
Cloud connection
USB connection. Shows when a USB
flash drive is connected to the
controller. Blinks when there is data
transmission.
WiFi connection. Shows when a USB
box with a WiFi adapter is connected
to the controller.
Remote user. Shows when a remote
user is connected to the controller.
Screen lock. Shows when the screen
is locked.8 Swipe up to unlock the
screen.
Push to enter a submenu or go back
to the previous menu.
When in a sub menu, push the home
icon to go to the main screen.
Push a measurement window to show the device detail screen. Refer to Figure 20.
8 The Screen lock option is enabled by default.
28   English

### UM PDF p29

Figure 20  Device detail screen
1   Device name
2   Channel list
5.1 Device menu
Use the Device menu for the EZ3000sc to calibrate, operate and configure the analyzer.
To go to the device menu:
1. Push the main menu icon, then select Devices.
2. Select EZ3000sc.
Note: If the analyzer is in maintenance mode, "Maintenance" shows at the top of the next screen.
3. Scroll down to the bottom of the screen, then select Device menu.
Option
Description
Calibration
Starts a calibration or validation. Shows the calibration settings, validation settings and
history. Refer to Do a calibration on page 46.
Configuration
Shows the analyzer settings. Refer to Configure the analyzer settings on page 37.
Maintenance
Gives an overview of the device condition and device status. Sets the instrument to
operational or maintenance mode. Gives the workflows for the replacement parts and factory
service. Refer to Maintenance menu on page 49.
Diagnostics
Shows the device information, signals, counters and historical data.
5.2 Show the alarms and warnings
The diagnostic bar on the SC4500 Controller display shows the system messages and alarm
conditions. Push the bar on the display to see the system errors, warnings, pending tasks and
information about the system. Refer to the SC4500 Controller documentation for more information.
For information on the errors and warnings for the EZ3000sc, refer to the Troubleshooting
on page 60.
Section 6 Startup
6.1 Initial startup
Note: Make sure that the mounting, tubing and electrical installations are fully completed before startup. Refer to 
Installation on page 8.
When the analyzer is set to on for the first time, a start-up assistant will help with the first steps to
complete the setup. Complete all of the steps that follow to make sure that the analyzer is operating
correctly.
Note: Make sure to use the correct reagents for the selected measuring range. Refer to Prepare and replace the
reagents on page 51 for more information.
English   29

### UM PDF p30

1. Open the analyzer door. Refer to Open the analyzer door on page 12.
2. Set the power switch to the ON position. Refer to Figure 9 on page 14.
3. Close the analyzer door with the supplied key.
4. Wait for the initialization procedure to complete.
5. Respond to the prompts on the display to select the language, time zone, date and time.
To configure the other controller settings, refer to the SC4500 Controller documentation.
6. Tap the display to show the EZ3000sc menu.
7. Select Device menu to start the start-up assistant.
The welcome screen shows.
8. Complete the steps shown on the display to select the applicable measurement range. Push OK.
9. If a filtration unit is installed, select On. If not, select Off.
10. Select the number of channels for the analyzer. Push OK.
11. If the configuration shown on the summary page is correct, push OK.
The EZ3000sc main menu shows.
12. Continue with the component test. Refer to Do the component tests on page 30.
6.2 Do the component tests
W A R N I N G
 
Pinch hazard. Parts that move can pinch and cause injury. Do not touch moving parts.
Do the component tests before the analyzer is put into operation. Use the Maintenance menu to
start the different analyzer functions to examine the component operation. Refer to Maintenance
menu on page 49.
Pre-requisites:
• If the analyzer is in operational mode, select Maintenance > Start maintenance mode.
• Make sure that the sample, reagent and solution tubing are in a container of deionized water.
Refer to Plumb the analyzer for the component test on page 22.
• Make sure that the chloride or fluoride electrode is installed. Refer to Install the chloride or fluoride
electrode on page 19.
6.2.1
Examine the stirrer
1. Make sure that the stirrer is in the bottom of the flow cell. Refer to Figure 21.
2. Examine the stirrer during the priming procedure to make sure that the stirrer turns correctly.
Note: The priming procedure is started in Examine the pumps and pinch valves on page 31.
30   English

### UM PDF p31

Figure 21  Examine the stirrer
6.2.2
Examine the pumps and pinch valves
1. Examine the pumps and pinch valves operation to make sure that there are no leaks.
2. Make sure that the flow cell fills with deionized water. Refer to Figure 22.
3. Make sure that deionized water goes out the drain tubing.
4. Select Maintenance > Start priming and prime all of the liquids separately.
If a leak occurs, examine all of the connections and refer to Troubleshooting on page 60.
a. Select Prime reference 1 and push OK.
b. Select Prime reference 2 and push OK.
c. Select Prime cleaning solution and push OK.
d. Select Prime channel > Prime all channels and push OK.
Each prime procedure is automatically stopped when the procedure is completed.
English   31

### UM PDF p32

Figure 22  Examine the pumps and pinch valves
1   Cleaning solution tube
4   Sample inlet tube
2   Reference 2 solution (REF2) tube
5   Reagent tube
3   Reference 1 solution (REF1) tube
6   Drain tubing
6.2.3
Examine the micropumps
Examine the micropumps for leaks and air bubbles.
1. Select Maintenance > Start priming > Prime all reagents.
2. Make sure that deionized water goes into the micropump through each of the the micropump
(reagent) tubes. Then, into the flow cell continuously with no air bubbles. Refer to Figure 23.
32   English

### UM PDF p33

Figure 23  Examine the micropumps
3. If the micropumps do not operate correctly (bubbles in the tubing), use the syringe procedure to
push deionized water into the applicable tubing to remove the bubbles. Refer to Figure 24.
Figure 24  Syringe procedure
6.3 Do an input signal test
Do a test of the digital inputs before the analyzer is put into operation.
English   33

### UM PDF p34

Pre-requisites: Connect the digital inputs to an external potential-free contact (24 VDC).
Do a digital input signal and analog output signal test as follows:
1. Push the main menu icon. then select Devices.
2. Select EZ3000sc.
3. Scroll down to the bottom of the screen, then select Device menu.
4. Select Diagnostics > Signals.
The signals at the digital inputs show.
5. Compare the status of the digital inputs on the display to the voltages supplied to the digital inputs
(24 V = On; 0 V = Off).
6.4 Do an output signal test
Do a test of the analog outputs before the analyzer is put into operation.
Pre-requisites: Configure the analog outputs (AO1–AO8, P101) to select the channel measurement
represented by each analog output. Refer to Configure the analog outputs on page 39.
Do an analog output signal test as follows:
1. Push the main menu icon.
2. Select Outputs > mA outputs > Test/maintenance.
Option
Description
Function test
Does a test on the outputs on the selected module.
Output status
Shows the condition of the outputs on the selected module.
3. Use a multi-meter to measure the mA value at each analog output.
4. Compare the mA value measured at the analog outputs to the expected mA values.
6.5 Set the channel sequence
Select the sequence in which the channels are measured, the number of times each channel is
measured and the waiting time before a channel is measured. Enter a maximum of 16 lines with a
maximum of 16 cycles each.
1. Push the main menu icon, then select Devices.
2. Select EZ3000sc.
3. Scroll down to the bottom of the screen, then select Device menu.
4. If the analyzer is in operational mode, select Maintenance > Start maintenance mode.
Wait until the analyzer is in maintenance mode.
5. Select Configuration > Channel sequence setup.
6. Use the arrows on the side bar to select a position (number in the sequence), then push OK to
configure that position.
7. Select an option.
Option
Description
Select
Selects the applicable channel or waiting time.
Number of measurements
Sets the number of measurements for a channel.
Waiting time
Sets the waiting time for the selected channel.
8. Push OK to save the changes.
34   English

### UM PDF p35

6.6 Plumb the solutions and sample
C A U T I O N
 
Chemical exposure hazard. Obey laboratory safety procedures and wear all of the personal protective
equipment appropriate to the chemicals that are handled. Refer to the current safety data sheets
(MSDS/SDS) for safety protocols.
C A U T I O N
 
Chemical exposure hazard. Dispose of chemicals and wastes in accordance with local, regional and
national regulations.
C A U T I O N
 
Fire hazard. This product is not designed for use with flammable liquids.
The reagent containers are supplied with the analyzer. Refer to Figure 25. The containers for
Reference 1 solution and Reference 2 solution and deionized water are supplied by the user. More
containers can be purchased by the manufacturer.
Install the containers
• as near as possible to the analyzer
• 1 meter below the bottom of the analyzer
Refer to Figure 25 for the container installation.
The reagents and solutions are supplied by the user. Use only reagents supplied by a certified
company or use manufacturer dedicated reagents. As an alternative, reagents can be prepared by
the user. Follow the instructions in the Method & Reagent Sheet for the applicable model found on
the manufacturer's website.
The tubing is factory installed. Read the label on each tube to identify the correct plumbing
connection. Refer to the applicable Method & Reagent Sheet for the model found on the
manufacturer's website for the correct reagents, solutions and standards.
1. After the component tests are done, install the "CLEAN" (cleaning solution), "REF1" (Reference
1 solution) and "REF2" (Reference 2 solution) tubing in the related containers. Refer to Figure 25.
2. Install the red reagent tube in the reagent container with the same color on the label.
3. Plumb the sample source (or the sample outlet of the Moduplex panel or filter panel) to the
sample inlet tube of the analyzer. Refer Figure 25.
4. Push the main menu icon, then select Devices.
5. Select EZ3000sc.
6. Scroll down to the bottom of the screen, then select Device menu.
7. Select Maintenance > Start priming > Prime all.
English   35

### UM PDF p36

Figure 25  Container installation
1   Sample inlet tubing
3   Reference 2 solution (REF2)
tube
5   Reagent (micropump) tubing
2   Cleaning solution tubing
4   Reference 1 solution (REF1)
tube
6   Drain tubing
36   English

### UM PDF p37

6.7 Do a validation before initial startup
Do a validation to make sure that the measurements are within the tolerance range. Refer to Do a
validation on page 46 for more information about validation.
1. Push the main menu icon, then select Devices.
2. Select EZ3000sc.
3. Scroll down to the bottom of the screen, then select Device menu.
4. To start a validation, select Calibration > Validation > Start validation.
The validation measures the deionized water in the Reference 2 bottle.
5. To show the results, select an option:
• Calibration > Validation > Validation history
• Diagnostics > Historical data > Validation
6.8 Start the analyzer
To start the analyzer:
1. Push the main menu icon, then select Devices.
2. Select EZ3000sc.
3. Scroll down to the bottom of the screen, then select Device menu.
4. Select Maintenance > Start operational mode.
Section 7 Operation
W A R N I N G
 
Chemical exposure hazard. Obey laboratory safety procedures and wear all of the personal protective
equipment appropriate to the chemicals that are handled. Refer to the current safety data sheets
(MSDS/SDS) for safety protocols.
7.1 Set the password for menu access
Refer to the SC4500 Controller documentation to configure the menu access to prevent unwanted
changes to the special device menus. The default password for the SC4500 Controller is "SC4500".
7.2 Configure the analyzer settings
Configure the analyzer settings as follows:
Note: Most of the analyzer settings are intended for advanced user levels. Refer to Set the password for menu
access on page 37. The Name, Channel names and resolution settings can be changed by all of the users.
1. Push the main menu icon, then select Devices.
2. Select EZ3000sc.
3. Scroll down to the bottom of the screen, then select Device menu.
4. Select Configuration.
5. Configure each option.
Option
Description
Name
Changes the name of the analyzer. The name is limited to 16 characters in any
combination of letters, numbers, spaces or punctuation.
Channel names
Changes the name or location of the sample source. The name is limited to
16 characters in any combination of letters, numbers, spaces or punctuation.
Parameter
Shows the measured parameter that shows on the display.
English   37

### UM PDF p38

Option
Description
Unit
Selects the measurement unit that shows on the display. Options: ppm (default), ppb,
mg/L, µg/L or g/L)
Note: The options available are different for each analyzer model.
Resolution
Sets the number of decimal places that show on the display for measurements (0 to
4).
Output mode
Sets the value shown on the analog outputs when the analyzer is in maintenance
mode.
Active—The analog outputs continue to represent the measured parameter.
Hold (default)—The analog outputs do not change. The signals at the analog outputs
represent the last measured value.
Transfer—Sets the analog outputs to the Transfer value. Refer to the
SC4500 Controller documentation to set the Transfer value of the analog outputs.
Measurement
interval
Selects the time between the start of a measurement and the subsequent
measurement in minutes. Select an option: Continuous, 5, 10, 15, 20, 30, 60 or
120 minutes.
Note: Only the settings applicable to the analysis method can be selected.
Channel sequence
setup
Refer to Set the channel sequence on page 34.
Automatic cleaning
Sets when the cleaning cycle occurs. A cleaning cycle keeps the sample tubing and
flow cell clean and without blockages and buildup.
Note: For the recommended cleaning solution, refer to the applicable Method &
Reagent Sheet for the model found on the manufacturer's website or contact technical
support.
Interval—Sets the interval for cleaning cycles. Options: Off, 1 hour, 2 hours, 3 hours,
6 hours, Daily or Weekly
Weekday—Shows when Interval is set to Weekly. Selects the days of the week when
a cleaning cycle is done.
Start time—Selects the start time for the cleaning cycles.
EZ9150
Selects the settings for the optional EZ9150 filtration panel. For more information, refer
to the EZ9150 panel user manual.
Flushing
Selects the flushing volumes for the flushing procedure of each channel. Default:
disabled
Sampling cycle
Sets the times of the sampling cycle for the analysis measurements.
Initialization after
inactivity
Sets the time after which the analyzer must be initialized after inactivity. If the analyzer
was not in operation, all chemical solutions must be initialized before the subsequent
measurement. If the time is set to OFF, the initialization must be started manually.
Refer to Maintenance menu on page 49. Options: Off, 2 hours, 4 hours or 6 hours
Out-of-range
warning
Sets the lower limit and upper limit warning for measurement values to On or Off.
Measurement
range
Selects the applicable measurement range. Options:
•
0 = Standard range
•
A = 10%
•
B = 25%
•
C = 50%
Note: Make sure to install the correct reagents for the selected measuring range.
Refer to the applicable Method & Reagent Sheet that is available on the website of the
manufacturer.
38   English

### UM PDF p39

Option
Description
Number of
channels
Selects the number of channels for the analyzer when a Moduplex panel is connected.
Options:
•
1 channel
•
2 channels
•
4 channels
•
8 channels
Export & Import
configuration
Starts the export (or import) of the configuration and calibration data to the USB flash
drive installed in the SC4500 Controller.
Reset to defaults
Sets the analyzer settings to the factory defaults.
7.3 Configure the analog outputs
Configure the analog outputs that are connected to the external devices. Refer to the instructions in
the SC4500 Controller documentation.
The default Parameter setting for each analog output follow. The Parameter setting identifies the
measured value represented by the analog output.
• AO1—Measurement 1 = Channel 1 measurement
• AO2—Measurement 2 = Channel 2 measurement
...
• AO8—Measurement 8 = Channel 8 measurement
To change the Parameter setting for an analog output, do the steps that follow:
1. Push the main menu icon, then select Outputs.
2. Select an option.
• mA outputs - AOC1— AO1 to AO4 
• mA outputs- AOC2— AO5 to AO8 
3. Select System setup.
4. Select the analog output. For example, Channel 1 = AO1.
5. Select Source, then select EZ3000sc.
6. Select Parameter, then select an option.
Note: To do a test on the analog outputs, refer to Do an output signal test on page 34.
7.4 Configure the Modbus RTU and Modbus Ethernet
Use the Modbus registers in the control system to configure and get data from the analyzer. Refer to 
Table 4.
Table 4  Modbus registers
Register
(Modbus
RTU only)
Name
Description
Length
(bytes)
Type
40011 
Channel 1
Measurement value of Channel 1 
2 
float
40013 
Channel 2
Measurement value of Channel 2 
2 
float
40015 
Channel 3
Measurement value of Channel 3 
2 
float
40017 
Channel 4
Measurement value of Channel 4 
2 
float
40019 
Channel 5
Measurement value of Channel 5 
2 
float
40021 
Channel 6
Measurement value of Channel 6 
2 
float
English   39

### UM PDF p40

Table 4  Modbus registers (continued)
Register
(Modbus
RTU only)
Name
Description
Length
(bytes)
Type
40023 
Channel 7
Measurement value of Channel 7 
2 
float
40025 
Channel 8
Measurement value of Channel 8 
2 
float
40476 
Reference 1
Measurement value of Reference
1 (REF1)
2 
float
40478 
Reference 2
Measurement value of Reference
2 (REF2)
2 
float
40432 
Remote start of
measurement
Starts a measurement on one channel:
1 = Channel 1 
2 = Channel 2 
3 = Channel 3 
4 = Channel 4 
5 = Channel 5 
6 = Channel 6 
7 = Channel 7 
8 = Channel 8 
9 = Reference 1 
10 = Reference 2 
After confirmation, the value is
automatically set to 0.
1 
unsigned int
40429 
Remote start of
calibration
Starts a calibration:
1 = Two-point calibration
2 = Offset calibration
After confirmation, the value is
automatically set to 0.
1 
unsigned int
40430 
Remote start of
validation
Starts a validation:
1 = Start validation
After confirmation, the value is
automatically set to 0.
1 
unsigned int
40431 
Remote start of
cleaning
Starts a cleaning:
1 = Start cleaning
After confirmation, the value is
automatically set to 0.
1 
unsigned int
40462 
Remote switch of
maintenance
Switches the analyzer to maintenance
mode during operation mode
1 = Go to maintenance mode
1 
unsigned int
40334 
Signal (Reference 1)
Signal of Reference 1 (REF1 average) of
the last calibration (mAU)
2 
float
40340 
Signal (Reference 2)
Signal of Reference 2 (REF2 average) of
the most recent calibration (mAU)
2 
float
40346 
Slope correction
Process slope (Default 1; minimum =
0.5 and maximum = 1.5)
2 
float
40348 
Offset correction
Process offset (Default 0; minimum =
-0.5 x range + 0.5 range)
2 
float
40386 
Number of
measurements with
Reference 1
The number of Reference 1 (REF1)
measurements used during calibration
1 
unsigned int
40   English

### UM PDF p41

Table 4  Modbus registers (continued)
Register
(Modbus
RTU only)
Name
Description
Length
(bytes)
Type
40387 
Number of
measurements with
Reference 2
The number of Reference 2 (REF2)
measurements used during the
calibration
1 
unsigned int
40458 
Slope
Slope of the ISE electrode (mV/Decade)
2 
float
40460 
Offset
Offset of the electrode (mV of REF1)
2 
float
40464 
Last calibration date
The time of the most recent calibration
2 
unsigned int
40448 
Measuring mV signal of
sample
The mV measured if the flow cell is filled
with sample.
2 
float
40454 
Measuring mV1 signal
The mV measured after the addition 3.
2 
float
40433 
Status
The actual procedure of the analyzer
1 
unsigned int
40463 
Channel of analysis
The actual channel of the measurement
1 
unsigned int
40475 
Analysis ready
If the analyzer is standby, the value is 1.
If the analyzer is busy, the value is 0.
1 
unsigned int
40127 
Unit
SC Controller unit number
1 
unsigned int
40434 
Remaining time
The time that remains of the procedure(s)
1 
unsigned int
40496 
Analysis state
Condition of the analysis
1 
unsigned int
40634 
Electrode signal
The actual value of the electrode (mV)
2 
float
40924 
Electrode signal
standard deviation
The actual deviation of the electrode
signal (mV)
2 
float
40854 
Temperature
The actual temperature of the electrode
heater (°C)
2 
float
40893 
Tubings
The value of the lifetime counter for the
tubing (hours)
1 
int
40894 
Duckbills
Value of the lifetime counter for the
duckbills (hours)
1 
int
40896 
Chemicals
Value of the lifetime counter for the
chemicals (hours)
1 
int
40384 
Electrode
Value of the lifetime counter for the
electrode (hours)
1 
int
49987 
Process events
Refer to Table 5.
2 
—
49985 
Error condition
2 
—
49983 
Warning condition
2 
—
49990 
Measurement available
1 
—
49989 
Measurement warning
1 
—
49930 
Classified error
Refer to Table 6.
1 
—
49931 
Classified Status 1 
Refer to Table 7.
1 
—
49932 
Classified Status 2 
49933 
Classified Status 3 
49934 
Classified Status 4 
English   41

### UM PDF p42

Table 5  Warnings, errors and events
Value
Warning
Error
Process event
0 
—
I/O communication has failed!
Maintenance
1 
Examine sensor 1.
—
Cleaning
2 
—
—
Validation
3 
Reagent level is low.
—
Grab sample
4 
—
—
Prime
5 
—
—
Calibration
6 
—
—
Measuring channel 1
7 
—
—
Measuring channel 2
8 
—
—
Measuring channel 3
9 
—
Temperature sensor 1 connection has
failed!
Measuring channel 4
10 
—
—
Measuring channel 5
11 
—
—
Measuring channel 6
12 
Validation value is out of range!
—
Measuring channel 7
13 
—
Reagent replacement is overdue!
Measuring channel 8
14 
mV values are out of range.
—
Measuring reference 1
15 
Measurement channel 1 out of range
Parameter 1 calibration has failed!
Measuring reference 2
16 
Measurement channel 2 out of range
—
—
17 
Measurement channel 3 out of range
—
—
18 
Measurement channel 4 out of range
Validation value is out of range!
—
19 
Measurement channel 5 out of range
—
—
20 
Measurement channel 6 out of range
—
—
21 
Measurement channel 7 out of range
—
—
22 
Measurement channel 8 out of range
—
—
23 
—
—
—
24 
Electrode temperature is too high
Electrode temperature is too low
—
25 
—
—
—
26 
—
—
—
Table 6  Classified error register (49930) 
Bit
Error or warning
Note
0 
Measurement calibration error
An error occurred during the last calibration.
1 
Electronic adjustment error
An error occurred during the last electronic calibration.
2 
Cleaning error
The last cleaning cycle could not be completed.
3 
Measuring module error
A failure occurred in the measuring module.
4 
System re-initialization error
Some settings are not consistent and have been set to the factory
defaults.
42   English

### UM PDF p43

Table 6  Classified error register (49930) (continued)
Bit
Error or warning
Note
5 
Hardware error
A hardware error was detected.
6 
Internal communication error
A communication failure was detected.
7 
Humidity error
Excess humidity was detected in the instrument.
8 
Temperature error
The temperature in the instrument is more than the set limit.
9 
Reserved for later use
Stays at 0.
10 
Sample warning
Some action is necessary on the sample system.
11 
Calibration warning
The last calibration may not be accurate.
12 
Measurement warning
One or more of the measurements may not be accurate (e.g., out of
range).
13 
Safety warning
A condition was detected that may result in a safety hazard.
14 
Reagent warning
Some action is necessary on the reagent system.
15 
Maintenance is necessary warning
Maintenance is necessary.
Table 7  Classified Status 1, 2, 3 and 4 register (49931—49934) 
Bit
Register
Note
49931 
49932 
49933 
49934 
0 
Calibration in progress
Reserved for
later use
Reserved for
later use
Reserved for
later use
The instrument has
been set to calibration
mode. The
measurements may
not be correct.
1 
Cleaning in progress
Reserved for
later use
Reserved for
later use
Reserved for
later use
The instrument has
been set to cleaning
mode. The
measurements may
not be correct.
2 
Service/Maintenance
menu
Reserved for
later use
Reserved for
later use
Reserved for
later use
The instrument has
been set to service or
maintenance mode.
The measurements
may not be correct.
3 
Common error
Reserved for
later use
Reserved for
later use
Reserved for
later use
An error occurred.
Refer to Table 6.
4 
Measurement 0 bad
quality
Measurement
4 bad quality
Measurement
8 bad quality
Measurement
12 bad quality
The precision of the
measurement is not
within the set limits.
5 
Measurement 0 low limit
Measurement
4 low limit
Measurement
8 low limit
Measurement
12 low limit
The measurement is
below the
measurement range.
6 
Measurement 0 high
limit
Measurement
4 high limit
Measurement
8 high limit
Measurement
12 high limit
The measurement is
above the
measurement range.
7 
Measurement 1 bad
quality
Measurement
5 bad quality
Measurement
9 bad quality
Measurement
13 bad quality
The precision of the
measurement is not
within the set limits.
English   43

### UM PDF p44

Table 7  Classified Status 1, 2, 3 and 4 register (49931—49934) (continued)
Bit
Register
Note
49931 
49932 
49933 
49934 
8 
Measurement 1 low limit
Measurement
5 low limit
Measurement
9 low limit
Measurement
13 low limit
The measurement is
below the
measurement range.
9 
Measurement 1 high
limit
Measurement
5 high limit
Measurement
9 high limit
Measurement
13 high limit
The measurement is
above the
measurement range.
10 
Measurement 2 bad
quality
Measurement
6 bad quality
Measurement
10 bad quality
Measurement
14 bad quality
The precision of the
measurement is not
within the set limits.
11 
Measurement 2 low limit
Measurement
6 low limit
Measurement
10 low limit
Measurement
14 low limit
The measurement is
below the
measurement range.
12 
Measurement 2 high
limit
Measurement
6 high limit
Measurement
10 high limit
Measurement
14 high limit
The measurement is
above the
measurement range.
13 
Measurement 3 bad
quality
Measurement
7 bad quality
Measurement
11 bad quality
Measurement
15 bad quality
The precision of the
measurement is not
within the set limits.
14 
Measurement 3 low limit
Measurement
7 low limit
Measurement
11 low limit
Measurement
15 low limit
The measurement is
below the
measurement range.
15 
Measurement 3 high
limit
Measurement
7 high limit
Measurement
11 high limit
Measurement
15 high limit
The measurement is
above the
measurement range.
7.5 Set up the remote control with digital inputs
The analyzer can be operated remotely. Use remote operation to:
• Put the instrument in operation or standby.
• Start the analyzer again on Channel 1 and/or on Channel 2.
44   English

### UM PDF p45

Connect the digital inputs DI1 and DI2. Use the FCT3 contact to see if the analyzer can start again.
Refer to Figure 26 and to Table 4 on page 39.
Note: If remote control is necessary for more than 2 channels, the use of Modbus is necessary. Refer to Configure
the Modbus RTU and Modbus Ethernet on page 39.
Figure 26  Remote control connectors
1   FCT2—Device is in Maintenance mode
3   DI1—Start the measurements on Channel 1 
2   FCT3—Measurements can start again (Standby
mode)
4   DI2—Start the measurements on Channel 2 
7.6 Prognosys diagnostic system
The Prognosys diagnostic system shows the status of maintenance tasks and gives the status of the
instrument condition. The measure indicator monitors the instrument components and uses the
information to show the condition of the instrument. The service indicator counts the number of days
until the maintenance tasks must be completed.
If the controller has Prognosys enabled, the Prognosys icon shows on the measurement window in
the main view. The device screen shows the device measurement quality with a percentage of the
health indication. In addition, the device screen shows the maintenance tasks with the number of
days that remain until the tasks must be completed.
Refer to Prognosys messages on page 62 for more information about Prognosys messages.
7.7 Stop the analyzer
1. Push the main menu icon, then select Devices.
2. Select EZ3000sc.
3. Scroll down to the bottom of the screen, then select Device menu.
4. Select Maintenance > Stop analyzer.
7.8 Show the historical data
The analyzer records the data for the latest 20 measurements for each category, which includes the
channel, date and time. The historical data is for technical support use only to troubleshoot the
analyzer.
1. Push the main menu icon, then select Devices.
2. Select EZ3000sc.
3. Scroll down to the bottom of the screen, then select Device menu.
4. Select Diagnostics > Historical data.
English   45

### UM PDF p46

7.9 Do a calibration
Calibrate the analyzer at regular intervals, for example, weekly or every time new bottles of reagents
are installed, or when a validation warning occurs.
1. Push the main menu icon, then select Devices.
2. Select EZ3000sc.
3. Scroll down to the bottom of the screen, then select Device menu.
4. Select Calibration.
5. Select an option.
Option
Description
Start
calibration
Starts a calibration. Options: 2-point calibration (default) or Offset calibration
(REF1 standard only).
Automatic
calibration
Selects when automatic calibrations occur.
Interval—Sets the calibration interval to Off, 6 hours, 12 hours, Daily or Weekly.
Weekday—Shows when Interval is set to Weekly. Selects the days of the week when a
calibration is done.
Start time—Selects the start time for the calibrations.
Calibration type—Selects the type of calibration to be done. Options: 2-point calibration or
Offset calibration.
Calibration
settings
The option is only intended for advanced user levels. Refer to Set the password for menu
access on page 37.
Sets the calibration Slope correction, Offset correction, Concentration (Reference 1),
Concentration (Reference 2), Signal (Reference 1), Signal (Reference 2) and resets the
calibration settings to the defaults (Reset to defaults).
Calibration
history
Shows the calibration history.
Validation
Goes to the Validation menu. Refer to Do a validation on page 46.
Grab sample
Starts an automatic grab sample procedure if the grab sample option is available on the
analyzer.
Start grab sample —Measures the sample from the grab sample bottle. Refer to 
Complete a grab sample procedure (optional) on page 47.
Start grab sample and skip first measurement —Skips the first measurement after the
grab sample procedure is started. Measures the sample from the grab sample bottle. Refer
to Complete a grab sample procedure (optional) on page 47.
Offset correction —Calculates the offset correction when the lab value is entered.
Grab sample history —Shows the date, time and value of the most recent grab sample.
7.10 Do a validation
At regular intervals, do a validation to make sure that the measurements are within the tolerance
range. If a validation warning occurs, refer to Troubleshooting on page 60 and examine the analyzer
operation.
1. Push the main menu icon, then select Devices.
2. Select EZ3000sc.
3. Scroll down to the bottom of the screen, then select Device menu.
4. Select Calibration > Validation.
5. Configure each option.
Option
Description
Start validation
Starts the validation procedure.
46   English

### UM PDF p47

Option
Description
Automatic validation
Selects when automatic validations occur.
Interval—Sets the validation interval to Off, 6 hours, 12 hours, Daily or Weekly.
Weekday—Shows when Interval is set to Weekly. Selects the days of the week
when a validation is done.
Start time—Selects the start time for the validations.
Validation history
Shows the last 20 validation results.
Channel
Selects the channel to measure for validations (default: Reference 2).
Lower limit
Sets the minimum value of the tolerance range for validations.
Note: To disable the validation warning/alarm, set the Lower limit and Upper limit
settings to 0.
Upper limit
Sets the maximum value of the tolerance range for validations.
Number of
measurements
Sets the number of measurements done during the validation process.
Warning level
Sets the warning level for a validation failure.
If an error or warning is set, the output value changes based on the set
configuration in the output card.
A failed validation occurs when the validation measurement is not within the Lower
limit and Upper limit settings. Options: Warning or Error
6. To start a validation, select Calibration > Validation > Start validation.
Make sure that the bottle is connected to the correct sample line. Default: Reference 2 
7. To show the results, select an option:
• Calibration > Validation > Validation history
• Diagnostics > Historical data > Validation
7.11 Start a cleaning cycle
To start a cleaning cycle:
1. Install the cleaning solution bottle on the CLEAN line.
Note: For the recommended cleaning solution, refer to the applicable Method & Reagent Sheet for the model
found on the manufacturer's website or contact technical support.
2. Push the main menu icon, then select Devices.
3. Select EZ3000sc.
4. Scroll down to the bottom of the screen, then select Device menu.
5. Select Maintenance > Start cleaning.
Wait until the cleaning procedure is complete and the instrument stops.
6. To schedule automatic cleaning cycles, configure the Automatic cleaning settings. Refer to 
Configure the analyzer settings on page 37.
7.12 Complete a grab sample procedure (optional)
The integrated grab sample process measures the sample for external analysis.
Items to collect:
• Personal protective equipment (refer to MSDS/SDS)
• 250-mL grab sample bottle
1. To prevent contamination, make sure that the grab sample bottles are empty, dry and clean.
2. Collect and prepare the sample in two bottles.
Note: Use the 250-mL grab sample bottle for the analyzer measurement.
Note: Supply the second bottle to the laboratory immediately.
English   47

### UM PDF p48

3. Close the 250-mL grab bottle with the tubing cap of the analyzer.
4. Put the grab sample bottle in the grab sample holder. Refer to Figure 27.
5. Select EZ3000sc > Device menu > Calibration > Grab sample.
6. Select Start grab sample.
7. Push OK.
Then, the analyzer starts the grab sample measurement (5 to 10 minutes).
8. After the procedure, remove the grab sample bottle. Discard the contents of the bottle.
9. Clean the bottle and tubing.
10. Put a clean grab sample bottle in the grab sample holder.
11. When the laboratory measurement is available, do an offset correction. Refer to Do an offset
correction on page 48.
Figure 27  Grab sample holder
1   250-mL grab sample bottle
2   Grab sample holder
7.12.1
Do an offset correction
After the grab sample is collected and measured, and the laboratory values are available, the
analyzer can calculate the offset.
1. Select EZ3000sc > Device menu > Calibration > Grab sample > Offset correction > Lab
value.
2. Enter the laboratory value. Push OK.
The offset is calculated automatically and adjusts the analyzer calibration.
Section 8 Maintenance
D A N G E R
 
Electrocution hazard. Remove power from the instrument before doing maintenance or service
activities.
48   English

### UM PDF p49

W A R N I N G
 
Multiple hazards. Only qualified personnel must conduct the tasks described in this section of the
document.
W A R N I N G
 
Pinch hazard. Parts that move can pinch and cause injury. Do not touch moving parts.
C A U T I O N
 
Chemical exposure hazard. Obey laboratory safety procedures and wear all of the personal protective
equipment appropriate to the chemicals that are handled. Refer to the current safety data sheets
(MSDS/SDS) for safety protocols.
C A U T I O N
 
Chemical exposure hazard. Dispose of chemicals and wastes in accordance with local, regional and
national regulations.
8.1 Maintenance menu
Note: When the device is in operational mode, not all of the maintenance options on the Maintenance screen show.
1. Push the main menu icon, then select Devices.
2. Select EZ3000sc.
3. Scroll down to the bottom of the screen, then select Device menu.
4. Select Maintenance > Start maintenance mode.
5. Select an option.
Option
Description
Status
Shows if the instrument is in maintenance mode or operational mode.
Sequence
Shows the sequence that is in process.
Remaining time
Shows the time until the sequence is done.
Trigger
Shows how the analyzer was started.
Manual—The analyzer was started manually at the user interface.
Sequence—The analyzer is in operational mode and a channel sequence is in
process.
Remote—The analyzer was started remotely using a digital input or a Modbus
command.
Start operational
mode
Sets the instrument to operational mode.
Stop analyzer
Stops the processes that are in operation.
Reset errors
Removes all of the error notifications.
Start cleaning
Starts a cleaning cycle.
English   49

### UM PDF p50

Option
Description
Start priming
Starts all of the pumps or the selected pump(s) for the reagents, reference solutions,
cleaning solution, rinsing, channels (sample sources) or dispenser. Options:
•
Prime all—Sets the drain pump on. The options are primed in the sequence that
follow:
1.
All micropumps at the same time
2.
Ref1 
3.
Ref2 
4.
Cleaning
5.
Sample
6.
Rinse
7.
Dispenser
•
Prime all reagents
•
Prime reagent 1 (red)
•
Prime reference 1
•
Prime reference 2
•
Prime cleaning solution
•
Prime channel—Selects Prime all channels, Prime channel 1 or Prime
channel 2
Each prime procedure is automatically stopped when the procedure is completed.
Start backflush
Flushes the liquid in all of the tubing in the opposite direction when a rinse pump is
available.
Replacement
Starts the individual maintenance tasks with guided instructions. After a workflow is
completed, the counter is automatically set to the applicable container volume.
Options:
•
Chemicals—Sets the counters to the applicable container volumes after the
reagents and solutions are replaced. Edits the container volumes after the
reagents and solutions are replaced. Refer to Prepare and replace the reagents
on page 51.
•
Tubings—Refer to Replace the tubing on page 53.
•
Duckbills—Starts the workflow of all of the reagent micropumps (or a specified
micropump) to prepare the analyzer for a duckbill replacement. Refer to Replace
the micropump duckbills on page 54.
•
Electrode—Starts a workflow to replace the electrode. Refer to Replace the
chloride or fluoride electrode on page 56.
Analysis test
Starts an analysis test for an individual channel.
Decommission
analyzer
Shuts down the analyzer for a short period of time or for an extended period of time.
Refer to Shut down the analyzer on page 59.
Factory service
For service use only
8.2 Maintenance schedule
Table 8 shows the recommended schedule of maintenance tasks. Facility requirements and
operating conditions can increase the frequency of some tasks.
Table 8   Maintenance schedule
Task
1 day
7 days
30 days
90 days
6 months
1 year
As necessary
Show the alarms and warnings
on page 29
X
X
Examine for leaks and malfunctions
on page 51
X
X
50   English

### UM PDF p51

Table 8   Maintenance schedule (continued)
Task
1 day
7 days
30 days
90 days
6 months
1 year
As necessary
Prepare and replace the reagents
on page 51
X
Do a calibration on page 46
X
X
X
Clean the analyzer components
on page 52
X
X
Clean the drain tubing on page 53
X
Replace the tubing on page 53
X
Replace the micropump duckbills
on page 54
X
Replace the chloride or fluoride
electrode on page 56
X
Replace the fuses on page 58
X
8.3 Examine for leaks and malfunctions
1. Make sure that all of the components in the analyzer cabinet operate correctly (e.g, pumps,
valves and stirrer). Refer to Do the component tests on page 30.
2. Examine all of the components in the analysis compartment, the connectors and tubings for
leaks. Stop any leaks found.
3. Examine the Reference 1 solution, Reference 2 solution, cleaning solution and the sample inlet
tube connections. Make sure that the connections are tight and have no leaks. Refer to Figure 25
on page 36.
8.4 Prepare and replace the reagents
W A R N I N G
 
Fire hazard. The user is responsible to make sure that sufficient precautions are taken when the
equipment is used with methods that use flammable liquids. Make sure to obey correct user
precautions and safety protocols. This includes, but is not limited to, spill and leak controls, proper
ventilation, no unattended use, and that the instrument is never left unattended while power is
applied.
C A U T I O N
 
Chemical exposure hazard. Dispose of chemicals and wastes in accordance with local, regional and
national regulations.
N O T I C E
 
Do not mix new reagent with old reagent.
Reagents and solutions are supplied by the user. Use only reagents supplied by a certified company
or use manufacturer dedicated reagents. As an alternative, reagents can be prepared by the user.
Follow the instructions in the Method & Reagent Sheet for the applicable model found on the
manufacturer's website.
1. Discard the old reagents from the bottles. If necessary, rinse the bottles with deionized water.
2. Fill the bottles with new reagents. Make sure that the reagent tube touches the bottom of the
bottle. Make sure that the tube is not twisted and does not have a blockage.
3. Push the main menu icon, then select Devices.
4. Select EZ3000sc.
English   51

### UM PDF p52

5. Scroll down to the bottom of the screen, then select Device menu.
6. Select Maintenance > Replacement > Chemicals.
7. Select an option:
Option
Description
All chemicals
Sets all of the counters to the applicable container volume after all of the reagents
and solutions are replaced.
Reagent 1 (red)
Sets the counter to the applicable container volume after Reagent 1 is replaced.
Reference 1
Sets the counter to the applicable container volume after the Reference Solution
1 is replaced.
Reference 2
Sets the counter to the applicable container volume after the Reference Solution
2 is replaced.
Cleaning solution
Sets the counter to the applicable container volume after the Cleaning Solution is
replaced.
Standard
Sets the counter to the applicable container volume after the Standard Solution is
replaced.
Container volumes
Sets the volume of reagent that is in each bottle.
Reset lifetime counter
Sets the lifetime counter to 14, 28 (default), 56 or 84 days.
8. Select All chemicals or the one solution to be replaced.
9. Complete the steps on the screen.
When the procedure is complete, the analyzer will prime the reagents.
8.5 Clean the analyzer components
Start a cleaning cycle to clean the analyzer components. Refer to Start a cleaning cycle on page 47.
If the cleaning cycle does not remove all of the dirt that is in the analyzer components or remove
blockages from the tubing, do a manual cleaning as follows:
1. Use a syringe filled with deionized water to flush the tubing and pumps to remove blockages.
Refer to Figure 24 on page 33.
Replace the tubing if a blockage in the tubing cannot be removed.
Note: If blockages in the micropumps cannot be removed, examine the micropump duckbills. Replace the
micropump duckbills if necessary. Refer to Replace the micropump duckbills on page 54.
2. Remove the heating block cover, then remove the electrode from the flow cell. Examine the flow
cell for particles. Refer to Figure 28.
3. Remove the stirrer.
4. Clean the stirrer with water and a lint-free cloth. Replace the stirrer if the stirrer has damage.
5. Use a lint-free cloth and water to clean the flow cell. Make sure to remove all of the particles. If
necessary, use a mild acid to clean the flow cell.
52   English

### UM PDF p53

Figure 28  Remove the heating block cover
1   Electrode
2   Flow cell
3   Stir bar
8.6 Clean the drain tubing
Make sure that the external drain tube does not have a blockage. Clean if necessary.
8.7 Replace the tubing
At 90-days intervals, replace the tubing for sample, Reference 1, Reference 2 and cleaning solution.
Replace the tubing for the sample drain and if applicable the rinse tubing. Refer to the steps that
follow and the illustrated steps.
Items to collect: Tubing set
1. Push the main menu icon, then select Devices.
2. Select EZ3000sc.
3. Scroll down to the bottom of the screen, then select Device menu.
4. Select Maintenance > Start maintenance mode.
5. Select Maintenance > Replacement > Tubings.
6. Complete the steps on the screen to replace all of the tubing.
The counter is automatically set to 90 days. Then the analyzer pre-pumps and measurements
start.
English   53

### UM PDF p54

8.8 Replace the micropump duckbills
Micropumps are used to add the correct volume of the reagents in the flow cell. Each pulse of the
micropump adds about 50 µL of liquid.
54   English

### UM PDF p55

When the micropump duckbills are replaced, make sure that the duckbill valves stay in the same
position as before the replacement or the micropump will not operate correctly.
1. Push the main menu icon, then select Devices.
2. Select EZ3000sc.
3. Scroll down to the bottom of the screen, then select Device menu.
4. Select Maintenance > Start maintenance mode.
5. Select Maintenance > Replacement > Duckbills. Select an option:
Option
Description
All reagents micro pumps
Sets all of the counters to zero after all of the duckbills are replaced.
Reagent 1 micro pump (red)
Sets the counter to zero after the Reagent Pump 1 is replaced.
6. Complete the steps on the screen.
7. Set the analyzer to off:
• to uninstall the micro pumps.
• to replace the duckbills.
• to install the micro pumps again.
• to connect all of the tubing to the reagents.
Refer to the illustrated steps that follow.
Note: The analyzer door can only be opened when the power is set to off.
8. Set the analyzer to on again.
9. Select Device menu and push OK to continue.
The counter is set to 1 year. Then, the analyzer primes the micro pumps.
English   55

### UM PDF p56

8.9 Replace the chloride or fluoride electrode
At 1-year intervals, replace the chloride or fluoride electrode.
1. Push the main menu icon, then select Devices.
2. Select EZ3000sc.
3. Scroll down to the bottom of the screen, then select Device menu.
4. Select Maintenance > Start maintenance mode.
5. Select Maintenance > Replacement > Electrode.
6. Complete the steps shown on the display. Refer to Figure 29.
The counter is set to 6 months.
7. Do a calibration. Refer to Do a calibration on page 46.
56   English

### UM PDF p57

Figure 29  Replace the chloride or fluoride electrode
English   57

### UM PDF p58

8.10 Replace the fuses
D A N G E R
 
Electrocution hazard. Remove power from the instrument before this procedure is started.
D A N G E R
 
Fire hazard. Use the same type and current rating to replace fuses.
Use only fuses that have the same specifications as the fuses supplied with the unit. An incorrect
fuse can cause injury and damage. Find the cause of a blown fuse before the fuse is replaced. The
analyzer has the fuses that follow:
• F3: Fuse for the power supply for the SC4500 Controller, 1 A T
• F4: Fuse for the power supply for the actor boards, 3.15 A T
Note: The F5 fuse is not used.
Refer to the illustrated steps that follow to replace a fuse.
58   English

### UM PDF p59

8.11 Shut down the analyzer
Do the steps that follow to prepare the analyzer to be stopped for a short or extended period of time:
1. Push the main menu icon, then select Devices.
2. Select EZ3000sc.
3. Scroll down to the bottom of the screen, then select Device menu.
4. Select Maintenance > Decommission analyzer.
5. Select an option.
• Shut down —Shut down the instrument for one to three days. All of the tubes are flushed with
deionized water.
• Extended shut down —Shut down the analyzer for more than three days. All of the tubes are
flushed with deionized water and then dried with air.
6. Complete the steps on the screen.
7. Prepare the chloride or fluoride electrode for storage as follows:
a. Remove the chloride or fluoride electrode from the analyzer.
b. Rinse the electrode with water, then dry the electrode with a paper cloth.
c. Put the electrode in the original box with the black cap installed.
English   59

### UM PDF p60

Section 9 Troubleshooting
9.1 Diagnostics
The Diagnostics menu shows the current information about the instrument. Refer to Table 9.
To access the diagnostic and test menu, select Devices > EZ3000sc > Diagnostics.
Table 9  Diagnostics menu
Option
Description
Device Information
Shows the system information for the analyzer. Shows the device name, measurement
range, serial number, part number, firmware, device driver, script and configuration file.
Signals
Shows all of the functional conditions of the analyzer.
Counters
Shows the number of days when the maintenance tasks are due.
Note: The counters are reset when the menu-guided maintenance is done.
Historical data
The analyzer records the data for the last 20 measurements for each category, which
includes the channel, date and time. Refer to Show the historical data on page 45.
9.2 Warning list
If a warning occurs, select the yellow measurement screen or the small yellow arrow on the
SC4500 Controller, or go to the main menu and select Notifications > Warnings.
A list of possible warnings is shown in EZ3000sc.
Table 10  Warning list
Warning
Possible cause
Solution
Examine sensor 1.
The standard deviation during
measurement of mV1 and mV2 is
too high (higher than 0.5 mV).
Normal values are below 0.1 mV.
•
Examine the electrode operation and
installation.
•
Look for air bubbles on the electrode.
•
Identify if the buffer was correctly added.
•
Examine the electronics.
Reagent level is low.
The reagent levels are below the
warning level.
Replace the reagents. Refer to Prepare and
replace the reagents on page 51.
To make inactive, set the container volume to 0.
Validation value is out of
range!
The measured validation values
are above or below the specified
limits.
Make sure that the tubing is correctly installed.
Refer to Plumb the analyzer for the component
test on page 22. Examine the analyzer operation
(e.g., is the reference solution added to the flow
cell). Make sure that the analyzer is calibrated.
mV values are out of
range.
The mV value is not within the
limits.
•
Examine the electrode.
•
Examine the standard solutions.
•
Identify if there was sample during the
analysis.
60   English

### UM PDF p61

Table 10  Warning list (continued)
Warning
Possible cause
Solution
Measurement channel
1 out of range
The last measurement of Channel
x is out of range.
Configure the measurement range. Refer to 
Configure the analyzer settings on page 37.
Measurement channel
2 out of range
Measurement channel
3 out of range
Measurement channel
4 out of range
Measurement channel
5 out of range
Measurement channel
6 out of range
Measurement channel
7 out of range
Measurement channel
8 out of range
Electrode temperature is
too high
The temperature of the electrode
heating block is too high.
Examine the heater connections. Examine the
temperature sensor and electrical connections.
Identify if the ambient temperature is within the
operating temperature limits. Refer to 
Specifications on page 4.
9.3 Error list
If an error occurs, select the red measurement screen on the SC4500 Controller or the small red
arrow, or go to the main menu and select Notifications > Errors.
A list of possible errors is shown in Table 11.
Table 11  Error list
Error
Possible cause
Solution
I/O communication has
failed!
There is no connection to the
remote IO components.
Make sure that the I/O components are
energized. Reboot the power.
Examine the connection line.
Temperature sensor
1 connection has failed!
The temperature sensor is not
connected correctly.
Make sure that the wires of the temperature
sensor are connected.
Reagent replacement is
overdue!
The reagent levels are below the
lower limit.
Replace the reagents. Refer to Prepare and
replace the reagents on page 51.
Parameter 1 calibration
has failed!
The slope is out of range and/or
the REF1 and REF2 solutions are
out of range.
If a calibration failure occurs, the
former calibration configurations
are kept.
Make sure that the tubing is correctly installed.
Refer to Plumb the solutions and sample
on page 35. Examine the analyzer operation (e.g.,
is the reference solution added to the flow cell).
Make sure that the REF1 and REF2 solutions are
for the correct range and correctly prepared.
Validation value is out of
range!
The measured validation values
above or below the specified
limits.
Make sure that the tubing is correctly installed.
Refer to Plumb the solutions and sample
on page 35. Examine the analyzer operation (e.g.,
is the reference solution added to the flow cell).
Make sure that the analyzer is calibrated.
Electrode temperature
is too low
The temperature of the electrode
heating block is too low.
Examine the heater connections. Examine the
temperature sensor and electrical connections.
English   61

### UM PDF p62

9.4 Prognosys messages
Table 12  Prognosys messages
Message
Possible cause
Solution
Tubing replacement
The days until the next tubing
replacement is due.
Replace the tubing. Refer to Replace the
tubing on page 53.
Micropump replacement
The days until the next duckbill
replacement is due.
Replace the duckbills. Refer to Replace the
micropump duckbills on page 54.
Chemicals replacement
The days until the next chemical
replacement is due.
Replace the chemicals. Refer to Prepare and
replace the reagents on page 51.
Electrode replacement
The days until the next electrode
replacement is due.
Replace the electrode. Refer to Replace the
chloride or fluoride electrode on page 56.
Instrument error
An instrument error occurred.
Refer to Error list on page 61.
Measurement system
error
A measurement system error
occurred.
Measurement error
A measurement error occurred.
Instrument warning
An instrument warning occurred.
Refer to Warning list on page 60.
Measurements within
limits
A warning has occurred for a
measurement limit.
Questionable
measurement
The last measurement was done in a
questionable environment.
When the environment is within the
specifications, the warning will be erased with
the subsequent measurement.
Section 10 Replacement parts
W A R N I N G
 
Personal injury hazard. Use of non-approved parts may cause personal injury, damage to the
instrument or equipment malfunction. The replacement parts in this section are approved by the
manufacturer.
Note: Product and Article numbers may vary for some selling regions. Contact the appropriate distributor or refer to
the company website for contact information.
Table 13  EZ3000sc
Description
Quantity
Item no.
Fluoride electrode
1 
APPAF0001802 
Chloride electrode
1 
APPAF0001805 
Tubing, 1/8-inch OD with one screw (UNF ¼–28)
2300 mm
APPAZ0015409 
EPDM duckbill for micropump, 50 µL, 2 pieces
1 
APPAA0020290 
Micropump, 50 µL PTFE-PEEK/EPDM, 24 VDC, manifold
1 
APPAA0020210 
Ceramic glass fuse, 1 A T, H250V, UL
1 
APPAL0010200 
Ceramic glass fuse, 3.15 A T, H250V, UL
1 
APPAL0010352 
Pump head, size 14 
1 
APPAB0011101 
Tubing set, Tygon, EZ3000sc
2 pieces
APPAZ0001914 
Tubing set, EZ3000sc, 1-year operation
1 
APPAZ0002430 
Tubing, 1/8-inch OD, white (UNF ¼–28)
1500 mm
APLZ0015408 
62   English

### UM PDF p63

Table 13  EZ3000sc (continued)
Description
Quantity
Item no.
Pinch valve, NC, 24 VDC, ID 1.57 mm, OD 3.2 mm
1 
APPAA0010115 
Magnetic stirrer bar, 15 x 6.0 mm
1 
APPAC0010001 
English   63

---

## 5. 型号技术数据表原文（EZ3000_Series_Chloride_Analysers_DOC0535235186.pdf，PDF p1–p4 逐页照录）

### DS PDF p1

EZ3005sc Online ISE 
Chloride Analysis 
for Clean Water
Applications
• Drinking Water
• Surface Water
The Challenge of Consistent Chloride Monitoring
Accurate chloride monitoring in municipal and industrial water is often affected by fouling, drift, and 
temperature variability, increasing compliance risk and operator workload. The EZ3005sc Chloride 
Analyser uses discontinuous ISE analysis with temperature controlled measurement to deliver stable, 
precise results. Automated operation minimises reagent consumption and maintenance, helping 
operators maintain reliable chloride data, reduce downtime, and ensure confident process control and 
regulatory compliance.
Reliable, Stable Measurements
Avoid downtime from unreliable ISE data caused by 
temperature fluctuations. The EZ3005sc stabilises both 
sample and electrode using a temperature controlled flow 
cell, eliminating measurement errors and delivering precise, 
repeatable chloride results operators can trust.
Lower Maintenance Effort
Minimise downtime and service costs with the EZ3005sc. 
Automated 2 point calibration, reagent alerts, a rugged ISE 
electrode, and minimal moving parts extend maintenance 
intervals; so operators spend less time servicing instruments 
and more time on plant operations. 
Reduced Operating Cost  
The EZ3005sc helps optimise operating costs by reducing 
chemical consumption and service visits. Multi stream 
capability monitors up to eight sample lines, lowering cost 
per sampling point and extending equipment life.
Designed for easy integration into 
existing control systems
With a wide range of analogue and digital outputs, this 
analyser aligns with plant specific requirements, ensuring 
compatibility with existing infrastructure and immediate 
access to real time measurement data.

### DS PDF p2

2
	
EZ3005sc Online ISE Chloride Analysis for Clean Water
Technical Data*
Model
EZ3005sc
Parameter
Chloride
Measuring range
2 - 100 mg/L Clˉ
5 - 250 mg/L Clˉ
10 - 500 mg/L Clˉ
20 - 1000 mg/L Clˉ
Detection limit
2 - 100 mg/L Clˉ: 2 mg/L
5 - 250 mg/L Clˉ: 5 mg/L
10 - 500 mg/L Clˉ: 10 mg/L
20 - 1000 mg/L Clˉ: 20 mg/L
Precision
Better than 2% full scale range for standard test solutions
Measurement 
method
Discontinuous, direct measurement by combined Ion-Selective Electrode
Cycle time
Default: 5 minutes
Continuous: 5 minutes
Sample temperature
10 - 30 °C
Sample quality
Maximum particle size 100 µm, < 0.1 g/L; Turbidity < 50 NTU
Interferences
Bromide [(Br)-], sulphide [(S)²-], iodide [(I)-], cyanide [(CN)-] ions may interfere. Mercury [(Hg)+] must be 
absent. Ammonia [NH3] and thiosulphate [(S2O3)²-] may interfere. Fats, oil, proteins, surfactants and tar.
Reagent 
requirements
Keep between 10 - 30 °C
Demineralised water
Does not apply
Automatic cleaning
Yes; Frequency freely programmable: 6 hours, 12 hours, daily, weekly
Calibration
Automatic; 2-point; Frequency freely programmable: 6 hours, 12 hours, daily, weekly. Note: 
manufacturer recommends that a calibration is done when the reagents are replaced
Validation
Automatic; Frequency freely programmable: 6 hours, 12 hours, daily, weekly
Ambient temperature
10 - 30 °C ± 4 °C deviation at 5 - 95% relative humidity (non-condensing)
Sample pressure
By external overflow vessel (open to atmospheric pressure)
Flow rate
100 - 300 mL/min
Power
100 - 240 VAC, 50/60 Hz
Max. power consumption: 120 VA
Instrument air
Dry and oil free according to ISA-S7.0.01-1996 quality standard for instrument air. Used to flush the 
instrument in corrosive environement. Min. 0.2 bar - Max. 0.5 bar
Drain
Atmospheric pressure, vented, min. Ø 32 mm
Earth connection
Earth connection Dry and clean earth pole with low impedance (< 1 Ohm) 
using an earth cable of > 2.5 mm²
Analogue outputs
Active 0 - 20 mA (or 4 - 20 mA) max. 500 Ohm load, standard 4, optional: 8
Digital outputs
Relays: 5 contacts, not user configurable: Malfuntion, maintenance, analysis ready, sample ready, 
sample ready (EZ9150)
Ethernet Connections: Optional: Claros Ethernet connection and Modbus TCP/IP Ethernet connector; 
LAN version; 10/100 Mbps or Profinet or Ethernet IP
RS485 communication: Profibus DP or Modbus RTU
Protection class
IP44
Material
Hinged part: Thermoform ABS, Door: PMMA
Wall section: Galvanised steel, powder coated
Dimensions 
(H x W x D)
688 mm x 460 mm x 340 mm
Weight
Max. 35 kg
Certifications
CE, ETL certified to UL and CSA safety standards, UKCA
*Subject to change without notice.

### DS PDF p3

3
	
EZ3005sc Online ISE Chloride Analysis for Clean Water
Dimensions
Enable the Benefits of Smart Monitoring
Hach Service Protects Your Investment
This instrument connects to Claros, Hach’s innovative Water 
Intelligence System. Claros allows you to seamlessly connect 
and manage instruments, data, and process – anywhere, 
anytime. The result is greater confidence in your data and 
improved efficiencies in your operations. To unlock the full 
potential of Claros, insist on Claros Enabled instruments.
With Hach Service, you have a global partner who understands 
your needs and cares about delivering timely, high-quality 
service you can trust. Our Service Team brings unique expertise 
to help you maximise instrument uptime, ensure data integrity, 
maintain operational stability, and reduce compliance risk.

### DS PDF p4

4
	
EZ3005sc Online ISE Chloride Analysis for Clean Water
Order Information
EZ3005.98
X
X
X
X
X
Measurement range
2 - 100 mg/L Cl-
5 - 250 mg/L Cl-
10 - 500 mg/L Cl-
20 - 1000 mg/L Cl-
0
Power supply
100 - 240 VAC, 50/60 Hz
0
Number of sample streams
1 stream
1
Outputs
4x mA
8x mA
4x mA + Modbus RTU
8x mA + Modbus RTU
4x mA + Modbus TCP/IP
8x mA + Modbus TCP/IP
4x mA + Profinet
8x mA + Profinet
4x mA + Profibus DP
8x mA + Profibus DP
4x mA + Ethernet/IP
8x mA + Ethernet/IP
4
8
D
E
I
J
N
O
S
T
X
Y
No adaption, “SC4500” version
0T
Accessories
APPAZ0080002 - Moduplex, 2 streams, Pinch Valve, 1/8" OD
APPAZ0080004 - Moduplex, 4 streams, Pinch Valve, 1/8" OD
APPAZ0080008 - Moduplex, 8 streams, Pinch Valve, 1/8" OD
DOC053.52.35186.Mar26
www.hach.com
