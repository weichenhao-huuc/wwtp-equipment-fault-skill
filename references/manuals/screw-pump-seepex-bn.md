# SEEPEX BN 2-12S–17-12S 螺杆泵操作与装配说明书摘录（英文原文 + 项目中文翻译）

- 文档：`Not Binding Operating and Assembly Instruction — Progressive Cavity Pump`（封面 `Type BN 2-12S up to 17-12S`；内页正文写 `BN 2-12S up to 17-12S`）
- 编制 / 发布：SEEPEX（西派克，SEEPEX GmbH）
- 版本信息：封面 `Issue 26.06.2017`；PDF **86 页**；英文；各章页脚按内容分文件号（如 `OM.SAF.01EN`、`OM.DES.01e`、`OM.TED.XXe`、`OM.WTG.XXe`、`OM.REC.01e`、`OM.SCT.BN.S03EN`），**没有统一总文档号**；PDF 元数据创建 `2020-02-21`、修改 `2020-02-24`
- 主源 URL：https://azure-na-assets.contentstack.com/v3/assets/bltea0920168e0f3423/blt439738853b80573a/68541e84c70c918878b91478/bn-2-12s-up-to-17-12s-en.pdf
- 来源性质：**SEEPEX 原厂完整操作与装配说明书 PDF，托管于 SEEPEX 内容管理 CDN（azure-na-assets.contentstack.com）**；不是产品样本、报价单或摘要，也不是第三方转载。`seepex.com` 直链在本轮多次返回 429，故改用其官方发布资产 CDN 直链下载成功。
- 下载 / 摘录日期：2026-12-28
- 说明：本文件只摘录项目会引用的条文、安全门和故障章节，非全文。英文为 `quote` 原文；中文为**项目翻译**，不是 SEEPEX 官方中文版，仅供检索、追问、条目字段与现场沟通使用；安全与操作表述以英文原文为准。
- 覆盖边界：只收封面 `/ 内页` 标明的 **SEEPEX BN 2-12S、5-12S、10-12S、17-12S** 单螺杆泵（渐进容积泵/螺杆泵本体）。不并入 SEEPEX 其他系列（如 MD、CS、BTVE、料斗泵、SCT 其他型号段），不并入 NETZSCH NEMO NM BY 及其他品牌。手册第 5.2.1 节空间需求表另出现 `35-12S`、`52-12S`、`70-12S`，超出封面范围，见 A3 疑点，不据此扩 line 覆盖范围。

## 1. 手册卡与覆盖范围（A1）

### 1.1 封面与有效范围

- 封面原文：`Issue 26.06.2017`；`Not Binding Operating and Assembly Instruction`；`Progressive Cavity Pump`；`Type BN 2-12S up to 17-12S`（PDF 第 1 页）。
- 内页目录/正文提到 `BN 2-12S up to 17-12S`；手册未给出逐型号性能表。
- 第 5.2.1 节 `Space requirement for service and setting work on SCT pumps:` 表（PDF 第 21 页）列出：`2-12S / 300 mm`、`5-12S / 315 mm`、`10-12S / 350 mm`、`17-12S / 375 mm`、`35-12S / 430 mm`、`52-12S / 530 mm`、`70-12S / 530 mm`。其中前 4 个与封面一致；后 3 个超出封面范围，疑为同一 BN 平台共用模板，线覆盖范围只按封面/内页 4 个规格，不据此扩范围。
- 结构（第 2.3 节 `Constructive design`，PDF 第 15 页）：`ANT Drive`、`200 Lantern`、`307 Plug-in shaft`、`400 Coupling rod`、`SEA Shaft seal`、`500 Suction casing`、`600 Rotor`、`RTE Rotating unit`、`601 Stator`、`700 Pressure branch`。属于单螺杆渐进容积泵（rotor/stator），带插接轴、连杆、轴封、吸入腔、排出体；故障表同时列 `gland packing` 与 `mechanical seal` 两类轴封问题，说明配置按订货/铭牌区分，不能默认同一台两种都装。
- 泵规格与订单配置：`SEEPEX machines are individually configured. The machine is allocated to the operating and assembly instructions based on the commission no.`（第 1.3 节，PDF 第 9 页）。具体订单型号、级数、压力、材质、转速、功率、轴封型式按铭牌、commission no.、data sheet 与订货资料核对。

### 1.2 候选对比

1. **采用：SEEPEX BN 2-12S–17-12S 英文手册（本文件）** — 原厂完整 86 页 PDF，封面/内页系列与任务候选一致，第 8 章为 25 行 × 10 现象列故障矩阵，可直接还原 86 个 X；与 line 覆盖范围一致。
2. **未采用：任务单原给 `md-0015-24-up-to-012-24-en.pdf`** — 实际打开为 SEEPEX **MD 0015-24–012-24** 不锈钢设计说明书（163 页，英文），封面/型号并非 BN；虽第 8 章同为 25 行故障表，但系列不符，不能作为 BN 主源。
3. **仅作线索：ManualsLib `Seepex BN 2-12S` 二手页面** — 非原厂全文，未作为主源，也不引用其内容。

### 1.3 结论

- **建议主审转 active（有保留）**：来源为 SEEPEX 官方内容 CDN 的完整 86 页英文手册，第 8 章故障表可逐行核对；保留点为：①任务单所给链接实际是 MD 而非 BN，主审需确认采用 BN 2-12S–17-12S；②第 5.2.1 节表含 35/52/70-12S，超出封面范围；③故障表 r7 原因栏空白、r10 原因栏为操作指令、r1/r3 等原表勾选与直觉有差异，均照录；④所有技术参数均为 commission-specific，手册未给流量/压力/温度/粘度/含固率/功率数值，B 不得补数。

## 2. 工作原理与主要参数（第 2–3 章）

- 第 2.1 节 `General description`：`seepex pumps are members of the group of rotating displacement pumps.`；特征为转子/定子泵送元件的特殊配置与运动序列（PDF 第 15 页）。
- 第 2.2 节：`Sealing bands are produced through geometric design/contact of both conveying elements.`；`Sealing bands ensure a perfect fit between the suction and pressure side.`；结果包括 `Increased pump suction.`、`Higher pressure build-up independent of speed possible.`（PDF 第 15 页）。
- 第 3 章 `Technical data`（PDF 第 17 页，印刷页 11）全文只写：`3.1 Data sheet`、`3.2 Characteristic Curves`、`3.3 Declaration`，并注明 `Data sheet, characteristic curves and declarations are commission specific documents and not part of this not binding operating and assembly instruction.`
- **因此本手册没有给出统一的流量、压力、转速、功率、电压、介质温度范围、粘度范围、密度/比重、含固率/颗粒上限、防护等级、绝缘等级或噪声实测值**。现场必须查该台泵的 data sheet、characteristic curves、declaration、铭牌与 commission no.；不得从本手册或 SEEPEX 其他系列推算，也不得套用 NETZSCH NM BY 或 BN 10-6L、BN 52-6LS 的数值。

## 3. 安全门与强制条款（原文摘录）

### 3.1 使用范围与禁止

- 第 1.3 节 `Designated use`（PDF 第 9 页）：`Use the machine only for conveying media in accordance with the technical data`；`Use the machine only within the performance data as specified in the technical data`；`Use the machine only in commercial and industrial areas`；`Do not use the machine in explosive areas`。
- 第 1.4 节 `Foreseeable misuse`：`Operating the machine outside of the performance data specified in the technical data`、`Operating the machine without safety and protection devices`、`Mechanical or electrical bypassing of machines or machine parts`、`Use of parts other than the original parts`、`Operating the machine in explosive areas` 均列为不当使用（PDF 第 9 页）。
- 第 6.3.2 节 `Pressure in the suction and pressure connection`（PDF 第 26 页）：`Maintain pressure in the suction connection in accordance with the technical data`；并建议安装充油接点压力表监测并停泵（`Recommendation: Assemble an oil-filled contact pressure gauge to monitor and deactivate the pump.`）。手册没有给出具体吸入口/出口压力数值。
- 故障表第 8 行原因 `Pressure head too great.` 的处置为 `Check pressure head with pressure gauge, reduce pressure head by using larger pressure pipe crossed section or shortening the pressure pipe.`（PDF 第 31 页）。手册无“超过多少 bar 立即停机”数值。

### 3.2 停机、泄压、断电与防重启

- 第 1.7 节（PDF 第 13 页）：`Do not work on the machine or plant unless it is at a standstill and de-pressurised.`；`Switch off the main switch and pull out the power plug before starting work on live components.`；`Secure the machine against recommissioning.`；`On completion of all work, attach all safety and protective devices and make sure they are functioning.`
- 第 7.1 节（PDF 第 29 页）：`Disconnect pump from all sources of energy.`；`Secure electrical connections against restarting.`
- 第 6.4.2 节（PDF 第 27 页）：`Disconnect motor from all sources of energy.`；`Secure electrical connections against restarting.`

### 3.3 防护、PPE 与热表面/运动部件

- 第 1.8 节（PDF 第 13 页）：安全鞋（`Work in the area of the machine`）、护目镜（`Work on the machine during which parts may be ejected at speed and parts may be pressurised`）、防护手套（`Possible contact with aggressive media, hot surfaces or sharp edges`）、耳罩（`Sustained sound pressure level > C 75 dB (A)`）、安全帽（`Work with suspended loads and overhead work`）、防护服（`Possible contact with aggressive media`）。`75 dB (A)` 是手册给出的耳罩使用参考线，不是故障噪声阈值。
- 第 1.9 节（PDF 第 14 页）：`Before commissioning, bolt SEEPEX machines to a suitable foundation to ensure stability.`；`Equip pump with a protective device`，目的为 `In order to prevent contact with hot surfaces` 与 `In order to prevent contact with moving parts`；`Use finger probe to check protective device.`
- 第 5.3 节（PDF 第 21–22 页）：`Assemble the pump tension-free.`；`Attach protective devices and make sure they are functioning.`

### 3.4 干运转与实际风险

- 第 6.3.1 节 `Avoid dry running of the pump`（PDF 第 26 页）：
  - `Dry running of the pump.` / `Malfunction and/or irreparable damage to the pump.` / `Fill the suction casing with liquid in order to lubricate the pumping elements.`
  - `High temperature between rotor and stator.` / `Stator material burned.` / `Complete failure of the pump.`
  - `Make sure that the suction-side conveying capacity does not cavitate.`
  - `If this cannot be guaranteed on the machine side, assemble a seepex dry running protection (TSE).`
- 故障表 8-r9 的处置同样写 `Dry running protection DRP.`（PDF 第 31 页）。手册正文用 `TSE`、故障表用 `DRP`，未说明两者是否完全同义；B 照原文分别引用，不自行扩写型号或安装参数。
- **手册没有给出允许干转时间、干转保护动作温度/延时、介质最低液位或灌泵量数值**。

### 3.5 吊装与运输

- 第 4.2.3 节（PDF 第 19 页）：`Use the lashing points (AP) for lifting divices.`（原文拼写 `divices` 照录）；`Note the centre of gravity (→ dimensional drawing, chapter 5.6).`
- 第 4.2 节警告：`Comply with the safety notes and transport notes on the packaging.`；`Use suitable means of transport, lifting devices and tools.`；`Use protective equipment.`
- 第 6.4.3 节（PDF 第 28 页）：`Risk of pump tipping or falling.`；`Support the drive unit to guarantee stability.`

### 3.6 维护周期

- 第 7.2 节（PDF 第 29 页）：万向节使用 `seepex special grease`，换脂周期 `10000 h`；`Type and filling quantities are commission specific information.`
- 第 7.3 节 `Inspection`（PDF 第 30 页）：`Joints — Every 10,000 operating hours — Renew joint grease`；`Stator — Every week — Visual check for leaks`；`Shaft seal — Every week — Visual check for leaks`；`Drive unit — Every 3000 operating hours, at least every 6 months — Comply with manufacturer's documentation`。
- 第 7.2.1 节：`Exclusively use seepex special grease.`，其他油脂会导致万向节或泵故障/不可修复损坏。

### 3.7 手册缺项（B 条目需按项目通用安全门补齐并注明“手册未给”）

- 手册未使用 LOTO 术语，但第 1.7 节给出停机、泄压、断主开关、拔电源插头、防重启的等效要求；第 7.1 节再次要求断开全部能源并防重启。
- 手册未给受限空间、动火、洗眼器/应急淋浴、化学品围堰、H2S/沼气检测等条款。
- 手册未给允许干转时间、吸入口最低压力、出口最高压力、介质温度/粘度/含固率/粒径限值、电机绝缘/防护等级、轴承温度/振动烈度/噪声故障阈值、传感器配置；不得套用其他品牌或其他 SEEPEX 系列数值。

## 4. 故障排查章节（第 8 章，PDF 第 31–32 页 / 印刷页 25–26）

### 4.1 章节结构、读表规则与异常

- 章节：`8 Malfunctions, causes, rectification`；页脚 `B / 11.09.2007`、`OM.REC.01e`、`Blatt 1 (2)` / `2 (2)`；第 1 页为 PDF 第 31 页（印刷页 25），第 2 页为 PDF 第 32 页（印刷页 26）。
- 阅读说明：`Refer to technical data (chapter 3.) for application range of the pump.`（PDF 第 31 页）。表头三列：`Malfunction`（10 个现象列，竖排）、`Causes`、`Rectification`。
- 原表为“10 个现象列 × 25 条原因行”矩阵；本项目按原表从上到下编号 `8-r1`–`8-r25`。X 用矢量线绘制，文本抽取会丢失，已用 PyMuPDF 逐页提取 X 坐标并与 10 列 x 坐标核对，同时逐页渲染核对：**共 86 个 X（第 1 页 35 个 + 第 2 页 51 个）**。
- **原表异常（照录，不自行补造/改勾选）**：
  1. **8-r7 原因栏为空白**；`Avoid air bubbles in the conveying product.` 位于 `Rectification`（纠正）栏，X 在 P2、P3。B 条目应写“原表原因栏空白，纠正栏为……”；不得把纠正句直接改写成原因。
  2. **8-r10 原因栏为 `Check coupling.`**（操作指令而非原因），纠正栏为 `If necessary, move pump in relation to drive, check wear on coupling gear, re-adjust coupling if necessary.`；X 在 P7、P8。
  3. **8-r1** `Static friction between stator/rotor too great.` 的 X 在 P5、P8、**P10**（轴封泄漏）；按原表照录，不凭直觉去掉 P10。
  4. **8-r3** `Suction pipe or shaft seal leaking.` 同时勾 P1、P2、P3、P6、P7，但**未勾 P10**；照录。
  5. 第 5.2.1 节表含 35/52/70-12S，超出封面范围，见第 5 节。

### 4.2 10 个现象列（原表从左到右 P1–P10）

| 列号 | 原文故障现象（quote） | 项目翻译 |
|---|---|---|
| P1 | `Pump is not sucking` | 泵不吸入/吸不上料 |
| P2 | `Pump pumping unevenly` | 泵输送不均匀/流量脉动 |
| P3 | `Conveying capacity is not achieved` | 达不到输送能力/流量不足 |
| P4 | `Pressure head is not reached` | 达不到压力头/压力不足 |
| P5 | `Pump does not start up` | 泵不能启动 |
| P6 | `Pump seized / pump does not pump` | 泵卡死/泵不输送 |
| P7 | `Pump is loud when running` | 泵运行噪声大 |
| P8 | `Motor gets too hot` | 电机过热 |
| P9 | `Premature stator wear` | 定子过早磨损 |
| P10 | `Shaft seal is leaky` | 轴封泄漏 |

### 4.3 A2 故障表逐行清单（25 行；quote 为原表逐行原文）

> 说明：PDF 文本层的跨行断词连字符（如 `sta-tor`、`rota-tion`、`permit-ted`）在 quote 中按页面视觉文本还原为完整单词（`stator`、`rotation`、`permitted`），未改动词句；逐行 quote 均可由页面图核对。

| cause_key | 页 | 原文原因（quote） | 项目翻译（原因） | 勾选现象列（X） | 原文纠正（Rectification，quote） | 项目翻译（纠正） | 原表说明 |
|---|---|---|---|---|---|---|---|
| 8-r1 | PDF p31 / 印25 | `Static friction between stator/rotor too great.` | 定子/转子间静摩擦过大 | P5、P8、P10 | `Apply lubricant (liquid soap) between stator and rotor.` | 在定子与转子之间施加润滑剂（液体皂） | 第 1 页原因行 1；原表 P10 也勾选，照录 |
| 8-r2 | PDF p31 / 印25 | `Incorrect direction of rotation.` | 旋转方向错误 | P1 | `Check direction of rotation and swap over motor connections if necessary.` | 检查转向，必要时对调电机接线 | 第 1 页原因行 2 |
| 8-r3 | PDF p31 / 印25 | `Suction pipe or shaft seal leaking.` | 吸入管或轴封泄漏 | P1、P2、P3、P6、P7 | `Eliminate leaks.` | 消除泄漏 | 第 1 页原因行 3；原表未勾 P10，照录 |
| 8-r4 | PDF p31 / 印25 | `Suction head too great.` | 吸入高度/吸程过大 | P1、P2、P3、P7 | `Check the suction head, if necessary increase pipe cross section on suction pipe and use a larger filter, open suction-side valve fully.` | 检查吸程；必要时增大吸入管截面积、使用更大过滤器、全开吸入侧阀门 | 第 1 页原因行 4 |
| 8-r5 | PDF p31 / 印25 | `Viscosity of conveying product too great.` | 输送介质粘度过大 | P1、P2、P3 | `Check/adapt (data sheet).` | 对照数据表检查/调整 | 第 1 页原因行 5 |
| 8-r6 | PDF p31 / 印25 | `Pump rotation speed incorrect.` | 泵转速不正确 | P3、P5、P8 | `Correct rotation speed (data sheet).` | 按数据表校正转速 | 第 1 页原因行 6 |
| 8-r7 | PDF p31 / 印25 | **（原表原因栏空白）** | **（原因栏空白）** | P2、P3 | `Avoid air bubbles in the conveying product.` | 避免输送介质夹带气泡 | 第 1 页原因行 7；原因栏空白，纠正栏为气泡句，照录 |
| 8-r8 | PDF p31 / 印25 | `Pressure head too great.` | 压力头/出口压力过大 | P3、P5、P6、P8、P9 | `Check pressure head with pressure gauge, reduce pressure head by using larger pressure pipe crossed section or shortening the pressure pipe.` | 用压力表检查压力头；通过增大压力管截面积或缩短压力管来降低压力头 | 第 1 页原因行 8；原文 `crossed section` 照录 |
| 8-r9 | PDF p31 / 印25 | `Pump running partially/ completely dry.` | 泵部分/完全干运转 | P1、P2、P3、P6、P9 | `Check there is adequate conveying product available on the suction side. Dry running protection DRP.` | 检查吸入侧有足够输送介质；设置干运转保护 DRP | 第 1 页原因行 9 |
| 8-r10 | PDF p31 / 印25 | `Check coupling.` | 检查联轴器（原文为操作指令） | P7、P8 | `If necessary, move pump in relation to drive, check wear on coupling gear, re-adjust coupling if necessary.` | 必要时相对驱动机移动泵体，检查联轴器齿磨损，必要时重新校正联轴器 | 第 1 页原因行 10；原因栏是操作指令，照录 |
| 8-r11 | PDF p31 / 印25 | `Rotation speed too low.` | 转速过低 | P1、P3 | `Increase rotation speed for low-viscosity media/large suction volume.` | 对低粘度介质/大吸入量工况提高转速 | 第 1 页原因行 11 |
| 8-r12 | PDF p32 / 印26 | `Rotation speed too high.` | 转速过高 | P1、P2、P7 | `Reduce rotation speed for high-viscosity media, risk of cavitation.` | 对高粘度介质降低转速，存在汽蚀风险 | 第 2 页原因行 1（总行 12） |
| 8-r13 | PDF p32 / 印26 | `Joint play too large.` | 万向节间隙过大 | P7 | `Check mounting of coupling rod bushing.` | 检查连杆衬套的安装 | 第 2 页原因行 2（总行 13） |
| 8-r14 | PDF p32 / 印26 | `Foreign objects in pump.` | 泵内有异物 | P1、P3、P5、P6、P9 | `Dismantle pump, remove foreign bodies, replace defective parts.` | 拆泵清除异物，更换损坏件 | 第 2 页原因行 3（总行 14） |
| 8-r15 | PDF p32 / 印26 | `Stator/rotor worn.` | 定子/转子磨损 | P1、P3、P4、P6 | `Dismantle pump and renew defective parts.` | 拆泵并更换损坏件 | 第 2 页原因行 4（总行 15） |
| 8-r16 | PDF p32 / 印26 | `Joint parts worn.` | 万向节零件磨损 | P1、P3、P6、P7 | `Renew joint parts, use seepex pin joint grease.` | 更换万向节零件，使用 seepex 销式万向节润滑脂 | 第 2 页原因行 5（总行 16） |
| 8-r17 | PDF p32 / 印26 | `Suction pipe blocked.` | 吸入管堵塞 | P1、P3、P6、P9 | `Clean the suction pipe.` | 清理吸入管 | 第 2 页原因行 6（总行 17） |
| 8-r18 | PDF p32 / 印26 | `Temperature of pumping liquid too high.` | 输送液体温度过高 | P1、P5、P6、P8、P9 | `Check temperature, use an undersize rotor.` | 检查温度，使用缩小尺寸转子 | 第 2 页原因行 7（总行 18） |
| 8-r19 | PDF p32 / 印26 | `Gland packing too firm/ worn.` | 填料函过紧/填料磨损 | P1、P3、P5、P8、P10 | `Loosen packing gland or tighten. Renew unusable packing rings.` | 松开或收紧填料压盖；更换不可用填料环 | 第 2 页原因行 8（总行 19） |
| 8-r20 | PDF p32 / 印26 | `Solid content and/or grain size too great.` | 含固率和/或颗粒尺寸过大 | P1、P5、P6、P9 | `Reduce pump speed, install screen with permitted mesh width. Increase liquid proportion.` | 降低泵转速，安装允许网孔的滤网；提高液体比例 | 第 2 页原因行 9（总行 20） |
| 8-r21 | PDF p32 / 印26 | `Sedimentation/gumming of solids when pump stationary.` | 泵静止时固体沉积/结胶 | P1、P5、P9、P10 | `Rinse through and clean the pump immediately.` | 立即冲洗并清理泵 | 第 2 页原因行 10（总行 21）；原表 X 在 P1、P5、P9、P10 |
| 8-r22 | PDF p32 / 印26 | `Conveying product hardens when the temperature drops below a certain limit.` | 温度低于某限值时输送介质硬化 | P1、P5、P6、P9、P10 | `Heat the pump.` | 加热泵 | 第 2 页原因行 11（总行 22） |
| 8-r23 | PDF p32 / 印26 | `Stator swollen and unable to withstand conveying product.` | 定子溶胀且不能耐受输送介质 | P5、P6、P8、P9 | `Select a suitable stator material, use an undersize rotor.` | 选用合适定子材质，使用缩小尺寸转子 | 第 2 页原因行 12（总行 23） |
| 8-r24 | PDF p32 / 印26 | `Bearings in pump drive housing or drive unit defective.` | 泵传动箱或驱动装置内轴承损坏 | P7、P10 | `Renew bearings.` | 更换轴承 | 第 2 页原因行 13（总行 24）；原表同时勾 P10，照录 |
| 8-r25 | PDF p32 / 印26 | `Mechanical seal defective.` | 机械密封损坏 | P10 | `Check sliprings and O-rings for wear/resistance, renew if necessary.` | 检查密封环与 O 形圈的磨损/耐介质性，必要时更换 | 第 2 页原因行 14（总行 25）；原文 `sliprings` 照录 |

### 4.4 原表脚注/附注

- 原故障表没有脚注、没有型号限定星号，也没有数字故障代码/报警代码表。
- 全表 25 行全部有原因/纠正文本，唯一空白原因是 8-r7；r10 原因栏是操作指令而非原因；两者均不得自行补造。
- 轴封相关原因共有 r3（吸入管或轴封泄漏）、r19（填料过紧/磨损）、r25（机械密封损坏）；r3 未勾 P10、r19/r25 勾 P10，B 条目需按原表列归属，不得把三者合并成一条笼统“轴封漏”。
- 设备实际装填料函还是机械密封，手册没有配置表；B 只能问现场可观察的泄漏部位/轴封外观或查铭牌，不把“有没有填料函”当型号判定问题。

## 5. 差异、现场检查要点与疑点（A3）

### 5.1 与 NETZSCH NEMO NM BY 的边界差异

- 品牌/系列不同：本 line 为 SEEPEX BN 2-12S–17-12S；NM BY 为 NETZSCH NEMO NM BY，两者不能互引故障表、阈值或案例。
- 故障表结构不同：NM BY 为 11 现象 × 30 行 × 90 个 X；BN 为 10 现象 × 25 行 × 86 个 X。BN 没有独立的“泵不再启动/驱动过载/流量不稳定/转子寿命短”等列名，而是用 P1–P10 的 10 列。
- 相同/相近原因用词不同：BN 的 `Stator/rotor worn.` 合并定/转子磨损，NM BY 分列 `定子磨损`、`转子磨损`；BN 的 `Stator swollen...` 对应 NM BY 的“定子溶胀”；BN 的 `Mechanical seal defective.` 合并机封问题，NM BY 分列动环/配对环失效、弹性体损坏、转向错误等。
- 数值口径不同：本标准手册技术数据全部 commission-specific，无统一压力/温度/粘度/含固率数值；不得把 NM BY 的 6/10 bar、T4 100 °C 等搬来 BN，也不得把 BN 示例数据（如 BN 10-6L 论文的 2.5 m 吸程、2–5% 含固率）当 BN 2-12S–17-12S 阈值。

### 5.2 现场检查要点（按手册）

- 先核对铭牌、commission no.、data sheet；确认是否在封面 4 个规格内、轴封型式和介质参数。
- 查吸入侧：吸程是否过大（r4）、吸入管是否堵塞（r17）、阀是否全开、过滤器是否过大/堵塞、是否夹气（r7）、是否缺料干转（r9）。
- 查介质：粘度（r5）、含固率/颗粒尺寸（r20）、温度过高（r18）或低温硬化（r22）、静止沉积/结胶（r21）。
- 查压力/转速/转向：压力头是否过大（r8）、转速过高/过低（r6/r11/r12）、转向（r2）。
- 查转动/传动：盘车是否卡死、联轴器/万向节（r10/r13/r16）、是否泵内异物（r14）、轴承（r24）。
- 查定/转子与轴封：拆检磨损（r15）、干转/定子溶胀（r9/r23）、填料（r19）、机械密封（r25）、轴封或吸入管漏（r3）。
- 所有拆检前按第 3.2 节停机、泄压、断电、防重启；不得用“点动试一下干转多久会坏”来验证。

### 5.3 与 `references/unknown-trees/screw-pump.yaml` 对照

- 现有通用树把入口分为 `low_flow`、`no_run`、`leak`、`noise` 等，能覆盖 BN 的 P1/P2/P3/P4/P5/P6/P7/P10 大部分现场说法；但没有独立的“定子过早磨损”（P9）和“电机过热”（P8）一级入口，也缺少“输送介质夹气/气泡”“静止沉积/结胶”“低温硬化”“定子溶胀”等 BN 手册明确列出的分支。
- 本轮只做 A+C，不改树；以上缺口记录，由主审决定是否在 B 条目或后续树修订中处理。

### 5.4 未解决疑点（交主审）

1. **任务单原给链接实际为 MD 0015-24–012-24，不是 BN**；本 line 采用 SEEPEX 官方内容 CDN 的 BN 2-12S–17-12S 英文手册，请主审确认此替换与来源性质可接受。
2. **5.2.1 节表含 35-12S/52-12S/70-12S**，超出封面 2-12S–17-12S；本 line 是否只按封面 4 个规格收，请主审定。
3. **8-r7 原因栏空白**，仅纠正栏有 `Avoid air bubbles in the conveying product.`；B 是否允许以纠正栏反推原因、是否保留“原表原因栏空白”，请主审定。
4. **8-r10 原因栏为 `Check coupling.`**（操作指令）；B 是否照录并作为原因处理，请主审定。
5. **8-r1 原表勾 P10、8-r24 原表勾 P10** 与直觉不符（静摩擦/轴承损坏 → 轴封泄漏），已按 PDF 矢量 X 和渲染图核对确认，照录；B 是否照原表或加注疑点，请主审定。
6. **r18 高温用 undersize rotor、r23 溶胀用 undersize rotor**：这是手册原文处置，但没有给出温度限值或尺寸值；B 不能补数值。
7. **“undersize rotor”/“undersize stator” 的尺寸、材质、型号**手册未给，按订单/厂家；不得自行换算。
8. **噪声 75 dB(A)** 是耳罩使用参考线，不是故障阈值；手册无振动/轴承温度阈值。
9. **TSE 与 DRP 缩写并存**：正文用 TSE，故障表 r9 用 DRP；B 引用时照原文，不自行统一成某具体型号或安装参数。
10. **中文翻译**为项目翻译，不是官方中文版；B 条目 `quote` 用英文原文，中文进 `fix/confirm` 时需标明项目翻译。

## 6. 来源与抓取核对

- 主源 PDF：`bn-2-12s-up-to-17-12s-en.pdf`；HTTP 下载成功，86 页，5,467,055 bytes；PDF 元数据创建 `2020-02-21`、修改 `2020-02-24`；封面 `Issue 26.06.2017`。
- 任务单原给 PDF：`md-0015-24-up-to-012-24-en.pdf`；实际为 `Type MD 0015-24 up to 012-24 Stainless steel design`，163 页，英文；不作为本 line 主源。
- 故障表核对：PDF 第 31–32 页渲染为 200 dpi 图并与 PyMuPDF 坐标逐格核对；25 行、10 列、86 个 X（35+51）。
- 本文件仅新增手册摘录；未改动 faults、catalog、unknown-trees、tests、README、SKILL、docs，未运行 git。