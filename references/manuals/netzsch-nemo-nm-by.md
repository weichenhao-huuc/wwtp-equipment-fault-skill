# NETZSCH NEMO NM BY 螺杆泵操作与维护说明书摘录（英文原文 + 项目中文翻译）

- 文档：`Operating and Maintenance Instructions — NEMO® Pump`（封面标注 `Model Number: NM BY`；封面同时有 `Sales Order/Job Number`、`Machine Number`、`Date of Issue` 空白栏）
- 编制 / 发布：`NETZSCH Pumps North America, LLC`，119 Pickering Way, Exton, PA 19341（封面、页眉、第 2–3 页 VFD 信函）
- 版本信息：封面/内页没有统一文档号或版次；各章节页脚为 `text no. 30100` 的独立页面（各页修订日期 1994–2004，文件号 `30100`），PDF 内附 2011 年 11 月由 `Brad LaValley / Dan Bachrach` 签署的 VFD 专页（Exton, November 2011）；PDF 元数据创建 `2006-10-11`、修改 `2014-12-23`；**60 页**；英文
- 主源 URL：https://www.ewprocess.com/wp-content/uploads/Netzsch-BY-Manual.pdf
- 来源性质：**厂商说明书 PDF，由第三方 E.W. Process 网站托管**（封面/页眉/页脚署名为 NETZSCH Pumps North America, LLC，但不是 netzsch.com 官网直链；未找到官方当前可下载链接）。PDF 是完整 60 页操作与维护说明书，不是产品页、样本、报价单或摘要。
- 下载 / 摘录日期：2026-12-26
- 说明：本文件只摘录项目会引用的条文与故障章节，非全文。英文为 `quote` 原文；中文为**项目翻译**，不是 NETZSCH 官方中文版，仅供检索、追问、条目字段与现场沟通使用；安全、电气与法律表述以英文原文为准。
- 覆盖边界：只收 **NETZSCH NEMO NM BY**（螺杆泵/单螺杆泵，progressing cavity pump）。不并入 NEMO NS、BP、SA、BT、MY 等其他系列，不并入其他品牌或代际螺杆泵；不把本手册通用安全章节中注明只适用于 SY/SH/SA/SO/SF/SP 或 SO/BO/SF/BF/SP/BP 的条款套到 NM BY。

## 1. 覆盖型号、型号编码与版本核对

### 1.1 封面与型号范围

- 封面：`NEMO® Pump`，图片右下角标注 `NM BY`；`Model Number` 栏为 `NM BY`，其余 Sales Order/Job Number、Machine Number、Date of Issue 栏为空白。
- 第 4.1 节 `Type key`（PDF 第 24 页）示例：`N M 090 B Y 02 S 12 B`，图中字段标签依次为 `Internal`、`Pump size`、`Type`、`Model`、`Number of stages`、`Geometry`、`max. permissible pressure difference`、`anti–clockwise`、`Joint`；说明实际订货型号还需看泵铭牌、订货确认书（`order confirmation`）与订单资料（`order details` / `Order Specification`）。
- 本手册正文没有逐型号性能表；能逐项抄出的泵规格（pump size）出现在第 4 章和第 7 章的两张通用表中：
  - 第 4 章 `Disassembly length ABL in mm` 表（PDF 第 23 页）：泵规格 `0 1 5`、`0 2 1`、`0 3 1`、`0 3 8`、`0 4 5`、`0 5 3`、`0 6 3`、`0 7 6`、`0 9 0`、`1 0 5`、`1 2 5`（即 NM 015、NM 021、NM 031、NM 038、NM 045、NM 053、NM 063、NM 076、NM 090、NM 105、NM 125 共 11 个泵规格）；表头为 `Number of stages` 1 / 2 / 3 / 4，脚注 `*) for one stage pumps with L or P geometry the ABL values of 2 stage pumps are valid`。
  - 第 7.3 节 `Lubricating the Pin Joints with SM-Pin Joint Seals` 表（PDF 第 31 页）：`Joint external diameter D in mm` / `Basic joint size in cm3`（原文如此，实际列为基本关节规格）/ `Quantity of oil per joint in cm3`：28 / NM 015 / 1,5；30 / NM 021 / 2；40 / NM 031 / 5；54 / NM 038 / 15；65 / NM 045 / 22；76 / NM 053 / 36；83 / NM 063 / 78；102 / NM 076 / 165；125 / NM 090 / 205；148 / NM 105 / 450；162 / NM 125 / 470；`Journal cross joint`（万向十字节）175 / NM125 / 1650。该表只用于说明本手册覆盖的泵规格范围，不表示所有规格都默认配同一种密封或万向节。
- **不能从本手册确认的事项**：NM BY 各泵规格的具体流量、压力等级逐型号表、功率、转速、电机防护等级、整机材质牌号、是否防爆、轴封型式（填料/单端面/双端面/集装式等）与密封材质、ATEX 证书号。这些按随机铭牌、订货确认书/订单资料或随机专项文件核对，不能从本手册或 NEMO 其他系列推算。

### 1.2 德文版交叉核对（不作主源）

- 德文 PDF：https://www.reidos.de/wp-content/uploads/2016/01/Netzsch-Nemo-Pumpen-Bedienungsanleitung-DEUTSCH.pdf
- 页面/版次信息：130 页；目录页脚 `NM003 − 46500411/0010 − AG010 − 00044215 − 00`；`Text-Nr. 00001`（1995–2000 版面），PDF 元数据创建 `2002-09-19`、修改 `2011-10-26`；德文（D）。
- 第 8 章为 `8 Fehlerdiagnose und Behebung`（PDF 第 37–39 页），同为 `Störungstabelle` 矩阵，11 个现象列；`Mögliche Ursache` 共 **29** 行（比英文 60 页版少 `The pump and drive are not axially aligned.` / `Pumpe ist zum Antrieb achsversetzt.` 一行）；部分原因措辞不同，例如定子磨损行只写 `Stator ist verschlissen.`，没有英文版的 `, or temperature of liquid is too low`；定子材料发脆德文写 `Statorwerkstoff ist versprüdet.`（英文写 `The stator material is brittle.`）。
- 德文故障表是 1995 年 `Text-Nr. R 08000-1/2 v. 2` 的较旧通用版；**只作版本差异核对，不与英文 60 页主源拼版**，B 条目 quote 一律用英文主源。
- ManualsLib 的 `Netzsch-Nm038by`（https://www.manualslib.com/manual/3214716/Netzsch-Nm038by.html）与 `Netzsch-Nm125by-B-1-Series`（https://www.manualslib.com/manual/3527280/Netzsch-Nm125by-B-1-Series.html）在本轮访问返回 HTTP 403，未能下载核对；不对 B.1 新版的行数、阈值或差异作任何断言，A3 列为待核疑点。

## 2. 结构与工作原理（第 2 章，PDF 第 17–18 页）

- `The NEMO® pump is a progressing cavity pump.`（PDF 第 17 页）
- `The main components which determine the system discovered by Professor René Moineau are a rotating part, called the rotor and a static part, called the stator.`（PDF 第 17 页）
- `The rotor is a helical screw with an extremely large pitch, large thread depth and small centre diameter with round cross-section for 1/2-geometry and elliptical cross-section for 2/3-geometry. The stator has a two start or resp. 3 start thread and is double or resp. 1.5 the pitch length of the rotor. This provides space for the medium between the rotor and stator. When the rotor turns round inside the stator the medium moves continuously from the inlet to the outlet.`（PDF 第 17 页）
- 原文列出的特点：`Like centrifugal pumps NEMO® pumps have no suction or pressure valves, but do have a stable flow rate in proportion to the number of revolutions.`；`Like piston pumps NEMO® pumps have a suction capability of up to 8.5 m vacuum metric.`；`Like membrane and peristaltic pumps the NEMO® pump can transport every type of inhomogenous, gaseous and abrasive media, as well as those that are not of a liquid consistency or contain solids and/or fibrous material.`；`Like gear pumps and screw pumps the NEMO® pump is capable of coping with high medium viscosities.`；`Like piston, membrane, gear or screw pumps the NEMO® pump can perform dosing operations.`（PDF 第 17 页）
- 噪声限值（第 2.2 节，PDF 第 18 页）：`The maximum permitted noise emission level at a work place is 70 dB (A).`；`A prerequisite for the noise emission level of ≤70 dB (A) is that the pump is operated in a cavity free regime and is bolted to a concrete base.`；`Noises generated by the drive and pipes are not included in the above emission value.`
- 材质/密封/驱动：本手册没有整机材质表。正文提到：
  - 泵壳分铸铁泵壳与焊接泵壳两种压力口径（见第 3 节，PDF 第 22 页）；
  - 陶瓷转子（`Caution for pumps with ceramic rotors!`，PDF 第 38 页）与 RCC 转子（`Rotors made of RCC (material number 1.2436)`，PDF 第 28、21 页）；
  - 不锈钢泵零件（`Pump parts in stainless steel`，PDF 第 21 页）；
  - 轴封章节涵盖填料函（`packing gland` / `stuffing box`）、机械密封（含 `Double Mechanical Seal in "back-to-back" Arrangement with Buffer Fluid System`，PDF 第 32–33 页）与 SM 销式万向节密封（`SM-Pin Joint Seals`，PDF 第 31 页），但**没有给出“本台 NM BY 标配哪一种”的配置表**；实际配置以订货资料和铭牌为准；
  - 防爆章节提到弹性体与介质的相容性检查、铝材在爆炸危险区应避免使用（PDF 第 15 页），但不构成整机材质表。

## 3. 主要参数与限值（手册明文；手册未给出的不推算）

- 压力（第 4.2 节 `Pressure`，PDF 第 22 页）：
  - `If not explicitly confirmed otherwise in the order confirmation, the maximum permissible pressure (e.g. when turning clockwise) inside the pump housing (A)`：`for models with pump housing of cast iron 6 bar`；`for models with welded pump housing 10 bar.`
  - 端法兰 `B` 的最大允许压力取决于接口设计：`with flange: maximum nominal pressure (e.g. PN 16)`；`with threaded internal socket: maximum 25 bar`；`with DIN 11851 "dairy" thread up to DN 100 for one or two stage pumps: max. 12 bar, for multi stage pumps: max. 25 bar`；`for other versions: maximum permissible pressure of the socket connection, but not more than 6 bar per pump stage, depending on the stator installed.`
  - 结论：**6 bar（铸铁泵壳）/ 10 bar（焊接泵壳）只是未另经订货确认时的泵壳上限口径**；具体机组允许压力以订货确认书/订单资料为准，不能把 6 bar 或 10 bar 当所有 NM BY 的额定工作压力。
- 温度：本手册**没有给出非防爆工况的通用介质温度范围、最高/最低温度数值**。只有防爆第 1.11 节（PDF 第 12 页）按温度组别列 `Temperature category / Max. temperature of the conveying product`：`T 4 / 100 °C`、`T 3 / 165 °C`、`T 2 / 265 °C`、`T 1 / 415 °C`；该表是 94/9/EC 防爆温度组别口径，不能当非防爆 NM BY 的允许介质温度。故障表提到的 `temperature of liquid is too low` / `temperature of the liquid medium is too high` 均无具体动作温度，现场需对照订货资料/介质特性，不跨品牌套温度阈值。
- 粘度、比重、含固率：本手册**没有给出允许粘度范围（mPa·s/cSt）、允许密度/比重范围或最大含固率/颗粒尺寸数值**。故障表第 8 章列有 `The viscosity is too high.`、`The specific weight of the medium is too high.`、`The solids content of the medium is too high and leads to blockages.`，对应处置均要求 `Measure ... and compare with order details.` / `compare with order details.`，即按订货资料核对；不得从 Seepex、Mono 或其他 NEMO 系列推算。
- 转速：本手册没有给额定转速/最低/最高转速数值；故障表只列 `The rpm is too low.` 与 `The rpm is too high.`，可调速驱动时按 `adjustable drives` 升速/降速。
- 防护/绝缘/电机：本手册没有 NM BY 电机防护等级、绝缘等级、额定功率、电压、频率或变频参数表；电机/驱动按随机驱动说明书与铭牌。第 4.5 节（PDF 第 25 页）只写变频运行时必须接下 PTC：`It is absolutely necessary to connect the PTC-resistors of the drive in case of frequency converter operation to protect the drive against overheating.`
- 变频器：第 2–3 页专页标题 `WARNING!!!!`：`When Variable Frequency Drives (VFD’s) are being used to vary the speed of the NETZSCH Progressing Cavity Pumps, then they MUST be CONSTANT TORQUE VFD’s.`；理由为 `a pump running at 60psi output pressure at a speed of 200 revolutions per minute requires the same toque input as if it were running at 60psi output pressure at a speed of 600 revolutions per minute`，降速时恒功率 VFD 可能导致转矩不足/启动失败；落款 `Brad LaValley / Dan Bachrach`、`NETZSCH Pumps North America, LLC`、`Exton, November 2011`。
- 法兰允许载荷：第 4.1 节（PDF 第 24–25 页）称允许的 `Fx, Fy, Fz` 与 `Mx, My, Mz` 符合 API 676 并超过 EN ISO 14847，按泵规格/DN 列表给出；并注明 `Screwed joints must not be charged with loads which may result in tightening or loosening these joints`。本摘录不逐行抄该载荷表，B 条目不把载荷数值当现场判据。
- 双端面机械密封缓冲液（第 7.4 节，PDF 第 32–33 页）：`The buffer fluid pressure p3 should be about 10 %, i.e. 2 bar at least, above the product pressure p1.`；`The outlet temperature should not exceed 60 °C when water is used as a buffer fluid.`；`Clean soft water meets these requirements quite satisfactorily.`；启动前 `Fill vessel to about two thirds or up to MAX mark on the sight glass.` 注意该数值只针对双端面机械密封+缓冲液系统，不是所有 NM BY 标配。
- 万向节注油量：见第 1.1 节第 7.3 节表（PDF 第 31 页）；只适用于 `SM-Pin Joint Seals` 销式万向节，具体按实际万向节型式与 D 尺寸核对，不套到无油或十字万向节以外的结构。
- 干运转保护：见第 4 节安全门与第 5 节启动；本手册无干转允许时间（只写几转即损坏定子）。

## 4. 安全门与强制条款（原文摘录，不得弱化）

- 干运转（第 5 章 `Start-up`，PDF 第 26 页）：
  - `Never run the NEMO® pump dry!`
  - `A few rotations in dry condition will damage the stator!`
  - `Before starting up for the first time, fill the pump with medium.`
  - `In the case of high viscosity media fill with a liquid.`
  - `Pump priming is vital to ensure lubrication of the rubber stator.`
  - `Fill the piping on the pump suction side.`
  - `In anti–clockwise rotation only: Fill the pump housing.`
  - 防爆章节第 1.11 节（PDF 第 12–13 页）：`Under no circumstances is the pump to run dry.`；`The pump is to be equipped with an appropriate dry-running protection device.`；`The device for dry-running protection should be self-regulating.`
- 超压/管路破裂（第 5 章，PDF 第 26 页）：
  - `The NEMO® pump is a progressing cavity pump which can produce pressures that may cause the bursting of vessels or pipes.`
  - `The power transmission train (shaft, coupling rod, joints, rotor) of the pump may be overloaded thus resulting in damage or breakage.`
  - `Never run the pump against a closed inlet or outlet valve!`
  - `Open valves and vents before starting the pump!`
  - 防爆章节第 1.11 节超压保护（PDF 第 13 页）：`The pump must not be loaded over the maximum allowable pressure.`；`The pump is to be equipped with an appropriate overpressure protection device. The pump must not convey against a closed slide valve.`；`The overpressure protection device should be self-regulating.`；`In the case of a blocking of the pump, the drives must be turned off automatically by means of a motor protection unit.`
- 转向确认（第 5 章，PDF 第 26 页）：`Check the direction of rotation by briefly switching on the pump motor.`；第 4.1 节（PDF 第 22 页）：`The direction of rotation of the pump is given on the model plate and in the order confirmation. The direction of delivery of the NEMO® pump is a function of the direction of rotation. Changes must be agreed upon and confirmed by the supplier.`
- 检修停机/断电/卸压/冷却（第 1.6 节，PDF 第 7 页）：`Work on a pump / equipment must only be carried out with the machine stopped and electrical power supply turned off. The pump/ equipment must not be under any pressure and must have cooled off.`；`Pumps / equipment which convey harmful media must be decontaminated.`；维修后 `all safety devices and guards must be re-installed and the safety trips must be tested.` 第 5 章前插入的 OSHA LOCKOUT TAGOUT 页（PDF 第 27 页）要求检修/清理/润滑/解堵前按 OSHA 进行能量隔离挂牌上锁；本项目现场安全门按 CJJ 60-2011 和随机安全规程执行，本手册该页仅作原文依据。
- 运转中异常噪声（安全章节第 13 条只写 `concerning the pump types SO / BO / SF / BF / SP / BP`，**不直接适用于 NM BY**；不把这一条当 NM BY 手册安全门；NM BY 的异常噪声见故障表 8-r19–r22 等机械原因）。
- 防爆（第 1.11 节，PDF 第 12–15 页）：按 94/9/EC，`the pumps are admitted for use in the area II 2G IIB T 4 or II 2G IIB T 3 (pls. see manufacturer’s declaration or declaration of conformity).`；组合机组按所装部件中最低批准等级确定；`When the allowable wear limit is reached, the stator is to be replaced.`；定子检查周期 `in the case of an operating time of > 16 h/day, at least twice a year` / `< 16 h/day, at least once a year`；万向节密封/润滑同周期；首次启动后最迟 6 个月检查防爆相关项；`Before exchanging the conveying product, the pump operator has to consult the manufacturer concerning the durability of the stator unless the stator has already been confirmed for the intended application.` 注意：本节是通用防爆条款，不能据此认定某台 NM BY 一定防爆或一定不防爆；实际防爆属性、类别、温度组别与证书以整机铭牌和制造商声明为准。
- 仅适用于其他泵型的条款（**不得套到 NM BY**）：第 1.4 节第 5 条 `Alignment of the drive (concerning the pump types SY / SH / SA / SO / SF / SP)`、第 1.5 节第 11 条 `Shaft bearings (concerning the pump types SY / SH / SA / SO / SF / SP)` 的 14,500 h 轴承更换、第 1.5 节第 13 条噪声条款 `(concerning the pump types SO / BO / SF / BF / SP / BP)`、第 1.5 节第 14–16 条浸没泵（immersion pumps）进出液与机械密封外部润滑条款（NM BY 不是浸没泵）；这些只在原文范围内适用，不写进 NM BY 条目阈值或追问。

## 5. 安装、启动与维护要点（与故障排查相关的原文）

- 安装（第 4 章，PDF 第 22、24 页）：`Connect the pipe work ensuring that no external stress attacks the pump body.`；`Screw the pump at all fixing points (bearing housing / drive stool, end stud, support feet) using all fixing bores securely down to the sub-structure (ground plate, machine frame, foundation etc.).`；`Clean the pipe work and rinse thoroughly before installing the pump.`；第 4.3 节：`Arrange suction and pressure pipes so that when the pump is not running, the medium is still present before and after the pump. Sufficient media should remain inside in order to lubricate the pump during restart.`
- 轴封供给（第 4.4 节，PDF 第 25 页）：`Where applicable, ensure that adequate supply lines for the buffer, flushing or quenching fluid for the shaft seals are connected before the pump is put into operation.`；双端面缓冲液系统见第 3 节。
- 启动（第 5 章，PDF 第 26 页）：除第 4 节安全门外，`Check the direction of rotation by briefly switching on the pump motor.`
- 临时停机/长期存放（第 6 章，PDF 第 28 页）：`After stopping the pump empty and if necessary rinse it if` 介质可能结冰、凝固/硬化或粘住轴封；长期存放时定子会压缩永久变形 `compression-set`，`should be removed ... and stored in a cool, dry place in air tight package to give protection against light and air.`；备用泵应定期运转，否则可能启动时卡死。
- 维护（第 7 章，PDF 第 29–31 页）：沉积性介质应定期冲洗/清洗；`The NEMO® pump does not require frequent lubrication.`；驱动按驱动厂家说明书维护，无厂家说明且正常工况时 `every 5000 operating hours or at least every two years`；定子/万向节检查周期见防爆第 1.11 节（若现场不涉防爆但需对照随机手册，不要把它当唯一法定周期，实际按随机安全规程与厂家要求）；万向节油量见第 1.1 节。

## 6. 故障排查章节（第 8 章，PDF 第 35–37 页 / 印刷页 8.0–8.1）

### 6.1 章节结构与读表规则

- 第 8 章 `8 TROUBLE-SHOOTING AND REMEDYING`：8.1 `Trouble Chart`；8.2 `How do you trace the kind of problem to find the possible cause ?`（PDF 第 35 页 / 印刷页 8.0）。
- 原文读表规则（PDF 第 35 页）：
  - `The chart overleaf lists possible problems – the type – the likely reason / cause – the remedy.`
  - `A problem may have various causes: Several boxes in the vertical column are marked with a cross.`
  - `A reason/cause may result in various problems: Several boxes in the horizontal column are marked with a cross.`
  - `– The column describing a possible problem shows one or several boxes marked with a cross.` / `– On the corresponding lines you will find the possible reasons/cause and some hints how to handle the problem .` / `– If you find further cross-marked boxes on one of the lines and should there appear corresponding problems as well, then the likely cause of the problem has been detected.`
  - `The table helps in finding the root of the problem and will give you the remedy if it is straight forward. For more complicated problems the manufacturer has to be consulted.`
- **原表排版**：PDF 第 36 页（印刷页 8.0R）左半为 11 列 `Possible Problems`（列标题竖排）× 30 行原因；PDF 第 37 页（印刷页 8.1）为与 30 行逐行对齐的 30 条 `Remedy`（`Remedy overleaf`）。矩阵中的勾选用矢量 X 绘出，文本抽取会丢失 X；本项目已渲染第 36–37 页并解析第 36 页 X 的矢量坐标（180 条斜线 = 90 个 X，30 行 × 11 列），再与原因/处置文本行中心逐行配对；原表**不是**“一个现象一个表”，而是 11 个现象共享 30 条原因行的矩阵，**未自行增删行、未改勾选**。
- 原表没有表号；本摘录按 `8-r1`–`8-r30` 对原因行编号。一个原因行可对应多个现象列，B 条目应按“现象条目”拆条目时把同一原因行分别纳入对应现象，不能把原因行按现象任意改写，也不能把未勾选的现象硬挂到该原因。

### 6.2 11 个现象列（原文列标题，按原表从左到右编号 P1–P11）

| 列号 | 原文故障现象（quote） | 项目翻译 | 对应勾选原因（本表 8-rN） |
|---|---|---|---|
| P1 | `The pump is no longer starting` | 泵不再启动 | 8-r1、8-r2、8-r4、8-r5、8-r6、8-r7、8-r8 |
| P2 | `The pump is no longer sucking` | 泵不再吸液 | 8-r10、8-r11、8-r13、8-r16、8-r17、8-r18、8-r28 |
| P3 | `The pumped medium is too little` | 输送量过小 | 8-r2、8-r3、8-r9、8-r10、8-r11、8-r12、8-r13、8-r14、8-r15、8-r16、8-r17、8-r18 |
| P4 | `The pressure is too low` | 压力过低 | 8-r2、8-r9、8-r10、8-r11、8-r12、8-r13、8-r14、8-r15、8-r16、8-r17、8-r18 |
| P5 | `The pumped medium is unstable` | 输送介质/流量不稳定 | 8-r9、8-r10、8-r11、8-r14 |
| P6 | `The pump is running loudly` | 泵运行噪声大 | 8-r14、8-r15、8-r16、8-r17、8-r18、8-r19、8-r20、8-r21、8-r22 |
| P7 | `The pump is stuck` | 泵卡死/堵转 | 8-r4、8-r5、8-r6、8-r7、8-r8、8-r15 |
| P8 | `The drive is overloaded` | 驱动装置过载 | 8-r1、8-r2、8-r3、8-r4、8-r5、8-r6、8-r7、8-r8、8-r15、8-r23、8-r24、8-r25、8-r26 |
| P9 | `The stator life time is too short` | 定子使用寿命过短 | 8-r3、8-r5、8-r6、8-r7、8-r8、8-r14、8-r15、8-r17、8-r18 |
| P10 | `The rotor life time is too short` | 转子使用寿命过短 | 8-r3、8-r5、8-r8、8-r14、8-r17 |
| P11 | `The shaft seal is leaking` | 轴封泄漏 | 8-r8、8-r22、8-r26、8-r27、8-r28、8-r29、8-r30 |

### 6.3 A2 故障表逐行清单（30 行；quote 为原表逐行原文）

| cause_key | 原文原因（quote） | 项目翻译（原因） | 对应现象列 | 原文处置（Remedy，quote） | 项目翻译（处置） | 原文位置/备注 |
|---|---|---|---|---|---|---|
| 8-r1 | `In new pumps or stators : the static friction is too great.` | 新泵或新定子：静摩擦过大 | P1、P8 | `Fill the pump up, then pump through manually using a suitable appliance; if necessary use glycerine as lubricant in the stator.` | 灌满泵，然后用合适工具手动盘车/推送；必要时在定子内用甘油作润滑剂 | PDF 第 36 页原因行 1 / 第 37 页处置行 1 |
| 8-r2 | `The pump electrical equipment is not compatible with the electrical supply.` | 泵的电气设备与供电不匹配 | P1、P3、P4、P8 | `Check order information. Examine electrical installation (possibly 2 phase operation).` | 核对订货资料；检查电气安装（可能是两相运行） | PDF 第 36 页原因行 2 / 第 37 页处置行 2 |
| 8-r3 | `The pressure is too high.` | 压力过高 | P3、P8、P9、P10 | `Measure the pressure with a manometer and check against order details. Reduce the pressure or change the drive.` | 用压力表测压并对照订货资料；降低压力或更换驱动装置 | PDF 第 36 页原因行 3 / 第 37 页处置行 3 |
| 8-r4 | `There are foreign bodies in the pump.` | 泵内有异物 | P1、P7、P8 | `Remove foreign bodies and eliminate possible damage.` | 清除异物并处理可能的损坏 | PDF 第 36 页原因行 4 / 第 37 页处置行 4 |
| 8-r5 | `The temperature of the liquid medium is too high, the stator is too ductile.` | 液体介质温度过高，定子过软 | P1、P7、P8、P9、P10 | `If the liquid medium temperature cannot be lowered, use a reduced diameter rotor.` | 若无法降低液体介质温度，改用缩小直径转子 | PDF 第 36 页原因行 5 / 第 37 页处置行 5 |
| 8-r6 | `The stator has swollen, the elastomer is not compatible with the medium.` | 定子溶胀，弹性体与介质不相容 | P1、P7、P8、P9 | `Check whether the liquid medium agrees with the order requirements. Possibly change stator material..` | 检查液体介质是否符合订货要求；必要时更换定子材质 | PDF 第 36 页原因行 6 / 第 37 页处置行 6（原文末尾为两个句点 `..`，照录） |
| 8-r7 | `The solids content of the medium is too high and leads to blockages.` | 介质含固率过高并导致堵塞 | P1、P7、P8、P9 | `Increase the liquid part of the medium.` | 提高介质中的液体占比 | PDF 第 36 页原因行 7 / 第 37 页处置行 7 |
| 8-r8 | `The liquid medium sediments or hardens when left to stand.` | 液体介质静置时沉积或硬化 | P1、P7、P8、P9、P10、P11 | `Clean the pump and rinse through after each run.` | 每次运行后清洗并冲洗泵 | PDF 第 36 页原因行 8 / 第 37 页处置行 8 |
| 8-r9 | `There is air in the suction pipe.` | 吸入管内有空气 | P3、P4、P5 | `Increase the suction liquid level, prevent turbulance and air bubbles at the inlet.` | 提高吸入液位，防止入口处紊流和气泡 | PDF 第 36 页原因行 9 / 第 37 页处置行 9（原文 `turbulance` 为手册拼写，照录） |
| 8-r10 | `The suction pipe is leaking.` | 吸入管泄漏 | P2、P3、P4、P5 | `Check seals and tighten pipe connections.` | 检查密封并拧紧管路连接 | PDF 第 36 页原因行 10 / 第 37 页处置行 10 |
| 8-r11 | `The shaft seal is leaking.` | 轴封泄漏 | P2、P3、P4、P5 | `Stuffing box : tighten or renew. Mechanical seal : renew seals, eliminate solid deposits.` | 填料函：拧紧或更换；机械密封：更换密封件，清除固体沉积物 | PDF 第 36 页原因行 11 / 第 37 页处置行 11；**原表未在 P11 列勾选本行**（只在 P2–P5 勾选）；与 8-r30 同为轴封泄漏的原因行但指向不同部件，见第 6.4 节 |
| 8-r12 | `The rpm is too low.` | 转速过低 | P3、P4 | `In the case of adjustable drives : increase the rpm. If necessary change the drive.` | 可调速驱动时：提高转速；必要时更换驱动装置 | PDF 第 36 页原因行 12 / 第 37 页处置行 12 |
| 8-r13 | `With reduced diameter rotors : operating temperature has not been reached.` | 采用缩小直径转子时：尚未达到工作温度 | P2、P3、P4 | `Warm up the pump (stator) to operating temperature first of all.` | 先将泵（定子）预热至工作温度 | PDF 第 36 页原因行 13 / 第 37 页处置行 13 |
| 8-r14 | `The suction is too great or pressure too low (cavitation).` | 吸程过大或压力过低（汽蚀） | P3、P4、P5、P6、P9、P10 | `Decrease suction resistance, lower the temperature of the liquid medium, install the pump at a lower location.` | 降低吸入阻力，降低液体介质温度，将泵安装在更低位置 | PDF 第 36 页原因行 14 / 第 37 页处置行 14 |
| 8-r15 | `The pump is running dry.` | 泵干运转 | P3、P4、P6、P7、P8、P9 | `Fill up the pump, provide for dry running protection, move the pipes.` | 灌满泵，设置干运转保护，改变管路布置 | PDF 第 36 页原因行 15 / 第 37 页处置行 15 |
| 8-r16 | `The stator is worn out, or temperature of liquid is too low.` | 定子磨损，或液体温度过低 | P2、P3、P4、P6 | `Replace with a new stator or ensure correct liquid temperature.` | 更换新定子，或确保液体温度正确 | PDF 第 36 页原因行 16 / 第 37 页处置行 16 |
| 8-r17 | `The stator material is brittle.` | 定子材质发脆 | P2、P3、P4、P6、P9、P10 | `Fit a new stator. Check the liquid medium agrees with order details; if necessary change the stator material.` | 换新定子；检查液体介质是否符合订货资料，必要时更换定子材质 | PDF 第 36 页原因行 17 / 第 37 页处置行 17 |
| 8-r18 | `The rotor is worn out.` | 转子磨损 | P2、P3、P4、P6、P9 | `Change rotor, establish the cause. Wear and tear, corrosion, cavitation; if necessary change to a different material or coating.` | 更换转子并查明原因（磨损、腐蚀、汽蚀）；必要时改用不同材质或涂层 | PDF 第 36 页原因行 18 / 第 37 页处置行 18 |
| 8-r19 | `The joints are worn out.` | 万向节磨损 | P6 | `Replace relevant parts, carefully reseal and lubricate.` | 更换相关零件，仔细重新密封并润滑 | PDF 第 36 页原因行 19 / 第 37 页处置行 19 |
| 8-r20 | `The pump and drive are not axially aligned.` | 泵与驱动装置不同轴 | P6 | `Re-align the unit.` | 重新找正机组 | PDF 第 36 页原因行 20 / 第 37 页处置行 20；德文旧版无此行，见第 1.2 节 |
| 8-r21 | `The elastic element of the coupling is worn out.` | 联轴器弹性元件磨损 | P6 | `Use a new connection and re-align the pump.` | 使用新的连接件并重新找正泵 | PDF 第 36 页原因行 21 / 第 37 页处置行 21 |
| 8-r22 | `The roller bearings are destroyed.` | 滚动轴承损坏 | P6、P11 | `Replace roller bearings, lubricate, reseal. At higher temperatures observe the lubricant and the bearings.` | 更换滚动轴承，润滑，重新密封；温度较高时注意润滑剂和轴承 | PDF 第 36 页原因行 22 / 第 37 页处置行 22 |
| 8-r23 | `The rpm is too high.` | 转速过高 | P8 | `In the case of adjustable drives : lower the rpm.` | 可调速驱动时：降低转速 | PDF 第 36 页原因行 23 / 第 37 页处置行 23 |
| 8-r24 | `The viscosity is too high.` | 粘度过高 | P8 | `Measure the viscosity and compare with order details. If necessary adjust viscosity or change the drive.` | 测量粘度并与订货资料对照；必要时调整粘度或更换驱动装置 | PDF 第 36 页原因行 24 / 第 37 页处置行 24 |
| 8-r25 | `The specific weight of the medium is too high.` | 介质比重过高 | P8 | `Measure specific weight and compare with order details. If necessary adjust specific weight or change the drive.` | 测量比重并与订货资料对照；必要时调整比重或更换驱动装置 | PDF 第 36 页原因行 25 / 第 37 页处置行 25 |
| 8-r26 | `The stuffing box is incorrectly tightened.` | 填料函压得过紧 | P8、P11 | `Service stuffing box according to page 7.4, if necessary renew worn shaft.` | 按第 7.4 页维护填料函，必要时更换磨损的轴 | PDF 第 36 页原因行 26 / 第 37 页处置行 26；**疑点：本 60 页手册第 7.4 节实际是双端面机械密封缓冲液系统，不是填料函维护步骤，疑为旧版页码遗留，照录原文，见第 7 节** |
| 8-r27 | `The packing is not suited to the liquid medium.` | 填料与液体介质不相适应 | P11 | `Replace fitted packing with another packing type.` | 将所装填料更换为其他填料类型 | PDF 第 36 页原因行 27 / 第 37 页处置行 27 |
| 8-r28 | `Mechanical seal : rotation is incorrect.` | 机械密封：旋转方向不正确 | P2、P11 | `Change electrical connection.` | 改变电气接线 | PDF 第 36 页原因行 28 / 第 37 页处置行 28；只告知处置为改接线，不跨品牌套“正确转向”判据，转向以铭牌/订货确认书为准 |
| 8-r29 | `Mechanical seal : mechanical seal and mating ring have failed.` | 机械密封：动环与配对环失效 | P11 | `Replace relevant rings with new ones.` | 更换相关密封环 | PDF 第 36 页原因行 29 / 第 37 页处置行 29 |
| 8-r30 | `Mechanical seal : elastomers damaged, swollen or brittle.` | 机械密封：弹性体损坏、溶胀或发脆 | P11 | `Replace elastomers. Check whether the liquid medium agrees with order details, if necessary change material.` | 更换弹性体；检查液体介质是否符合订货资料，必要时更换材质 | PDF 第 36 页原因行 30 / 第 37 页处置行 30 |

### 6.4 原表脚注/附注

- 原故障表没有脚注、没有型号限定星号，也没有报警代码表。
- **原表勾选异常（照录，未自行增删）**：8-r11 `The shaft seal is leaking.`（轴封泄漏）只在 P2 `The pump is no longer sucking`、P3 `The pumped medium is too little`、P4 `The pressure is too low`、P5 `The pumped medium is unstable` 四列被勾选，**没有**在 P11 `The shaft seal is leaking` 列勾选；P11 列只勾选 8-r8、8-r22、8-r26、8-r27、8-r28、8-r29、8-r30。同样，8-r7/8-r8（含固率过高、沉积/硬化）只在 P1、P7、P8、P9（及 r8 的 P10、P11）被勾选，未在 P3/P4 勾选。以上均按 PDF 原矩阵的 X 位置逐格核对（90 个 X 全部还原）后照录，不凭语义补 X；B 条目按原表勾选拆现象，主审如认为原表勾选有排版错误，另行记录，不在摘录里改表。
- 原因行 8-r1 的处置只写“灌满并手动盘车/推送，必要时甘油润滑定子”；原文没有给出盘车圈数、甘油用量或允许干转时间，不补数值。
- 原因行 8-r26 的处置指向 `page 7.4`，但本 60 页手册 §7.4 为 `Double Mechanical Seal in "back-to-back" Arrangement with Buffer Fluid System`，未见填料函维护步骤；见第 7 节疑点。
- 原因行 8-r28 的 `rotation is incorrect` 与 8-r2 的两相运行/电气安装均需电工/厂家按铭牌和订货资料核对，不能凭“转向反了”一句直接下结论。

## 7. 差异、阈值、疑点与 B 条目使用提示（A3）

- **版本/结构差异**：
  - 英文 60 页版第 8 章为 11 现象 × 30 原因，90 个勾选格；德文 130 页旧版同为 11 现象但只有 29 条原因，缺 `pump and drive are not axially aligned`，且部分原因/处置措辞不同；B 条目 quote 必须取英文主源，不能拿德文版补行或改行。
  - 英文版各章节修订时间跨度大（1994–2004，VFD 信函 2011），封面无统一版次/文档号；不同页脚有 `text no. 30100` 与 `R 07402-1/1` 等文本号；正式引用时写“NETZSCH Pumps North America, LLC《Operating and Maintenance Instructions — NEMO® Pump》Model NM BY（E.W. Process 托管 PDF，60 页）第 8 章 8-rN”，不要编造统一文档号或版次。
  - ManualsLib 的 NM038BY、NM125BY B.1 与 `1273672` 同版预览在本轮网络访问返回 403，未取得全文；**不声称已核对 B.1 新版**，B.1 与 2011 版的故障表差异留待主审/后续核对。
- **手册没有给出、不得推算的阈值/传感器**：介质温度通用上下限、粘度范围、含固率/颗粒尺寸上限、密度/比重范围、额定转速/功率/电压/防护/绝缘、整机材质牌号、轴封型式标配、干转允许时间、振动/噪声现场判据（70 dB(A) 是工作场所允许噪声排放，不是故障阈值）、电机热保护动作温度、泄漏/温度/干转传感器配置。以上均以随机铭牌、订货资料、专项随机文件或现场实测为准；本手册故障表也没有“轴承温度多少度算坏”“振动多少 mm/s 算大”等数值。
- **已给数值的适用范围**：6 bar/10 bar 是未另经订货确认的泵壳最大允许压力口径；端法兰接口限值按接口型式；T4 100 °C 等是防爆温度组别表，不是通用介质温度；双端面机械密封缓冲液 ≥2 bar/约高于产品压力 10%、水温出口 ≤60 °C 只适用于双端面背靠背缓冲液系统；万向节油量只适用于 SM-Pin Joint Seals 销式万向节；均不得跨配置套用。
- **已知疑点**：
  1. 8-r26 处置引用 `page 7.4` 与本书 §7.4 实际内容不符（疑为旧版页码遗留），仍需厂家确认正确的填料函维护页；B 条目照原文 quote 引用，confirm 不写“按 7.4 拆填料函”的臆测步骤。
  2. 8-r11 `The shaft seal is leaking.` 在原表只在 P2–P5 被勾选，**未在 P11 `The shaft seal is leaking` 列勾选**；P11 列只含 8-r8、8-r22、8-r26、8-r27、8-r28、8-r29、8-r30。这看起来像原手册勾选表排版/逻辑异常，但已按 PDF 矢量 X 逐格核对（90 个 X）确认，不自行补 X、不擅自把 8-r11 塞进 P11；B 条目按原表勾选建现象，主审可决定是否将“原表 8-r11 未在 P11 勾选”作为审稿记录或向厂家确认。另 8-r11、8-r29、8-r30 均与轴封泄漏有关但指向不同部件，现场需先辨认本台轴封型式（铭牌/订货资料/外观），不能只凭“轴封漏”就认定某一种密封损坏。
  3. 8-r15 干运转：故障表列的是“泵正在干运转”这一原因行，且对应处置包含 `provide for dry running protection`；现场排查是否有干转保护/入口断液/灌泵不足，不得把“泵干转多久会坏”当可试验项。
  4. 8-r28 转向错误处置为 `Change electrical connection.`，但 4.1 节明确转向由铭牌/订货确认书给定、改变需供应商同意；现场不能凭感觉换相，必须核对铭牌/厂家。
  5. 本手册是北美版 2011 文件，压力单位 bar 与 VFD 页 psi/60 Hz 例并存；不能把 60 psi、60 Hz 示例当 NM BY 额定参数。
- **B 条目结构建议（只作交接提示，A 岗不写条目）**：按 11 个现象拆成 11 条条目，每条只纳入 P 列勾选的 8-rN；同一原因出现在多列时分别引用同一 quote 和同一处置，不重复造原因。11 条现象中 P1–P11 均可从原表逐字取标题；`8-r17`、`8-r20`、`8-r24` 等跨列原因较多，triage 时优先用现场可观察量（是否灌泵/吸入口空气、吸入管泄漏、压力表、电流、介质温度、粘度/含固率、拆检转子/定子/轴承、轴封外观等）区分，不要把手册已给的型号配置当现场提问。
- **结论**：**建议主审在有保留条件下转 active**：本手册是完整 60 页厂商说明书（第三方托管），第 8 章故障矩阵可逐行核对（30 行 × 11 列，90 个 X 全部还原）；但需主审确认来源性质（E.W. Process 托管）可接受、B.1 新版未核对、8-r26 页码疑点和版本差异是否影响条目表述；若主审要求官网直链或最新 B.1 完整版作为主源，则本轮只能停在“手册侦察完成、待版本确认”，不转 active。

## 8. 收尾复核（2026-12-26 A+C 收尾任务追加；不改前文主源摘录、quote 与页码）

> 说明：本节是收尾复核追加段。前文第 1–7 节是既有主源摘录与初轮结论，保持原样；第 170 行“ManualsLib 403、未取得全文、不声称已核对 B.1”描述的是前一轮状态，本轮补充核对结果见本节。

### 8.1 复核卡

- **既有主源（不变）**：NETZSCH Pumps North America, LLC `Operating and Maintenance Instructions — NEMO® Pump`，封面 `Model Number: NM BY`；60 页英文 PDF；各页页脚 `text no. 30100`（修订日期 1994–2004）；内附 2011 年 11 月 VFD 专页；E.W. Process 第三方托管 `https://www.ewprocess.com/wp-content/uploads/Netzsch-BY-Manual.pdf`；2026-12-26 重新下载核对：HTTP 200、1,348,812 bytes、60 页、元数据 `CreationDate 2006-10-11` / `ModDate 2014-12-23`、PDF p36–37 为第 8 章矩阵与 Remedy、90 个矢量 X 逐格可还原。来源性质仍为**厂商说明书 PDF、第三方 E.W. Process 网站托管，不是 netzsch.com 官网直链**。
- **本轮取得的新版/补充资料**：
  - **B.1 完整 PDF（已取得，全文可读）**：`Operating and maintenance instructions — Original Instructions — NM045BY - NM125BY....B.1`；URL `https://vnpumps360.com/wp-content/uploads/2023/07/IOM-NETZSCH-PCP-NM045.125-FSIP_compressed.pdf`；第三方泵销售/服务网站 VNPUMPS360 托管（非 NETZSCH 官网直链；PDF 第 2 页为 NETZSCH Vietnam Company Limited 联系页；文件名含 `FSIP_compressed`）；**211 页**、英文；4,703,328 bytes；PDF 元数据 `CreationDate 2020-02-03`、`ModDate 2023-07-14`、`Creator Apache FOP Version 2.2`、`Producer iLovePDF`。目录（PDF p3）`issued: 02.03.2018 Revision: 10 text no. 00001-1/1`；第 8 章（PDF p36，印刷页 43）`issued: 17.07.2017 Revision: 5 text no. 08000-1/2`；故障矩阵 PDF p37（印刷页 44，`PAGE 8.0R`，`text no. R 08000-1/2`）与 PDF p38（印刷页 45，`PAGE 8.1`，`text no. 08000-2/2`）。**仅覆盖 NM045BY–NM125BY....B.1**，不含 NM015BY/NM021BY/NM031BY/NM038BY。
  - **ManualsLib**：直接 `requests.get` 三条 URL（`https://www.manualslib.com/manual/3214716/Netzsch-Nm038by.html`、`https://www.manualslib.com/manual/3527280/Netzsch-Nm125by-B-1-Series.html`、`https://www.manualslib.com/products/Netzsch-Nm038by-1273672.html`）均返回 **HTTP 403**（Cloudflare `Just a moment...`）；`web_fetch` 可读到页面摘要/FAQ，但只是预览，**不计作全文**。预览显示：NM038BY 为 109 页，封面字段 `NM038BY / D8411276 / 4300003998/000100 / 21.02.2018 / 4500201470`；NM125BY B.1 Series 为 211 页，封面 `NM045BY - NM125BY....B.1`。ManualsLib 的 NM038BY 全文（B.1 或 2018 版）本轮未取得，未做逐行对比。
  - **其他尝试（不采用）**：Mingjie Pump 托管 `https://www.mingjiepump.com/wp-content/uploads/2024/03/NEMO%C2%AE-NM038BY02S12B-Pump-Operating-and-Maintenance-Instructions.pdf` 下载成功（220 页、17,341,926 bytes，PDF p1 `NM038BY02S12B / D488511-488512 / 43014775/0030 / 13.10.2015`；正文为扫描图，非 B.1，且仅针对 NM038BY02S12B 配置），**不作 B.1 版本核对**。
- **主源是否建议变更**：**否（建议主源仍为 E.W. Process 托管的 60 页 NM BY 英文版）**。理由：① 新取得的 B.1 完整版只覆盖 NM045BY–NM125BY，不覆盖 NM015BY/NM021BY/NM031BY/NM038BY，不能整体替代覆盖 11 个泵规格的旧主源；② B.1 故障表有实质差异（8-r16 删除低温条款、8-r20 新增 P11 勾选、8-r13 处置混入德文句、8-r23 增加换驱动、8-r2 出现双句点等），若改主源会改变既有 11 条条目/90 条原因记录的 quote、现象归属与数值口径；③ B.1 同为第三方托管，来源性质不优于旧主源。**是否在条目中补充“B.1 差异提示”、是否未来以 B.1 为 NM045–NM125 的分段主源，交主审裁决；本轮不换主源、不改 YAML。**
- **日期**：2026-12-26。

### 8.2 B.1（211 页）与旧版（60 页）的总体结构差异

- 旧版 60 页：第 8 章故障矩阵在 **PDF p36（1 页 30 行 × 11 列，90 个 X）**，Remedy 在 **PDF p37**；表页脚 `issued 20.09.95 / 21.09.95 / 22.09.95`、Revision 3、text no. `30100`。
- B.1 211 页：第 8 章在 **PDF p36（8.0）、p37（8.0R，印刷页 44，原因 8-r1–8-r16）、p38（8.1，印刷页 45，原因 8-r17–8-r30）**，原因与 Remedy 同页；页脚 `issued 17.07.2017 Revision 5`、text no. `R 08000-1/2` / `08000-2/2`。11 个现象列 P1–P11 的列名、顺序与旧版一致；原因行仍为 30 行，`8-r1`–`8-r30` 与旧版逐行对应（B.1 未增删原因行）。
- **勾选矩阵**：旧版 90 个 X；B.1 经页面 `x` 字符坐标 + 渲染图逐格核对为 **91 个 X**。**唯一勾选差异：8-r20 `The pump and drive are not axially aligned.` 旧版只勾 P6，B.1 勾 P6 与 P11（`The shaft seal is leaking`）**；其余 29 行勾选与旧版完全一致（8-r11 仍只在 P2–P5、不在 P11；8-r7/8-r8 仍不在 P3/P4）。

### 8.3 A2 差异逐行清单（旧版 60 页 ↔ B.1 211 页）

| cause_key | 旧版位置 / 原文 | B.1 位置 / 原文 | 差异与影响 | 备注 |
|---|---|---|---|---|
| 8-r1 | 旧 p36/37：`In new pumps or stators : the static friction is too great.` | B.1 p37：`In new pumps or stators: the static friction is too great.` | 仅冒号前空格差异；原因/处置/P1,P8 勾选无差异 | 逐项核对无实质差异 |
| 8-r2 | 旧 p36/37：`The pump electrical equipment is not compatible with the electrical supply.` | B.1 p37：`The pump electrical equipment is not compatible with the electrical supply..` | B.1 原因末尾为**双句点 `..`**；处置/P1,P3,P4,P8 勾选同旧版 | 新排版/拼写瑕疵，照录 |
| 8-r3 | 旧 p36/37：`The pressure is too high.` | B.1 p37：`The pressure is too high.` | 逐项核对无差异（原因、处置、P3,P8,P9,P10 同旧版） | — |
| 8-r4 | 旧 p36/37：`There are foreign bodies in the pump.` | B.1 p37：同左 | 逐项核对无差异（P1,P7,P8 同旧版） | — |
| 8-r5 | 旧 p36/37：`The temperature of the liquid medium is too high, the stator is too ductile.` | B.1 p37：同左 | 逐项核对无差异（P1,P7,P8,P9,P10 同旧版） | — |
| 8-r6 | 旧 p36/37 原因同左；旧处置末尾：`Possibly change stator material..` | B.1 p37 原因同左；B.1 处置：`Check whether the liquid medium agrees with the order requirements. Possibly change stator material.` | 旧版处置末尾双句点 `..`，B.1 改为单句点 `.`；原因/P1,P7,P8,P9 无差异 | 旧版疑点“末尾 ..”在 B.1 已修正 |
| 8-r7 | 旧 p36/37：`The solids content of the medium is too high and leads to blockages.` | B.1 p37：同左 | 逐项核对无差异（P1,P7,P8,P9；仍不在 P3/P4） | — |
| 8-r8 | 旧 p36/37：`The liquid medium sediments or hardens when left to stand.` | B.1 p37：同左 | 逐项核对无差异（P1,P7,P8,P9,P10,P11；仍不在 P3/P4） | — |
| 8-r9 | 旧 p36/37：原因同左；处置 `...prevent turbulance and air bubbles at the inlet.` | B.1 p37：原因同左；处置同左（仍为 `turbulance`） | 逐项核对无差异；B.1 仍保留拼写 `turbulance`（非 turbulence）；P3,P4,P5 同旧版 | 拼写照录 |
| 8-r10 | 旧 p36/37：`The suction pipe is leaking.` | B.1 p37：同左 | 逐项核对无差异（P2,P3,P4,P5 同旧版） | — |
| 8-r11 | 旧 p36/37：`The shaft seal is leaking.`；P2–P5 | B.1 p37：同左；P2–P5 | 原因/处置/勾选无差异；**B.1 仍只在 P2–P5 勾选、未在 P11 勾选** | 原表勾选异常在 B.1 仍存在 |
| 8-r12 | 旧 p36/37：`The rpm is too low.`；处置 `In the case of adjustable drives : increase the rpm...` | B.1 p37：原因同左；处置 `In the case of adjustable drives: increase the rpm. If necessary change the drive.` | 仅冒号前空格差异；原因/处置实质/P3,P4 无差异 | — |
| 8-r13 | 旧 p36/37：`With reduced diameter rotors : operating temperature has not been reached.`；处置 `Warm up the pump (stator) to operating temperature first of all.` | B.1 p37：原因 `With reduced diameter rotors: operating temperature has not been reached.`；处置 `Pumpe (Stator) erst auf Betriebstemperatur erwärmen.Warm up the pump (stator) to operating temperature first of all.` | **B.1 处置在英文前混入德文句 `Pumpe (Stator) erst auf Betriebstemperatur erwärmen.`（项目翻译：先将泵（定子）预热至工作温度；句号后无空格接英文同义句）**；原因仅冒号空格差异；P2,P3,P4 同旧版 | B.1 新增双语拼接瑕疵，照录 |
| 8-r14 | 旧 p36/37：`The suction is too great or pressure too low (cavitation).` | B.1 p37：同左 | 逐项核对无差异（P3,P4,P5,P6,P9,P10 同旧版） | — |
| 8-r15 | 旧 p36/37：`The pump is running dry.` | B.1 p37：同左 | 逐项核对无差异（P3,P4,P6,P7,P8,P9 同旧版） | — |
| 8-r16 | 旧 p36/37：`The stator is worn out, or temperature of liquid is too low.`；处置 `Replace with a new stator or ensure correct liquid temperature.` | B.1 p37：原因 `The stator is worn out.`；处置 `Replace with a new stator.` | **实质差异**：B.1 删除了“or temperature of liquid is too low / or ensure correct liquid temperature”（低温条款）；B.1 该行只表示定子磨损；P2,P3,P4,P6 勾选同旧版 | 影响：若按 B.1 引用，8-r16 不再涵盖“液体温度过低”；旧版 8-r16 的低温含义需主审决定是否保留/是否另注 |
| 8-r17 | 旧 p36/37：`The stator material is brittle.` | B.1 p38：同左 | 逐项核对无差异（P2,P3,P4,P6,P9,P10 同旧版） | — |
| 8-r18 | 旧 p36/37：`The rotor is worn out.` | B.1 p38：同左 | 逐项核对无差异（P2,P3,P4,P6,P9 同旧版） | — |
| 8-r19 | 旧 p36/37：`The joints are worn out.` | B.1 p38：同左 | 逐项核对无差异（P6 同旧版） | — |
| 8-r20 | 旧 p36/37：`The pump and drive are not axially aligned.`；旧勾选 **P6** | B.1 p38：同左；B.1 勾选 **P6 + P11** | **勾选差异**：B.1 在 P11 `The shaft seal is leaking` 列新增 X（旧版仅 P6）；原因/处置文字无差异 | 唯一矩阵勾选变化；若未来按 B.1 建 P11 条目，本行会进入 P11；本轮不改旧主源条目 |
| 8-r21 | 旧 p36/37：`The elastic element of the coupling is worn out.` | B.1 p38：同左 | 逐项核对无差异（P6 同旧版） | — |
| 8-r22 | 旧 p36/37：`The roller bearings are destroyed.` | B.1 p38：同左 | 逐项核对无差异（P6,P11 同旧版） | — |
| 8-r23 | 旧 p36/37：`The rpm is too high.`；处置 `In the case of adjustable drives : lower the rpm.` | B.1 p38：原因同左；处置 `In the case of adjustable drives : lower the rpm. If necessary change the drive.` | **B.1 处置末尾新增 `If necessary change the drive.`（必要时更换驱动装置）**；原因/P8 勾选同旧版 | 新增处置句 |
| 8-r24 | 旧 p36/37：`The viscosity is too high.` | B.1 p38：同左 | 逐项核对无差异（P8 同旧版） | — |
| 8-r25 | 旧 p36/37：`The specific weight of the medium is too high.` | B.1 p38：同左 | 逐项核对无差异（P8 同旧版） | — |
| 8-r26 | 旧 p36/37：`The stuffing box is incorrectly tightened.`；处置 `Service stuffing box according to page 7.4, if necessary renew worn shaft.` | B.1 p38：同左（措辞、`page 7.4` 均未改） | 原因/处置/P8,P11 无差异；**B.1 §7.4 实际是 `7.4 Shaft Sealing through Single Mechanical Seal`（PDF p33–35 / 印刷页 39–41），仍不是填料函维护页** | `page 7.4` 疑点在 B.1 仍未修正 |
| 8-r27 | 旧 p36/37：`The packing is not suited to the liquid medium.` | B.1 p38：同左 | 逐项核对无差异（P11 同旧版） | — |
| 8-r28 | 旧 p36/37：`Mechanical seal : rotation is incorrect.` | B.1 p38：`Mechanical seal: rotation is incorrect.` | 仅冒号前空格差异；原因/处置/P2,P11 同旧版 | — |
| 8-r29 | 旧 p36/37：`Mechanical seal : mechanical seal and mating ring have failed.` | B.1 p38：`Mechanical seal: mechanical seal and mating ring have failed.` | 仅冒号前空格差异；原因/处置/P11 同旧版 | — |
| 8-r30 | 旧 p36/37：`Mechanical seal : elastomers damaged, swollen or brittle.` | B.1 p38：`Mechanical seal: elastomers damaged, swollen or brittle.` | 仅冒号前空格差异；原因/处置/P11 同旧版 | — |

### 8.4 原表照录异常复核（对本轮任务 3 个复核点）

- **8-r11 轴封泄漏只在 P2–P5 勾选、P11 未勾选**：已在旧版 PDF p36 渲染图与矢量 X（90 个 X 全还原）核对，确认 P2、P3、P4、P5 有 X，P11 无 X；B.1 PDF p37 亦为 P2–P5、P11 无 X。**两版一致，照录，不补 X、不改 quote。**
- **8-r26 Remedy 写 `page 7.4`，与 §7.4 双端面机封缓冲液系统不符**：旧版 §7.4（PDF p32–33）确为 `Double Mechanical Seal in "back-to-back" Arrangement with Buffer Fluid System`，不是填料函维护；B.1 §7.4（PDF p33–35）为 `Shaft Sealing through Single Mechanical Seal`，也不是填料函维护。**旧版与 B.1 均未给出 `page 7.4` 对应的填料函维护步骤；原文照录，不改条目。**
- **8-r6 Remedy 末尾 `..`**：旧版 PDF p37 确为 `Possibly change stator material..`（双句点）；B.1 p37 为单句点 `.`。旧版异常属实；B.1 已修正。
- **8-r9 `turbulance` 拼写**：旧版 PDF p37 与 B.1 p37 均作 `turbulance`（非 `turbulence`）。旧版异常属实；B.1 未修正。
- **8-r7/8-r8 不在 P3/P4 勾选**：旧版 PDF p36 与 B.1 PDF p37 均确认：8-r7 为 P1,P7,P8,P9；8-r8 为 P1,P7,P8,P9,P10,P11；均未勾 P3/P4。**两版一致，照录。**

### 8.5 疑点与边界（收尾）

- **B.1 覆盖范围限制**：B.1 完整版只覆盖 `NM045BY - NM125BY....B.1`（7 个规格：045/053/063/076/090/105/125，具体以 B.1 文件范围为准）；不覆盖 NM015BY、NM021BY、NM031BY、NM038BY。NM038BY 只拿到 ManualsLib 预览（109 页，2018 版封面），未取得全文；Mingjie 的 220 页 NM038BY02S12B 是 2015 年、扫描正文、非 B.1，不能补作 B.1 核对。**因此本轮不能声称“B.1 全系列 11 个泵规格已逐行核对”；仅核对 NM045–NM125 B.1 的故障表。**
- **B.1 来源性质**：VNPUMPS360 是第三方泵销售/服务网站，非 NETZSCH 官方直链；文件内页有 NETZSCH Vietnam 联系信息（可能为区域副本）。作为版本差异核对材料可用；作为新主源仍需主审接受来源性质并确认是否覆盖全部型号。
- **B.1 故障表新增/遗留瑕疵**：8-r2 原因末尾双句点 `..`；8-r13 处置混入德文句后无空格接英文；8-r26 `page 7.4` 仍指向机械密封而非填料函；8-r9 `turbulance` 仍在；8-r16 删除“液体温度过低”语义；8-r20 新增 P11 勾选。以上均只记录，不自行统一、不改既有条目 quote。
- **德文 130 页旧版**：前文第 1.2 节已记 29 行、缺“不同轴”行；本轮未重复下载核对，B.1 对照只用英文 60 页旧版。
- **未解决疑点（交主审）**：
  1. 是否在未来把 NM045–NM125 的 B.1 作为独立分段主源/版本提示写入条目，还是维持旧 60 页主源并仅在手册摘录保留本节？
  2. 若未来采用 B.1：8-r16 是否删除低温语义、8-r20 是否纳入 P11、8-r13 德文句是否照录/翻译、8-r2 双句点是否照录，需主审定口径。
  3. NM038BY 的 B.1 全文（ManualsLib 109 页 2018 版）未取得；如需覆盖 NM038BY，需另找可完整下载的官方或可接受第三方全文。
  4. 8-r26 `page 7.4` 在两版均不符，仍需向厂家确认正确的填料函维护页；本轮不补造。
- **改动边界**：仅本手册文件追加第 8 节、共享施工单 A/C 区；未改第 1–7 节、未改任何 faults/catalog/unknown-trees/tests/README/SKILL/docs、未运行 git。
