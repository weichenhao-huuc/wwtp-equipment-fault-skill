# EBARA DL W/C 潜水排污泵使用与维护说明书摘录（英文官方译文原文 + 项目中文翻译）

- 文档：`DL-DLW-C-DML-DMLV-DS-DVS instruction manual`（封面标题：`ELETTROPOMPE SOMMERGIBILI DL, DL W/C, DML, DMLV, DS, DVS`；英文页眉 `OPERATING AND MAINTENANCE MANUAL`）
- 编制 / 发布：EBARA Pumps Europe S.p.A.；8.3 检修/搬运涉及制造厂 `EBARA DENSAN (KUNSHAN)`（DL、DL W/C、DS、DVS 生产厂，见第 8 页 3.1）
- 文档号 / 版本：PDF 末页（第 144 页）`Cod. 442170135 Rev. D - 02.2018`；PDF 元数据 creationDate `2018-01-26`、modDate `2018-02-19`
- 页数：PDF **144 页**（多语言章节 + 接线/安装图 + CE 声明 + 封底；英文正文在 PDF 第 8–13 页，故障表在 PDF 第 12 页；意大利语原文在 PDF 第 2–7 页，故障表在 PDF 第 6 页）
- 语言：多语言（封面列 IT/EN/FR/DE/ES/SV/DA/NL/ET/LV/LT/PT/GR/BG/RO/HU/SL/PL/CS/RU/SK/TR 共 22 种，另有 PDF 第 134–138 页阿拉伯语）；封面第 1 页标意大利语为 `ISTRUZIONI ORIGINALI`，英语为 `TRANSLATION FROM ORIGINAL INSTRUCTIONS`
- 原文链接：https://www.ebaraeurope.com/wp-content/plugins/woocommerce-onpage/storage/cache/daa7a47e791500a126eb0cf3f08ae0ba6ebca7be.pdf/Manuale%20istruzioni%20DL-DLW-C-DML-DMLV-DS-DVS.pdf
- 来源性质：**EBARA Pumps Europe 官网 DL W/C 产品页 `Technical documentation` 的官方直链 IOM**（`DL-DLW-C-DML-DMLV-DS-DVS instruction manual`），官方完整说明书，满足主源条件。本地副本：`C:\Users\31315\AppData\Local\Temp\ebara_dlwc\manuale.pdf`（26,136,349 字节）。
- 摘录日期：2026-12-25
- 说明：本文件只摘录项目会引用的条文和表，非全文。原文原版为意大利语，英语为同一 PDF 的官方译文；本摘录用 `quote` 取 **PDF 英文官方译文的逐字原文**（仅合并换行、不改词），中文为项目翻译，不是 EBARA 官方中文版。意大利语原文用于核对（PDF 第 6 页故障表与第 12 页英文表逐组一致）。
- 覆盖边界：**只收 DL W/C（切割型，65DLW/C、80DLW/C、100DLW/C、100DLB W/C 等）**。本手册同时覆盖 DL（非切割）、DML、DMLV、DS、DVS；这些系列的专有内容、型号和故障行不得当作 DL W/C 事实。不得并入 `ebara-dkeu-dkexu`（DKEU/DKEXU 北美非切割）、`ebara-drs`（DRS Grinder）或同手册的 DL、DML、DMLV、DS、DVS。

## 1. 产品判定、范围与型号

- 6.1 名称/型号（PDF 第 9 页）：`Name` `SUBMERSIBLE MOTOR-DRIVEN PUMPS`；`Model (see Nameplate)` 下列 `DML-DMLV`、`DL-DL/WC`、`DS`、`DVS`。
- **切割型判定**：IOM 正文没有描述叶轮/切割结构，6.1 只列型号，6.2 只写可输送 `dirty or sewage water with solids in suspension`。厂商 DL W/C 官方产品页写：`Cast iron submersible pump with open single-channel impeller with cutting action (cutter) and semi-open anti-clogging impeller`；官方 50 Hz 样本（2020）写 `Version with cutter (DL W/C)`、`Impeller open single-channel with cutting action`、`Semi-open anti-clogging impeller`、`Only available in three-phase version`。**结论：按厂商产品页/样本，DL W/C 是带切割（cutter）开式单流道叶轮的潜水排污泵，归 `submersible-cutting-pump`；该结构描述来自产品页/样本，不是本 IOM 条文。**
- **型号与范围**：
  - 本 IOM 无完整型号代码表；3.2 写 `See nameplate (Paragraph 14.1)`，电气数据 `See Nameplate`；不得编造完整型号代码/逐型号功率表。
  - EBARA Europe 官方产品页列 DL W/C 型号示例：`65DLW/C`（最大固体 35 mm、纤维 195 mm）、`80DLW/C`（50 mm、240 mm）、`100DLW/C`（纤维 300 mm）、`100DLB W/C`（60 mm）；功率 `up to 45 kW`、流量 `up to 150 m³/h`、扬程 `up to 20.2 m`、`4` 极、`3~380-415±10% (1.5÷7.5 kW)`、`Max. immersion 7 m with 10 m cable`。官方样本（2020，PDF 第 17 页）型号栏列 `80-100DLC/DLB`、`100DLB W/C 5,5-7,5`、`DL W/C (with cutter)`，曲线标 `65DLC...`、`80DLC...`、`100DLC...`、`100DLB...`；样本曲线代码与产品页 `65DLW/C` 等写法不完全一致，只作范围旁证，不作 IOM 型号代码。
  - IOM 14.4.2 油量表的 `DL / DL W/C` 分档覆盖 `1.5`、`2.2÷3.7`、`5.5÷7.5`、`11`、`15÷22`、`30`、`37÷45 kW`，可证明本手册覆盖 DL W/C 的功率段为 1.5–45 kW；但手册未把每一功率档对应到具体型号代码。
  - IOM 7.1 的 `DL, DL W/C` 表把 DL 与 DL W/C 合并列出，含 Ø65、Ø80、Ø100(80)、Ø100、Ø150 (up 22 kW)、Ø200 (up 22 kW)、Ø250 (up 22 kW)、Ø300 (up 22 kW)、all >22 kW；其中 Ø150–Ø300 行无 W/C 专门标注，厂商 DL W/C 产品页只列 65/80/100（65DLW/C、80DLW/C、100DLW/C、100DLB W/C），2020 样本 DL W/C 部分也只写 65/80/100 的固体/纤维值。**B 条目只能按产品页明确列出的 65/80/100 DL W/C 固体与纤维值写，不得把 Ø150–Ø300 行自动归给 DL W/C（疑点报主审）。**

## 2. 材质（非 IOM，来自厂商产品页与 2020 样本，供条目边界参考）

- 本 IOM **没有材质章节/材质表**；不得把下列产品页文字写成 IOM quote。
- EBARA Europe DL W/C 产品页：
  - `Pump body`：`Cast iron`
  - `Impeller`：`Cast iron`
  - `Shaft`：`Stainless steel AISI 403 (EN 1.4006)`
  - `Mechanical seal`：`Impeller side: Silicon carbide/Silicon carbide/NBR`；`Motor side: Carbon/Ceramic/NBR`
- 官方 50 Hz 样本（PDF 第 17 页）：`Pump body, impeller, cast iron elbow (curve). Shaft in AISI 403.`；机械密封 `SiC/SiC/NBR (impeller side)`、`Carbon/Ceramic/NBR (motor side)`；`Version with cutter (DL W/C).`
- **未给出切割头/切割副的具体材质和硬度**；不得套用 Wilo S03/S04（AISI 440B+Co 等）、Flygt 3153（Hard-Iron）或 KSB Amarex N S 材质。

## 3. 技术数据与运行限值（IOM 第 7、10、11、14 章）

### 3.1 输送介质（7.1，PDF 第 9 页）

- `PH`：`5 ÷ 9`
- `Maximum liquid temperature`：`0 ÷ 40°C`（表下注 `(without float)`）；非浸没/带浮球时无更高温度数据。
- `Free chloride concentration`：`≤ 10 mg/l`
- `Chloride ion concentration`：`≤ 200 mg/l`
- 6.3 不适用：`pump liquids other than water`、`pump water containing acids or alkalis, and corrosive liquids in general`、`pump seawater`、`pump flammable liquids and hazardous liquids in general`、`enter into contact with food products` 等。
- **未给出密度上限、含固率（质量/体积百分比）、逐型号功率/电压/流量/扬程表**；7.2 电气数据只写 `See Nameplate`。不得从其他品牌推算。

### 3.2 固体/纤维通过能力（7.1，PDF 第 9 页，DL、DL W/C 共用表）

| 排出口/型号 | 最大固体 [mm] | 最大纤维 [mm] | 最大浸没 [m] |
| --- | --- | --- | --- |
| Ø65 | 35 | 195 | 7 |
| Ø80、Ø100(80) | 50 | 240 | 7 |
| Ø100 | 60 | 300 | 7 |
| Ø150 (up 22 kW) | 70 | 400 | 7 |
| Ø200 (up 22 kW) | 76 | 500 | 7 |
| Ø250 (up 22 kW) | 82 | 550 | 7 |
| Ø300 (up 22 kW) | 90 | 600 | 7 |
| all >22 kW | 76 | 500 | 7 |

- 该表原文标题为 `DL, DL W/C`，未分列；产品页对 DL W/C 只明确 `35 mm (65DLW/C)`、`50 mm (80DLW/C)`、`60 mm (100DLB W/C)`，纤维 `195 mm (65DLW/C)`、`240 mm (80DLW/C)`、`300 mm (100DLW/C)`。**Ø150–Ø300 与 all >22 kW 行是否适用于 DL W/C，手册没有区分，按 DL 非切割可能项处理，不写入 DL W/C 的 B 事实（除非主审另核 Databook）。**

### 3.3 电机与保护（7.2，PDF 第 10 页）

- `Motors on these pumps cannot be controlled by an inverter.`（**不能由变频器驱动**；与 Wilo S03/S04、KSB KRT 允许变频不同）。
- `Frequency and voltage fluctuations are admitted for which the sum of the relevant absolute value, with a maximum ±10% for voltage and ±1% for frequency, is equal to 10,`
- `Electrical data`：`See Nameplate`
- `Overheating protection`：DL, DL W/C 为 `Motor protection`（`≤7.5 kW`）、`Heat probe`（`>7.5 kW`）；DML(V) 为 `≤2.2 kW` / `>2.2 kW`；DS、DVS 为 All / 无热探头。
- `Nr. starts per hour`：DL, DL W/C `≤ 7.5 kW` 为 `10`、`>7.5 kW` 为 `6`（DML(V) 为 `10` / `7`；DS、DVS 为 `10` / `—`）。
- `Voltage tolerance`：DL, DL W/C 全功率 `±10%`（DML(V) ≤2.2 kW 无、>2.2 kW `-10+6%`；DS、DVS ±10%）。
- 第 11 章（PDF 第 11 页）：`Pumps are protected against overheating by motor protection or overload protection (see paragraph 7.2).`；`Motor protection: automatically trips when a certain temperature is reached in the motor;`；`Overload protection: this is connected to the control panel and should be accompanied by an ampere meter or magnetic relay. It has the following features:` `i) contacts: 230 V, 13 A (max);` `ii) type: normally closed;` `iii) cable: 2 chloroprene cable with non-polarised 1 mm2 section.`
- **术语不一致**：7.2 对 >7.5 kW 写 `Heat probe`，第 11 章写 `overload protection` / 意大利语 `Protettore termico`；手册未给传感器型式（PTC/双金属）、动作温度具体数值、复位方式或端子号。仅 5.3 写：`The residual risk exists in models with thermal motor protection, that once the trip has activated, the pump may restart without notice once the motor has cooled to within the required operating temperature limits.`（**带电机热保护的型号在冷却后可能无预告自动重启**）。
- 绝缘：第 8.3（PDF 第 10 页）`Using a mega ohm meter, measure the insulation resistance between the earth wire and the phases with the motor and` …… `cable (excluding the electrical power connection section) submerged in water. If insulation resistance in the respective sections is under 20MΩ, have the pump checked.`（原文句子跨左/右栏，上引两段均逐字原文）；第 11 章（PDF 第 11 页）`If the insulation resistance decreases to 1MΩ or less, cut immediately OFF the power switch, and request the inspection and repair of the pump to the supplier or EBARA CORP.`（预检 <20 MΩ 应检查；运行降至 ≤1 MΩ 立即断电报修；手册未写测试电压，不写 1000 V/500 V）。
- 泄漏/湿度/浮球：**无油室进水传感器、无泄漏电极、无 PTC/热敏电阻阈值**；只有可选浮球开关（见 8.3 与产品页 FAQ）。第 11 章维护表列 `Mechanical seal` `Water in the oil`，但没有油中含水报警阈值。
- 手册未给绝缘等级、防护等级、额定电压/频率/极数（均 `See Nameplate`）；产品页给 `Insulation class F`、`Protection degree IP68`、4 极、3~380-415±10%（1.5–7.5 kW）。不得把产品页数据写成 IOM quote。

### 3.4 安装、干转与运行边界（8、10 章）

- 8.3（PDF 第 10 页）：`the pump should run in a vertical position resting on a solid point;`；`the pump should be positioned in a point in the tank least subject to turbulence;`；`pipes should be supported and aligned so that they do not strain the pump and do not suffer the effects of any liquid flow in the tank;`；`prevent air pockets from forming in pipes;`；`we recommend you mount a check and gate valve on the delivery pipe in that order;`；`do not use too many bends (goosenecks) and valves in the system;`；`manual type pumps do not include an automatic level control system using built-in floats. To prevent dry operation, install an automatic triggering system as shown in Fig. 14.2.1 - page 140.`；`We suggest you start the pump when the water level exceeds the motor cover (H2 Fig. 14.2.1 - page 140) and stop it when it reaches the motor flange (H1 Fig. 14.2.1 - page 140);`；`a pump with a lowering device must be installed as described in the manual.`
- 7.1 警告：`WARNING! The motor-driven pumps must never be made to work without liquid.`
- 10（PDF 第 11 页）：`Avoid using the pump with delivery fully open.`；`Avoid operating the pump without water.`；`Do not use the pump if people or animals are in contact with water.`；`Limit hourly starts to that indicated in Chapter 7.2.`；`WARNING! Do not use the pump for more than 10 minutes if the water level is near the minimum operating level (H1 - Fig. 14.2.1 - page 140) to avoid overheating the motor.`
- 安装方式：IOM 只给立式安装、导杆/下放装置（`lowering device`，按其自身手册）和外部自动液位控制；**无干式安装/卧式安装步骤**。厂商产品页/样本写 `fixed and mobile installations`，可作安装型式说明，但不是干井安装依据。

### 3.5 维护与油室（11、14.4）

- 维护周期（第 11 章表）：`Mechanical seal`：`Once a year or after 6,000 operating hours, whichever comes first`、`Water in the oil`；`Flange gaskets`：`Whenever dismantled`；`Seal washer`：`Whenever oil is changed.`；`O-rings`：`Whenever dismantled`；`Bearings`：`Every 6,000 hours`；`Lubricant oil`：`Once every 6 months`；`The pump should be overhauled every 2-5 years according to use.`
- 油品：`Top up and change oil (type ISO VG32; CAS 8042-47-5) through the hole on the side of the motor placing the pump horizontally (see Fig. 14.4.1 - page 141).`；`WARNING! Do not mix the oil type ISO VG32 and type CAS 8042-47-5 when top up or change.`
- 油量（14.4.2，PDF 第 141 页，DL / DL W/C 共用表，原文按 `[kW]` / `[ml]`）：

| 功率档 [kW] | 油量 [ml] |
| --- | --- |
| 1.5 | 920 |
| 2.2÷3.7 | 1380 |
| 5.5÷7.5 | 2500 |
| 11 | 3500 |
| 15÷22 | 6200 |
| 30 (150/200DL) | 7300 |
| 30 (250/300DL) | 6900 |
| 37÷45 (150/200DL) | 8900 |
| 37÷45 (250/300DL) | 9000 |

- 注：30 kW 与 37÷45 kW 行括号写 `150/200DL`、`250/300DL`，未写 W/C；B 条目如引用油量应按实际铭牌功率档，不把 150–300DL 括号行当作 W/C 专属。

## 4. 防爆与合规（15、第 142 页）

- 手册无 ATEX/IECEx/Ex 标识、无防爆型式或温度组别；6.3 写 `pump flammable liquids and hazardous liquids in general` 不适用，未出现“可用于爆炸危险区”表述。
- 第 142 页 CE 声明：`SERIES PRODUCT: DL, DL W/C, DS, DVS, DML, DMLV.`；符合 `Direttiva Macchine 2006/42/CE`、`Direttiva Compatibilità Elettromagnetica 2014/30/UE` 及 EN 60204-1、EN 809 等；**无 ATEX 指令 2014/34/EU**。B 条目不要写防爆认证/Ex 等级。

## 5. 第 12 章故障表逐行清单（PDF 第 12 页英文 / 第 6 页意大利原文）

- 标题：`12. TROUBLESHOOTING`；表头：`PROBLEM` / `CAUSE` / `ACTION`；引言：`If you encounter a fault that is not contemplated in the following table, contact the nearest authorized dealer.`
- **全表 6 组、43 条 CAUSE 行**；无系列列，无“W/C 专属”标注，属 DL / DL W/C / DML / DMLV / DS / DVS 共用表。原表没有印刷行号；本摘录用稳定 `cause_key = 12-r1`–`12-r43`（按 PDF 第 12 页从上到下连续编号）。
- 组名与条数：
  - 第 1 组：`The pump fails to start` / `The pump starts but immediately stops`（同一 PROBLEM 合并单元格，15 条，r1–r15）
  - 第 2 组：`The pump starts but stops after a short period of time`（2 条，r16–r17）
  - 第 3 组：`The overload protection tripped`（3 条，r18–r20）
  - 第 4 组：`Insufficient flow`（12 条，r21–r32）
  - 第 5 组：`Over current`（8 条，r33–r40）
  - 第 6 组：`The pump vibrates emitting loud noise`（3 条，r41–r43）
- **DL W/C 适用性逐行判断**：表为全系列共用；逐行核对后，43 行均适用于 DL W/C，但：
  - `12-r1`、`12-r10` 的浮球/液位开关项**仅适用于配浮球开关的 DL W/C 变体**（产品页 FAQ：`If the pump is fitted with a float switch`；IOM 8.3 说明手动型不带内置浮球，需外置自动液位系统）。无浮球或外接液位控制型号不适用这两行。
  - `12-r5`、`12-r21`、`12-r37`、`12-r41` 涉及三相缺相/反转；DL W/C 在厂商产品页/样本中仅三相，适用。
  - 其余行（电气、热保护、干转、管路、阀门、叶轮/转子、轴承、机械密封、噪声等）为通用泵共性，均适用 DL W/C。
  - **本表没有切割机/切割头/切刀磨损/切刀卡阻/长纤维缠绕/Grinder 专属行**；不得从其他手册（Wilo S03/S04、Flygt 3153、KSB Amarex N S、DRS）加行或改写。

| cause_key | 组 | 组内序号 | 可能原因 CAUSE（英文原文 quote） | 项目中文翻译 | 排除方法 ACTION（英文原文 quote） | 对 DL W/C 适用性 |
| --- | --- | --- | --- | --- | --- | --- |
| 12-r1 | 1 | 1 | `An obstacle is preventing float movement` | 浮球运动受阻 | `Remove the obstacle` | 适用，限带浮球开关型号 |
| 12-r2 | 1 | 2 | `Power failure` | 电源断电 | `Request electrical company intervention` | 适用 |
| 12-r3 | 1 | 3 | `Large voltage fluctuation` | 电压波动大 | `Request electrical company intervention` | 适用 |
| 12-r4 | 1 | 4 | `Large voltage drop` | 电压降大 | `Request electrical company intervention` | 适用 |
| 12-r5 | 1 | 5 | `Loss of phase` | 缺相 | `Inspect connections and the circuit breaker` | 适用（三相） |
| 12-r6 | 1 | 6 | `Incorrect power circuit connection` | 动力回路接线错误 | `Inspect the power circuit` | 适用 |
| 12-r7 | 1 | 7 | `Incorrect control circuit connection` | 控制回路接线错误 | `Correct electrical connections` | 适用 |
| 12-r8 | 1 | 8 | `Burnt fuse` | 熔断器烧断 | `Replace with suitable fuse` | 适用 |
| 12-r9 | 1 | 9 | `Defective magnetic contact` | 磁力接触器故障 | `Replace with one in good working order` | 适用 |
| 12-r10 | 1 | 10 | `Float switch malfunction or defect, etc.` | 浮球开关故障或损坏等 | `Repair or replace the level switch, etc.` | 适用，限带浮球开关型号 |
| 12-r11 | 1 | 11 | `Protection switch triggered by earth fault` | 接地故障触发保护开关 | `Repair the section where current is dispersed` | 适用 |
| 12-r12 | 1 | 12 | `The pump has sucked in a foreign object` | 水泵吸入异物 | `Remove the foreign object` | 适用 |
| 12-r13 | 1 | 13 | `The motor has burnt out` | 电机烧毁 | `Repair or replace the motor` | 适用 |
| 12-r14 | 1 | 14 | `A motor bearing is broken` | 电机轴承损坏 | `Repair or replace the bearing` | 适用 |
| 12-r15 | 1 | 15 | `Mechanical seal is stuck` | 机械密封卡死 | `Repair or replace the mechanical seal` | 适用 |
| 12-r16 | 2 | 1 | `Dry operations for a prolonged period caused the motor protection to trip` | 长时间干转导致电机保护跳闸 | `Increase the water level` | 适用 |
| 12-r17 | 2 | 2 | `High liquid temperature caused the motor protection to trip` | 液体温度过高导致电机保护跳闸 | `Lower water temperature` | 适用 |
| 12-r18 | 3 | 1 | `High liquid temperature` | 液体温度过高 | `Lower water temperature` | 适用 |
| 12-r19 | 3 | 2 | `Prolonged dry operations` | 长时间干转 | `Increase the minimum water level` | 适用 |
| 12-r20 | 3 | 3 | `Over current` | 过电流 | `Refer to the section of over current` | 适用 |
| 12-r21 | 4 | 1 | `Opposite rotation` | 旋转方向相反 | `Reverse the two phases` | 适用（三相） |
| 12-r22 | 4 | 2 | `Gate valve broken` | 闸阀损坏 | `Repair or replace the gate valve` | 适用 |
| 12-r23 | 4 | 3 | `Large voltage drop` | 电压降大 | `Request electrical company intervention` | 适用 |
| 12-r24 | 4 | 4 | `Pump operations from 60 Hz to 50 Hz` | 水泵由 60 Hz 电网用于 50 Hz 工况 | `Check nameplate` | 适用 |
| 12-r25 | 4 | 5 | `High head` | 扬程过高 | `Review system layout` | 适用 |
| 12-r26 | 4 | 6 | `Significant leaks in the pipes` | 管路明显泄漏 | `Review system layout` | 适用 |
| 12-r27 | 4 | 7 | `Low water level that causes air to be sucked in` | 液位过低导致吸入空气 | `Increase the water level or lower the pump position` | 适用 |
| 12-r28 | 4 | 8 | `Liquid leaks from the delivery pipe` | 排出管泄漏液体 | `Inspect and repair the delivery pipe` | 适用 |
| 12-r29 | 4 | 9 | `Delivery pipe clogged` | 排出管堵塞 | `Remove the foreign object` | 适用 |
| 12-r30 | 4 | 10 | `Foreign object obstructing the suction port` | 异物堵塞吸水口 | `Remove the foreign object` | 适用 |
| 12-r31 | 4 | 11 | `A foreign object is clogging the pump` | 异物堵塞水泵 | `Remove the foreign object` | 适用 |
| 12-r32 | 4 | 12 | `Rotor damaged` | 转子/叶轮损坏 | `Replace the rotor` | 适用 |
| 12-r33 | 5 | 1 | `Large power voltage fluctuations` | 电源电压波动大 | `Request electrical company intervention` | 适用 |
| 12-r34 | 5 | 2 | `Large voltage drop` | 电压降大 | `Request electrical company intervention` | 适用 |
| 12-r35 | 5 | 3 | `Loss of phase` | 缺相 | `Inspect the power connections and circuit breaker` | 适用（三相） |
| 12-r36 | 5 | 4 | `Pump operations from 50 Hz to 60 Hz` | 水泵由 50 Hz 电网用于 60 Hz 工况 | `Check nameplate` | 适用 |
| 12-r37 | 5 | 5 | `Pump operations with opposite rotation direction` | 水泵反向旋转运行 | `Check rotation direction (see chapter 9)` | 适用（三相） |
| 12-r38 | 5 | 6 | `Excessive flow` | 流量过大 | `Reduce gate valve opening. If no gate valve is used, replace the pump with an adequate one` | 适用 |
| 12-r39 | 5 | 7 | `The pump sucked in a foreign object` | 水泵吸入异物 | `Remove the foreign object` | 适用 |
| 12-r40 | 5 | 8 | `The motor bearing is broken` | 电机轴承损坏 | `Repair or replace the bearing` | 适用 |
| 12-r41 | 6 | 1 | `Pump operations with opposite rotation direction` | 水泵反向旋转运行 | `Check rotation direction (see chapter 9)` | 适用（三相） |
| 12-r42 | 6 | 2 | `The pump sucked in a foreign object` | 水泵吸入异物 | `Remove the foreign object` | 适用 |
| 12-r43 | 6 | 3 | `Resonance on delivery pipes` | 排出管共振 | `Adjust the pipe` | 适用 |

- **逐行备注（非原文）**：
  - 第 1 组为一个 PROBLEM 单元格同时列 `The pump fails to start` 与 `The pump starts but immediately stops`，共用 15 条原因；B 条目名称应覆盖两种现象，不要把 15 条拆成两组。
  - `12-r2`、`12-r3`、`12-r4`、`12-r23`、`12-r33`、`12-r34` 原因/排除方法有重复或近似（电压波动/电压降），按组/行保留独立 `cause_key`，不合并。
  - `12-r4` 与 `12-r23`、`12-r34` 都是 `Large voltage drop`，分属第 1、4、5 组，保留三条。
  - `12-r21` 与 `12-r37`、`12-r41` 的反转、`12-r5` 与 `12-r35` 的缺相、`12-r12`/`12-r39`/`12-r42` 的吸入异物，均为不同组独立行，不合并。
  - `12-r20` 的排除方法 `Refer to the section of over current` 指向同表第 5 组 `Over current`，按原文保留；不要改写成页码/章节号。
  - 第 11 章维护表 `Mechanical seal` / `Water in the oil` 不在故障表内，不能做第 12 章行；本表无“油中进水报警”行，也没有密封泄漏传感器行。
  - 第 12 章表头没有“适用系列”列；全表为 DL/DL W/C/DML/DMLV/DS/DVS 共用，不能把 DML/DMLV 的涡流叶轮或 DS/DVS 的清水/半涡流特征写进 DL W/C 条目。

## 6. 项目备注（非原文）

- **与 DL（非切割）区分**：手册 6.1 只列 `DL-DL/WC`，7.1/7.2/14.4.2 的多数表把 `DL, DL W/C` 并列（同一数据、同一故障表），手册没有 DL 与 DL W/C 的独立行。厂商产品页/2020 样本才说明 `DL W/C` 为 `with cutter`、`open single-channel impeller with cutting action`，DL 为无 cutter 版本（样本 `DL – DL W/C: Submersible electric pumps for sewage (DL) with cutter (DL W/C)`）。**B 条目只能写 DL W/C 切割型，不得把 DL 非切割作为 DL W/C 的子型号或故障原因；故障表按“DL、DL W/C 共用，DL W/C 适用”注明。**
- **与 `ebara-dkeu-dkexu` 区别**：DKEU/DKEXU 为北美电压体系非切割泵（另一手册，5 条/29 原因），DL W/C 为欧洲 50 Hz、三相、切割型、本手册 43 条共用行；型号/阈值/材质/故障表/案例互不套用。
- **与 `ebara-drs` 区别**：DRS 为 Grinder 研磨装置（AISI 304 研磨叶轮）另一系列，DL W/C 为 `cutter` 开式单流道叶轮+半开式防堵叶轮；DRS 目前未找到 DRS 故障表，不得把 DL W/C 的 43 行或型号借给 DRS，反之亦然。
- **与 Wilo S03/S04 区别**：Wilo 为单/三相 50/60 Hz，允许变频，双金属/PTC 传感器及 30 kOhm 湿度电极其手册有；本 DL W/C **禁止变频器驱动**，无泄漏/湿度传感器、无 PTC 数据、动作温度未给数值，不得互套。
- **与 Flygt 3153、KSB Amarex N S、上海连成 WQX 区别**：均为各自独立手册/型号段/故障表；DL W/C 的 43 行只出自本 PDF 第 12 页；不得把这些系列的切割头材质、阈值、故障数（23/33/18 条）套入 DL W/C。
- **缺失项/疑点（供主审与 B 阶段）**：
  1. 型号：IOM 无逐型号表/完整型号代码；产品页只给 65DLW/C、80DLW/C、100DLW/C、100DLB W/C 示例和 1.5–45 kW 范围；样本曲线出现 `DLC/DLB` 旧代码，与产品页写法不一致，B 的 models 写法需主审定（建议按产品页四型号示例+“具体型号以铭牌为准”，不编造逐型号表）。
  2. 最大固体/纤维：IOM 7.1 的 DL、DL W/C 合并表含 Ø150–Ø300 行，产品页只确认 65/80/100；B 只写 65=35 mm/195 mm、80=50 mm/240 mm、100DLW/C=60 mm/300 mm、100DLB W/C=60 mm；不得把 Ø150–Ø300 行写给 DL W/C。
  3. 热保护术语：7.2 的 `Heat probe`（`>7.5 kW`）与第 11 章 `overload protection` / `thermal protector` 用词不一致；无动作温度数值，无 PTC/双金属类型；B 只能写“>7.5 kW 带热探头（Heat probe）/热保护”，不得编造型式或温度。
  4. 绝缘等级/IP/电压/极数不在 IOM（`See Nameplate`）；产品页为 F 级、IP68、4 极、3~380–415 V ±10%（1.5–7.5 kW），B 写 IOM 时只可写“铭牌为准”，产品页数据必须标注来源性质。
  5. 无切割副/叶轮磨损、切刀卡阻、长纤维缠绕的专门故障行；仅 `Rotor damaged`、`A foreign object is clogging the pump`、`Foreign object obstructing the suction port`、`Delivery pipe clogged` 等通用行，不得把纤维堵塞直接等同某行作为确认原因（可作现象旁证）。
  6. 故障表为 DL/DL W/C/DML/DMLV/DS/DVS 全家族共用，无系列列；按施工单停止条件 3，A2 已逐行判断 DL W/C 适用性（43 行适用，r1/r10 限带浮球型号），请主审核是否按先例收录。
  7. 安装：IOM 无干井/干式安装及卧式安装；产品页/样本仅 `fixed and mobile installations`，B 不要写干装/卧式。
- **C 区边界**：DL W/C 的 `cause_key` 为 `12-r1`–`12-r43`；案例只能检索明确写 `DL W/C` / `65DLW/C` / `80DLW/C` / `100DLW/C` / `100DLB W/C` 的公开故障/维修记录；不得挂 DRS、DKEU/DKEXU、DL 非切割或 DML/DMLV/DS/DVS 案例。若全文零结果则 C 区报零，不建案例文件。