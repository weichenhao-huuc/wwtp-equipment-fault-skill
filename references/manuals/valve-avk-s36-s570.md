# AVK S36 / S570 弹性座封楔式闸阀 Installation, Operation and Maintenance Manual 摘录（rev. 1，2020-03-05）

- 文档：`Installation, Operation and Maintenance Manual — AVK Wedge Gate Valve for Water and Wastewater S36 and S570`（Original version）
- 厂家：AVK Holding A/S / AVK Group A/S
- 文档号 / 版本 / 日期：手册本身无独立文档号；封面落款 `Based on AVK-Tech form no. 04.186, rev 4, 27-Jan-2020`；`Copyright © AVK Holding A/S, original version, rev. 1, 05-Mar-2020`
- 页数：14 页 PDF（`Page 1 of 14`–`Page 14 of 14`，无缺页）
- 语言：英文
- 原文链接：https://files.avkvalves.com/updated-ftp/downloads/avk%20gate%20valves%20s36_s570_iom%20manual_448445.pdf
- 来源性质：AVK 官方文档站 `files.avkvalves.com` 直链的原版 PDF（非第三方文库/样本/报价单）
- 本地副本：`C:\Users\31315\AppData\Local\Temp\avk_s36\avk_s36_s570_iom_448445.pdf`；逐页文本 `...\avk_s36_s570_iom_448445.txt`；重点页图 `page9.png`、`page10.png`、`page11.png`、`page12.png`、`page13.png`、`page14.png`
- 摘录日期：2026-12-29
- 说明：本文件只摘录项目会引用的范围、限值、安全门和故障表，非全文。只收 **AVK / S36 与 S570 弹性座封楔式闸阀** 一个厂家一个系列；不并入 `valve-hugong-hd741h`（上海沪工 HD741H 液动止回蝶阀）、AVK 其他闸阀系列（06/30、54、715、45/55、01/02/06/12/15/18/20/21/26/32/33/38/50/55/636/638 等）、其他厂家闸阀/蝶阀/止回阀、气动/电动/液动执行器及闸门/启闭机。

## 0. 选型结论与候选对比（A1 结论，先看）

**结论：采用 AVK 官方 PDF《Installation, Operation and Maintenance Manual — AVK Wedge Gate Valve for Water and Wastewater S36 and S570》（14 页，rev. 1，05-Mar-2020）作为唯一主源；line id `valve-avk-s36-s570`，设备类 `gate-valve`（阀门（闸阀/蝶阀/止回阀）），系列为 S36 与 S570 弹性座封楔式闸阀。**

理由：
- AVK 官方文档站直链，原版英文，14 页完整；第 13 节 `Trouble Shooting` 位于第 14 页，列出 6 组 `Symptom / Cause / Cure`，覆盖外部泄漏（阀杆/填料法兰、阀盖与阀体、管道连接、承插/插口连接）和操作困难（楔形螺母或推力轴承磨损、内件结垢）共 6 条原因，满足“完整手册 + 独立故障表”门槛。
- 手册第 9/10 页表格覆盖 S36/S570 DN80–DN750、AS/NZS 2638.2、饮用水/污水/不含烃类中性液体，结构与 `valve-hugong-hd741h` 液动止回蝶阀完全不同；不得互套故障、阈值、结构或执行机构。
- 风险：①手册故障表无“关不严/内漏”“流量不足”“执行器不动作/无信号”“振动/水锤/噪声”等条目，不能补造；②11.2.2 第 12 步的阀盖螺栓 `40–50 Nm` 未按 DN 分列，但图 3 标 `DN80-400`，DN≥450 另有图 4 与不同零件序号，B 不得直接把 40–50 Nm 说成全系列通用；③11.2.1 有“全开状态下可带压更换上部阀杆密封”的特殊条款，与 §11.2 总 WARNING 的隔离/泄压/排空要求并存，B 只能记录特殊条款原文，现场步骤必须以隔离、泄压、排空、LOTO 为先，不写成通用步骤；④手册不含执行器/齿轮箱/手轮的内部排故，不能添加。

候选对比：

| 候选 | 资料性质 | 优点 | 缺什么/为什么不选 |
|---|---|---|---|
| **AVK S36/S570 IOM（14 页，rev. 1，05-Mar-2020，官方 `files.avkvalves.com`）** | AVK 官方原版完整手册 | 官方直链、14 页完整、第 13 节 6 组故障表、安装/操作/维护/特殊带压条款齐全 | 无执行器故障表；无内漏/流量不足/异响条目；11.2.2 扭矩适用 DN 和图 3/图 4 零件序号存在缺口（见 A3） |
| **AVK 其他通用闸阀 IOM（如 `gate_valves_water mi_245076.pdf`、Series 55/25/45/65/66 手册）** | 其他 AVK 系列或通用闸阀手册 | 可交叉核对 AVK 闸阀结构、材质、维护口径 | 不是 S36/S570；故障表条目/扭矩/结构不同，不并入、不替代主源 quote |
| **AVK 中国 S36 样本/产品页/软密封闸阀样本** | 产品样本/宣传资料 | 可核对 S36 名称、DN/连接/材质背景 | 无独立 Troubleshooting 故障表，不能当手册；非本 14 页官方 IOM |
| **AVK InterLink 客户故事/项目新闻** | 厂家杂志/项目报道 | 可了解供水/污水项目使用 AVK 阀门背景 | 不是 S36/S570 故障维修案例；不具“具体厂/机+现象+检查原因+处置结果”四要素 |
| **采购/中标公告、经销商报价、文库文档、通用闸阀故障文** | 采购公告/商业页面/非原厂资料 | 只能证明在役或采购需求 | 无完整故障事件/检查原因/验收结果，或为其他系列/其他厂家，只作 C3 边界 |

## 1. 范围、结构、型号与主要参数（A1 手册卡）

### 1.1 设备类型与结构（§1、§6，PDF 第 1、7 页；§9、§11，第 9–12 页）

- 设备类型：`conventional, resilient seated gate valves`（常规弹性座封楔式闸阀）；开启/关闭时闸板（楔形阀瓣）垂直于流向移动。
- 原文（§6）：“The S36 and S570 are conventional, resilient seated gate valves where the obturator is a gate that moves perpendicular to the flow when opening and closing the valve.”
- 密封/阀瓣：“The wedge is completely encapsulated in rubber which provides the soft seal.”（楔形阀瓣整体橡胶包覆，提供软密封）
- 阀杆：“The stem is non-rising with a thrust bearing embedded in the bonnet of the valve.”（暗杆，阀盖内嵌推力轴承；本手册正文按暗杆描述，未给出明杆结构）
- 推力轴承：“The bearing on the small sizes consists of a copper alloy thrust collar, while the large sizes use a stack of stainless steel washers covered with a layer of PTFE coated bronze.”（小规格为铜合金推力环；大规格为不锈钢垫片堆叠、表面覆 PTFE 涂层青铜层）
- 阀瓣螺母：“The copper alloy wedge nut is fixed to the wedge and transfers the operating forces between wedge and stem.”（铜合金楔形螺母固定在闸板上，在阀杆与闸板之间传递操作力）
- 最大压差：“Maximum differential pressure and system pressure are identical.”（最大压差与系统压力相同）
- 连接/驱动：S570 端部连接包括 `flanged, socket, combined flange/socket and spigot`；S36 配 `PE100 SDR11 pipe`；驱动方式包括 `stem cap, hand-wheel, gearbox or electrical actuator`（§11.1 还写 `ring key and bar, tee key, handwheel, gearbox or electric/hydraulic actuation`）。S570 DN≥450 可选整体旁通阀。
- 结构件（剖视图/零件表，PDF 第 2–5、11、13 页）：上阀杆/阀盖/阀体/推力轴承/径向轴承/阀杆 O 形圈/楔形阀瓣（橡胶包覆+固定楔形螺母）/阀盖垫片/阀盖螺栓（热熔胶封闭）/旁通阀（DN≥450 可选）等。DN≤400 为第 4 页图 3 + 第 5 页 §4 零件表；DN≥450 为第 2 页图 1 + 第 3 页 §2 零件表；第 11 页图 2 分 `DN80-400` 左图与 `DN≥450` 右图；第 13 页图 4 为 `Upper stem components DN≥450`。

### 1.2 覆盖范围与边界

- 标准/介质：按 `AS/NZS 2638.2` 设计；用于饮用水、污水处理或其他不含烃类的中性液体（原文 `drinking water, wastewater or other neutral liquids free of hydrocarbons`）。
- 规格：手册第 9 页法兰螺栓表与第 10 页全开-全关圈数表列出的 DN 范围为 DN80–750（80、100、150、200、225、250、300、375、400、450、500、600、750）；手册正文未另列“DN80–DN750”的型号矩阵或压力-口径对应表，具体 DN、PN、端部连接、驱动方式按铭牌/合同与手册图样核对，不推算手册未列子型号。
- 端部连接：S36 为 PE100 SDR11 管端；S570 为法兰、承插、法兰/承插组合、插口。具体 DN、PN、连接形式、驱动方式按铭牌/合同与手册图样核对，不推算手册未列子型号。
- 不并入：上海沪工 HD741H 液动止回蝶阀（`valve-hugong-hd741h`）及其他厂家闸阀/蝶阀/止回阀；AVK 其他系列（06/30、54、715、45/55、01/02/06/12/15/18/20/21/26/32/33/38/50/55/636/638 等）；AVK 715 等气动/电动/液动执行器故障表；闸门/启闭机、调节阀、减压阀、电磁阀、水泵控制阀。
- 本手册不含执行器/齿轮箱/手轮内部元件的故障表；执行机构排故不得写进本 line。

### 1.3 安装、操作、维护与限值（按手册原文）

**设计/使用限值（§9，PDF 第 9 页；§1，第 1 页）：**
- `Max. temperature 70°C`；`Max. operating pressure 16 bar`；`Max. test pressure 24 bar`；`Max. flow speed 5 m/s`。（§9，PDF 第 9 页）
- 禁止用于节流（throttling）：“Do not use for throttling service as this will greatly reduce the lifetime of the main seal”。
- 闸阀全寿命操作次数有限，不适合每日多次启闭；“If installed anyway, regular replacement of stem nuts and thrust bearings must be anticipated.”
- 冻结环境：除非保持足够流量或采取其他防冻保护，否则不得用于可能结冰的场合。
- 介质：不得用于腐蚀性或溶解性介质；饮用水阀门配 EPDM 密封，不得用于任何烃类（汽油、煤油、柴油等）。
- 承插/插口（push-on）连接不能承受纵向应力，必须设置纵向支撑。
- 安装位置：不得安装在三通、弯头或其他不规则管件下游 `5 pipe diameters` 以内，否则可能在阀内产生湍流和汽化，降低性能与寿命。
- 必须保持在压力、温度等设计限值内。

**安装/试车（§9，PDF 第 9–10 页；§8，第 7–8 页）：**
- 安装前隔离、泄压、排空所有带压管线；检查阀门是否与工况限值相符；检查阀座、端部连接清洁；吊装只用吊耳、吊环螺母或绕阀体的吊带；不得吊手轮、旁通阀或其他附件。
- 阀门可任意方向安装；最有效自清洁位置为阀杆竖直向上、与流向水平（`with the stem pointing vertically upwards and horizontal to flow`）。
- 法兰：相邻法兰平行，间距能容纳阀门面到面尺寸且不产生过大应力；不得用阀体/法兰螺栓把错位管道硬拉在一起；螺栓先松装，再按图 1 对角交叉顺序分次拧紧，最终扭矩按垫片供应商或澳大利亚水务标准 `WSA109` 推荐值。
- 法兰螺栓规格/数量表（PDF 第 9 页，原文表；AS 4087 Fig. B5 / AS 2129 table E）：DN80 M16×4 / M16×4；DN100 M16×4 / M16×8；DN150 M16×8 / M20×8；DN200 M16×8 / M20×8；DN225 M16×8 / M20×12；DN250 M16×8 / M20×12；DN300 M20×12 / M24×12；DN375 M24×12 / M24×12；DN400 M24×12 / M24×12；DN450 M24×12 / M24×16；DN500 M24×16 / M24×16；DN600 M27×16 / M30×16；DN750 M30×20 / M33×20。
- 承插：按管材厂家建议安装；安装前核对管外径与阀承口内径，确认垫片已正确就位。
- 插口：通过焊接或卡箍连接；焊接工艺按管材厂家规范；卡箍选型咨询 AVK 代表。
- 手册未给出安装后的打压/全开-全关泄漏检查步骤（只在 §9 写 `Max. test pressure 24 bar` 和安装前核查工况限值）；B 不得把其他阀门手册的“安装后打压检漏”步骤写入本 line。
- 到货/储存：卸货轻放，不得跌落；检查规格、压力等级、启闭方向、端部连接和颜色；检查涂层、密封面、阀杆弯曲、裂纹、螺栓松动、缺件；储存干燥阴凉、避免阳光直射及腐蚀性气氛，橡胶密封不得受压；安装前在安装位置做一次全开-全关循环。
- 干态关闭注意（§9 NOTE）：干燥条件下低扭矩关闭且阀门约束不足时，楔形阀瓣底部可能出现小气隙；这是为橡胶全压缩留的间隙，管线介质润滑后橡胶完全压缩即可关严；不得把“干态小气隙”直接判为内漏。

**操作（§11.1，PDF 第 10 页）：**
- 操作方向：阀杆帽/手轮上红色标识为顺时针关（`clockwise-to-close (CC)`），白色标识为逆时针关（`anti-clockwise-to-close (ACC)`）。
- 操作扭矩在 AS/NZS 2638.2 最大操作扭矩 MOT 范围内；不得过扭矩。
- 全开-全关近似圈数（PDF 第 10 页表）：DN80=4.5；100=5.5；150=6；200=7；225=7.5；250=8；300=9.5；375=11；400=11.5；450=12.5；500=13.5；600=15.5；750=19。该表用于核对开关圈数/是否关到位，不得当成故障报警阈值。
- 旁通阀：`The sizes DN450-750 can be fitted with a small by-pass valve to relieve the pressure difference across the main valve. This may reduce the necessary operating torque and allow for a smaller actuator.`（DN450–750 可配小旁通阀泄压；可降低操作扭矩、允许更小执行器）
- 注意：手册写“旁通阀可能降低扭矩、允许更小执行器”，并未给具体扭矩降低数值或旁通阀型号，B 不补造。

**维护与拆解（§11.2，PDF 第 11–13 页）：**
- 总 WARNING：“Prior to all maintenance work that requires disassembly make sure that the pressurized line involved is isolated, depressurized and drained before starting disassembly. Failure to do so may result in sudden pressure release and subsequent severe injury or death.”
- 设计为全寿命免维护，但建议每 `2-6 months`（按介质和工况）做一次全开-全关或全关-全开循环，防止沉积物累积；频繁操作会缩短轴承/密封寿命，可能需更换磨损件。
- **特殊带压条款（§11.2.1，只作原文记录，不写成现场通用步骤）**：可拆卸填料压盖可接触径向轴承和两道 O 形圈；“Replacement of these parts is an exception from above rule and can be performed with line and valve under full system pressure provided the valve is turned to its completely open position prior to the operation.” 步骤：全开阀门→拆阀杆帽螺栓（1）和阀杆帽（2）→拆填料压盖螺栓（4）→拆填料压盖（5）及刮尘环（3，出厂压装，须与填料压盖总成一起订购）→更换 O 形圈和径向轴承衬套（7）→用不含乙酸或硅油的食品级润滑脂润滑 O 形圈→逆序回装。**注意：本节文字步骤与第 11 页左图件号 1/2/3/4/5/7 对应 DN≤400 第 5 页 §4 零件表；DN≥450 另见第 3 页 §2 零件表（件号 1–28，如 2 阀杆帽螺栓、3 阀杆帽、5 刮尘环、6 填料压盖、7/8 O 形圈、9 径向轴承衬套）；第 11 页图 2 右图与正文步骤/§2 件号亦不完全一致。B 必须按件名+对应 DN 图核对，不能直接套用件号。** **此条款仅记录手册原文；现场以隔离、泄压、排空、LOTO、确认无压为先，仅限受训人员按厂家要求执行。**
- **下部阀杆/阀瓣拆解（§11.2.2，PDF 第 12 页）**：先隔离、泄压、排空管线；完成 11.2.1 步骤 2–4；关闭方向转阀杆（9）直到与楔形阀瓣脱开并取出阀杆；用小平口螺丝刀清除覆盖阀盖螺栓（13）的热熔胶；拆阀盖螺栓（13）；拆阀盖（14）和阀盖垫片（15）；将阀杆重新旋入楔形阀瓣并作为把手/杠杆取出楔形阀瓣（16）；检查阀体内部并清除杂物；检查楔形螺母磨损，必要时更换；楔形螺母是楔形阀瓣整体件，必须整套更换（16）；更换阀杆密封 O 形圈（11）和推力轴承环（10），饮用水用 O 形圈须饮用水认可；逆序回装。**注：11.2.2 正文件号 10/11/13/14/15/16 对应第 5 页 §4 零件表/第 12 页图 3（DN80–400）；DN≥450 见第 3 页 §2 零件表（爆炸图第 2 页图 1）：阀盖螺栓 15、阀盖 16、阀盖垫片 17、阀杆密封 O 形圈 18、楔形螺母 19、楔形阀瓣 20 等；第 13 页图 4 是 `Upper stem components DN≥450`。B 按件名+DN 图核对，不直接套件号。**
- 阀盖螺栓（13）：按对角交叉顺序拧紧至 `40-50 Nm`，并用热熔胶重新封闭（§11.2.2 第 12 步）。**适用 DN 疑点见 A3。**
- 润滑脂：O 形圈使用 `food grade grease that contains no acetate or silicone oil`；无其他润滑脂型号/用量。
- 无传感器、无故障代码、无振动/温度/压力报警整定值；不得补造。

### 1.4 安全门（按手册原文，B 须补项目现场安全门）

1. 安装/维护前：隔离、泄压、排空相关带压管线；违反可能导致突然释压、重伤或死亡（§9 WARNING、§11.2 WARNING、§7）。
2. 健康安全责任：终端用户确保遵守所有相关健康安全法规；操作人员须知道产品重量；只有受训合格人员才能安装/维护；手册不能替代岗位培训（§7，PDF 第 7 页）。
3. 吊装：仅用阀体/阀盖预留孔卸扣或绕阀体吊带；不得吊手轮、旁通阀或其他附件；叉车须有足够起重量和有效检验证；吊带须有足够强度并记录储存状态（§8，PDF 第 7–8 页）。
4. 卸货 PPE：安全靴、反光背心、护目镜、安全帽（§8，PDF 第 8 页）。
5. 承插/插口管道：不能承受纵向应力，必须做纵向支撑；不得用阀门/法兰螺栓拉拢错位管道（§10、§9）。
6. 不得用于节流、不得用于腐蚀性/溶解性介质、饮用水 EPDM 不得接触烃类、不得在结冰条件无防冻措施运行；不得在弯头/三通下游 5 倍管径内安装（§10、§9）。
7. 防介质喷溅/残余介质：拆解前排空、冲洗/去污（手册只写排空，未展开冲洗/去污/PPE 防护面屏；B 按项目安全门补足）。
8. **手册缺项（非原文）**：完整 LOTO 上锁挂牌程序、有限空间作业许可、临水/高处防坠落、吊装专项方案、动火许可、气体检测、残余介质清洗/去污证书、PPE 面屏/防化服、阀门突然动作防夹/防飞溅隔离；手册没有给出这些完整程序，B 条目须按项目安全门补足，不得把 §11.2.1 特殊带压条款当通用步骤。
9. 重量/重心：手册要求关注部件重量，但未给各 DN 具体重量；B 不得推算吊装重量。

### 1.5 故障章节位置与表结构

- 章节：第 13 节 `Trouble Shooting`，第 `14 of 14` 页（PDF 第 14 页）。
- 表结构：无编号三列 `Symptom` / `Cause` / `Cure`，共 6 组（6 条原因行）；没有数字故障代码，没有“检查步骤”独立列，Cure 即手册处置/排查。
- 原文 6 组症状：`Valve leaking from stem/gland flange`；`Valve leaking around bonnet and body`；`Valve leaking around pipe connections`；`Valve leaking around socket end or spigot connections`；`Valve hard to operate`（2 组，原因不同）。
- 本文件按任务/施工单规则连续编号 `13-r1`–`13-r6`；不合并重复症状 `Valve hard to operate`，不补写、不改数值。
- 注意：第 13 节只有“外漏”和“操作困难”两类现象；没有“关不严/内漏”“流量不足”“执行器不动作/无信号/过力矩”“水锤/汽蚀/振动/噪声”“阀体裂纹”“填料压盖螺栓过紧”等条目；B 不得把其他 AVK 系列手册或通用闸阀故障文补进本表。

## 2. 故障表逐行清单（A2）

> 以下 quote 均取自 2020 官方 PDF 第 14 页第 13 节 `Trouble Shooting` 原文；原文标点、大小写照录；6 组/6 unique 已核对。原表无编号，`cause_key` 为本项目按行序编 `13-r1`–`13-r6`。

| cause_key | 原文章节 / 页码 | 故障现象（原文 quote） | 原因（原文 quote） | 处置 / 排查（原文 quote） | 原文行数 |
|---|---|---|---|---|---|
| 13-r1 | §13 Trouble Shooting，p14 | `Valve leaking from stem/gland flange` | `Damaged or worn stem seal O-ring` | `Replace the lower stem seal O-ring, cf. 11.2.2` | 第1组 |
| 13-r2 | §13 Trouble Shooting，p14 | `Valve leaking around bonnet and body` | `Bonnet bolts loose or damaged bonnet gasket` | `Tighten bonnet bolts or replace bonnet gasket` | 第2组 |
| 13-r3 | §13 Trouble Shooting，p14 | `Valve leaking around pipe connections` | `Loose bolts or damaged gasket` | `Replace gasket and torque bolts to recommended values` | 第3组 |
| 13-r4 | §13 Trouble Shooting，p14 | `Valve leaking around socket end or spigot connections` | `Longitudinal stress on the piping and connections pulls the parts apart` | `Establish longitudinal support` | 第4组 |
| 13-r5 | §13 Trouble Shooting，p14 | `Valve hard to operate` | `Worn wedge nut or thrust bearing` | `Replace the worn parts` | 第5组 |
| 13-r6 | §13 Trouble Shooting，p14 | `Valve hard to operate` | `Lime or other deposits on the internal parts have built up over time` | `Operate the valve between fully open and fully closed a couple of times to break off the deposits` | 第6组 |

**自检汇总**：6 组/6 unique；症状“Valve hard to operate”出现 2 次（13-r5、13-r6），按原文保留两行，不合并；每行均有 `Symptom`、`Cause`、`Cure` 三段原文；无数字故障代码；6 行/6 unique 全覆盖，无重漏。

## 3. 与现有系列差异、阈值、结构与疑点（A3）

### 3.1 与 `valve-hugong-hd741h` 的结构差异（不可互套）

| 维度 | `valve-hugong-hd741h`（上海沪工 HD741H） | `valve-avk-s36-s570`（AVK S36/S570） |
|---|---|---|
| 阀型 | 液动止回蝶阀（泵出口，快关+缓闭，止回/切断） | 弹性座封楔式闸阀（暗杆，全开全关截断） |
| 启闭件 | 蝶板（绕轴旋转） | 楔形闸板/阀瓣，直线垂直于流向运动；整体橡胶包覆 |
| 驱动/控制 | 液动执行器+液压站+电控箱+电磁阀/蓄能器 | 手轮/阀杆帽/齿轮箱/电动/液动执行器（本手册只写可配，不含执行器内部排故） |
| 阀杆/轴承 | 液动执行机构驱动轴/蝶板轴 | 暗杆阀杆；阀盖内推力轴承（小规格铜合金推力环；大规格不锈钢垫片堆叠+PTFE 涂层青铜层）；铜合金楔形螺母固定于闸板 |
| 密封 | 蝶板橡胶/金属密封、阀座 | 楔形阀瓣整体橡胶包覆软密封；阀杆 O 形圈/径向轴承；阀盖垫片；端部连接垫片/密封 |
| 故障表 | 第7章 3张表 9类现象 21条原因（含液控系统压力、油泵噪声、油外漏、电磁阀无电等） | 第13节 1张表 6组原因（4类外漏 + 2类操作困难） |
| 典型条目 | 液动执行器、液压站、蓄能器、电磁阀、快关缓闭、蝶板/阀座等 | 仅阀杆密封 O 形圈、阀盖螺栓/垫片、管道连接螺栓/垫片、承插/插口纵向应力、楔形螺母/推力轴承磨损、内件水垢沉积；无液压站/电磁阀/执行器/内漏条目 |
| 数值 | HD741H 的 PN/DN/快关时间/氮气压力等只适沪工 | AVK 手册表列 DN80–750、AS/NZS 2638.2、70 ℃/16 bar/24 bar/5 m/s、40–50 Nm（适用 DN 待核）只适本手册；不得互用 |

- 结论：两款产品仅同属目录 `gate-valve`（阀门（闸阀/蝶阀/止回阀））大类，结构、启闭原理、驱动、失效模式、故障表完全不同；`valve-hugong-hd741h` 的任何故障/阈值/案例/安全门都不能挂到 AVK S36/S570，反之亦然。
- 与 `valve-hugong-hd741h` 的案例/数值边界：沪工 21 条原因已有/未有案例都不计入 AVK；AVK 6 组原因暂无同型号案例，不能拿沪工液动执行器漏油、液压站吸空等案例作旁证。

### 3.2 手册原文数值（只按原文，不得改写成通用报警/停机阈值）

- 设计/工况：最大温度 `70°C`；最大工作压力 `16 bar`；最大试验压力 `24 bar`；最大流速 `5 m/s`；最大压差=系统压力；冻结环境无足够流量/防冻保护不得使用。不得改写成“超过 70°C 就停机”“16 bar 跳闸”等阈值。
- 安装：弯头/三通等下游 `5 pipe diameters` 内不得安装；法兰螺栓最终扭矩按垫片供应商或 `WSA109` 推荐值；法兰螺栓尺寸/数量按 §9 表（见 §1.3）；承插/插口须纵向支撑。
- 操作：顺时针关（CC）红色标识/逆时针关（ACC）白色标识；全开-全关圈数按 DN 表（80=4.5、100=5.5、150=6、200=7、225=7.5、250=8、300=9.5、375=11、400=11.5、450=12.5、500=13.5、600=15.5、750=19）；扭矩在 AS/NZS 2638.2 MOT 内；DN450–750 可配旁通阀泄压、可降扭矩/配更小执行器（无具体数值）。
- 维护：每 `2-6 months` 做一次全开-全关或全关-全开循环；频繁操作需预计更换阀杆螺母和推力轴承；O 形圈用不含乙酸/硅油的食品级润滑脂；阀盖螺栓 `40-50 Nm` 对角交叉拧紧并热熔胶封闭（适用 DN 疑点见 §3.4）。
- 无传感器/无故障代码/无振动/温度/压力报警定值；不得编造。

### 3.3 与 unknown-tree / 现有目录的对照（只读，不改）

- `references/unknown-trees/gate-valve.yaml` 的 `catalog_status: planned` 与目录 `gate-valve` active（已有 `valve-hugong-hd741h`）不一致，只读发现，未改，交主审核对。
- 树中 `q_ext_leak` 的 `packing`（阀杆/填料压盖处漏）→ 本手册 `13-r1`；`body`（阀体/阀体接合面）→ 本手册 `13-r2`（阀盖与阀体间漏）；`flange`（法兰/接头）→ 本手册 `13-r3`（管道连接处漏）。但树没有“承插/插口纵向应力拉脱”分支，`13-r4` 只能由树 `q_ext_leak` 的 `flange/接头` 附近人工识别，不能硬说树已有此原因；且 `13-r4` 不是垫片问题，而是纵向应力，B 不得挂到 `13-r3`。
- 树中 `q_operate` 的 `stiff` 分支问阀杆锈蚀/结垢/弯曲、卡杂物、阀板变形/松动，未列“楔形螺母或推力轴承磨损”“内部水垢/沉积物累积”；`13-r5`/`13-r6` 只能作为树 `q_operate→q_stem` 未覆盖项的补充，B 不得扩写为“阀杆弯曲/锈死/阀板脱落”。
- 树中 `q_internal`（关不严/内漏/止回阀倒流）、`q_flow`（流量不足/阻力大）、`q_noise`（水锤/敲击/汽蚀/异响）、`q_operate` 的 `actuator_fault`（电动/气动执行器没电/没气/信号限位/过力矩）在本手册第 13 节均无对应故障行：本手册只有外部泄漏和操作困难。B 不得为这些树分支编造本 line 的 cause_key；如现场是执行器/内漏/流量/噪声问题，只能按项目通用边界/拆检或另行咨询 AVK，不写成 S36/S570 手册结论。
- 树中 `q_ext_leak` 有 `o_packing_leak`，但本手册 `13-r1` 是“Lower stem seal O-ring”而非传统填料；B 条目标题若用“阀杆/填料法兰泄漏”，正文必须照原文写 `stem seal O-ring`，不能写成“压紧填料/加盘根”。
- 树中 `o_body_leak` 提到“阀体砂眼、裂纹或阀体接合面漏”，但本手册 `13-r2` 只列“bonnet bolts loose or damaged bonnet gasket”（阀盖螺栓松或阀盖垫片损坏），没有“阀体砂眼/裂纹”；B 条目不扩写砂眼/裂纹。树 `q_ext_leak` 的 `unknown`→`o_leak_teardown` 可用于未定位漏点，但不得补造本手册没有的排查原因。

### 3.4 未解决疑点（交主审/B 岗）

1. **§11.2.2 阀盖螺栓扭矩 `40-50 Nm` 的适用 DN 未明示**：第 12 步文字直接写 `Torque the bonnet bolts (13) in a diagonal criss-cross pattern to 40-50 Nm and re-seal with hot-melt glue`，未限 DN；但该页图 3 标 `DN80-400`，且 DN≥450 另见第 2 页图 1 与第 3 页 §2 零件表，其零件序号与 DN≤400 不同（如阀盖螺栓 15、阀盖 16、阀盖垫片 17、阀杆密封 O 形圈 18、楔形螺母 19、楔形阀瓣 20，与 11.2.2 正文引用的 10/11/13/14/15/16 不是同一套序号；第 13 页图 4 只是 `Upper stem components DN≥450`）。**§11.2.1 步骤中的件号 1/2/3/4/5/7 也只与 DN≤400 第 5 页 §4 零件表对应；DN≥450 见第 3 页 §2 零件表及第 11 页图 2 右图（图件号与 §2 亦不完全一致）。** 手册没有 DN≥450 的单独扭矩表；B 写“40–50 Nm（手册 11.2.2，图 3 仅 DN80–400；DN≥450 适用性请按 AVK 确认）”而不得说成全系列通用扭矩；拆装件号须按件名 + DN 对应图核对，不直接套用正文件号。
2. **§11.2.1 特殊带压条款与 §11.2 总 WARNING 的边界**：手册允许上部阀杆密封（径向轴承、两道 O 形圈）在全开位、管线和阀门带压下更换；但 §7、§9、§11.2 的总原则仍是隔离/泄压/排空，且 §11.2.1 未写 LOTO、泄压确认、防喷溅、人员资质细节。**`gate-valve.yaml` 的 safety 首条写“带压时严禁拆填料压盖、法兰螺栓或阀体”，与本手册 §11.2.1 特殊例外存在字面冲突，B/主审须显式裁定：现场通用步骤仍以隔离、泄压、排空、LOTO 为先，不能把特殊带压条款泛化为通用步骤。** B 只能把该条款作为“特殊例外原文”记录并标注仅限受训人员/按厂家要求；不得把带压更换写成通用步骤。
3. **无内漏/关不严条目**：手册第 13 节没有“valve not shutting / internal leakage / seat damage / debris between wedge and seat”行；`gate-valve.yaml` 的 `q_internal`（not_shut）在本手册无 cause_key。B 不得把 `13-r5`/`13-r6`（操作困难）改成“关不严”，也不得套用沪工或其他 AVK 系列内漏条目。若 B 要覆盖现场“关不严”，只能标为手册未覆盖/需拆检/咨询 AVK，不写成手册原因。
4. **无执行器/齿轮箱排故**：手册第 1 页写可配齿轮箱/电动执行器，§11.1 写可配手动/齿轮箱/电动/液动，但第 13 节无执行器故障条目，也无执行器扭矩/限位/信号阈值；B 不并入 AVK 715 执行器故障表或其他厂家执行器故障。
5. **§3.2 轴承描述与 13-r5 的对应**：§6 写小规格推力轴承为铜合金推力环、大规格为不锈钢垫片堆叠+PTFE 涂层青铜层，§11.2.2 写更换 `thrust bearing collar (10)`（DN80–400 图）；13-r5 只写 `Worn wedge nut or thrust bearing`，不区分小/大规格具体零件；B 照原文 quote，不擅自细分“铜合金环/不锈钢垫片堆叠”为故障件名，也不把 11.2.2 的 DN80–400 零件号套到 DN≥450。
6. **手册没有故障代码/传感器/报警阈值/重量/扭矩数值表**：不得补造；不得将 `40-50 Nm` 写成“所有螺栓通用扭矩”，不得将圈数表写成“开关时间/故障判定阈值”。
7. **来源版本**：主源为官方 `files.avkvalves.com` 直链 rev. 1（05-Mar-2020，Based on AVK-Tech form no. 04.186 rev 4, 27-Jan-2020），14 页英文；未发现更新版本。若后续 AVK 发布新版，应复核 11.2.2 扭矩适用 DN 与图 3/图 1/§2 零件序号。

## 4. 本轮改动文件（A4，仅列磁盘文件）

- `references/manuals/valve-avk-s36-s570.md`（本文件，新增）
- 共享施工单 `共享施工单-内容扩充90-阀门第二系列.md` A 区/C 区（另填）
- `references/cases/`：本轮 C 区未新增/修改案例文件（同品牌同型号 L2 四要素案例 0 篇，见施工单 C3）
- 未改 `references/catalog.yaml`、`faults`、`tests`、`README`、`SKILL.md`、`docs`、`unknown-trees`；未运行 git。