# ORBINOX RR / RC 拍门安装、操作与维护说明书摘录（06-2024，英文原版）

- 文档：`INSTALLATION, OPERATION AND MAINTENANCE MANUAL — RR & RC MODELS FLAP GATES`
- 厂家：ORBINOX（ORBINOX S.A.；中国站页脚：欧宾诺斯阀门（上海）有限公司 / ORBINOX CHINA）
- 文档号 / 版本 / 日期：手册正文未印独立文档号；PDF 文件名 `man-rr-rc_en-06.2024.pdf`；页脚版本 `EDITION 06-2024`；PDF 元数据 CreationDate `D:20240701143820+02'00'`
- 页数：10 页 PDF（封面 + 第 2–10 页；末页页脚 `RR & RC-10/10`）
- 语言：英文
- 原文链接（主源）：https://www.orbinox.cn/sites/default/files/descargas/man-rr-rc_en-06.2024.pdf
- 辅助资料（只用于核对型号/参数，不作故障表来源）：
  - 产品样本：https://www.orbinox.cn/sites/default/files/descargas/rr_rc_din_19569_4-bs_7775_en_r7_0.pdf （8 页，`OBX 03/26 Rev.7`）
  - RC 参数表：https://www.orbinox.cn/sites/default/files/descargas/ds-rc_en_r2.pdf （2 页）
  - 中国站产品页：https://www.orbinox.cn/chan-pin/qu-dao-zha-men-hua-ban-fa/chang-fang-xing-zha-ban-qu-dao-zha-men
- 来源性质：ORBINOX 官方中国站 `orbinox.cn` 直链的厂家原版 PDF（official_pdf）
- 抓取日期：2026-12-30
- 覆盖对象：仅 ORBINOX **RR（Round Flap Gate，圆形拍门）** 与 **RC（Square Flap Gate，方形拍门）** 两种拍门型号；不并入 ORBINOX 其他闸门/阀门系列，也不并入渠道闸门、启闭机、管道止回阀、橡胶瓣/鸭嘴阀、刀闸阀或泵体。
- 说明：本文件为 A 岗手册摘录，保留原文英文引文与项目译文；原文拼写/措辞照录，不自行改写；凡“项目补充”均非原文。

## 0. 选型结论与候选对比（先看）

**结论：采用 ORBINOX 官方 PDF《INSTALLATION, OPERATION AND MAINTENANCE MANUAL — RR & RC MODELS FLAP GATES》（10 页，EDITION 06-2024，英文原版）作为唯一主源；建议 line id `flap-gate-orbinox-rr-rc`（施工单预填 `flap-gate-<brand>`，最终由主审裁定；A+C 不改 catalog）。设备类建议 `flap-gate`（归 `valve-gate` 大类，最终由主审决定）。**

理由：
- ORBINOX 官方中国站直链原版 PDF，10 页完整，含 Introduction、Handling and Storage、Installation（壁挂/标准法兰/墙洞）、Operation、Maintenance（清洗润滑、RC/RR 密封更换）、Trouble Shooting、Environmental considerations。
- 第 10 页 `5. TROUBLE SHOOTING` 是完整 3 列（`SYMPTOM / CAUSE / SOLUTION`）故障表，含 2 类现象、6 条原因行，可逐行核对原因与处置。
- 设备为泵站/排水管出口用无源铰接拍门：靠上下游水头差自动开启、水头相等时自动关闭；结构为门框、门板、铰臂、EPDM 密封条、密封压板、铰轴，带壁挂、标准法兰、墙洞三种安装形式；与既有 `valve-claval-580-581` 静音止回阀、`valve-hugong-hd741h` 液动止回蝶阀、`valve-avk-s36-s570` 等闸阀/蝶阀，以及 `penstock-weilian-qld` 启闭机结构均不同。
- 风险/边界见 A3：①故障表两处用 `weir gate` 指代拍门，第 2 节安装步骤也两次用 `weir gate` / `slide gate` 措辞，照录不改；②故障表只覆盖“渗漏”，没有“打不开/关不上/卡死/腐蚀/振动”等条目，不能补造；③`concrete wall / construction sealant / anchor bolts` 四行明显对应混凝土墙安装，能否用于墙洞式或法兰式须按实际安装结构核对，不能直接套到全部 RR/RC；④手册未给 PN、温度、流速、螺栓扭矩、锚栓具体规格（按 GAD），但给了锚栓/密封胶/润滑脂示例牌号；⑤手册第 6 页 Operation 的“seating water head higher than unseating water head”开启条件与样本第 2 页表述相反，疑为原文笔误，B 阶段不得据此写开启逻辑。

候选对比（只列实际核对过的）：

| 候选 | 官方性/完整性 | 故障表 | 与任务匹配 | 结论 |
|---|---|---|---|---|
| **ORBINOX RR/RC 官方 IOM（10 页，06-2024，英文）** | `orbinox.cn` 官方直链，10 页完整，有版本页脚 `EDITION 06-2024` | 第 10 页 `5. TROUBLE SHOOTING`，3 列 2 类现象/6 条原因，逐行可读 | 圆形/方形拍门，壁挂/标准法兰/墙洞安装；泵站/排水出口防倒流 | **主源，采用** |
| Hydro Gate Cast Iron Flap Gates IOM（12 页，F 14747 6/22，英文） | `hydrogate.com` 官方直链，12 页完整 | 第 8 页有 `TROUBLESHOOTING TIPS FOR HYDRO GATE FLAP GATES`，按“混凝土墙/管法兰”叙述过量渗漏处理，不是独立 3 列故障表 | 铸铁拍门，属同类设备；资料质量高但本轮只选一条主源，且故障表形态不如 ORBINOX 逐行清晰 | 备选，不作本轮主源；不得与主源拼版 |
| 上海正封、河南安野、永嘉中特、特航等国内拍门产品页 | 厂家/ B2B 产品详情页，不是完整 IOM PDF；无文档号、版本、页数 | 多个页面共用同一套“开启角度不大/关闭后漏水/不能回位”3 类故障、14 条原因表 | 国内拍门产品页，部分为配重式/浮箱式/对开式；无法核对原件与版本，且多数页面疑似互相转载 | 不作主源；仅作 C3 边界记录 |
| 匿名《高排水压榨机使用说明书》等通用模板 | 无品牌、无文档号/版本，封面厂家空白 | 有故障表但属其他设备（高排水压榨机） | 与拍门无关 | 不采用 |
| GA Industries Figure 200 Rubber Flapper Check Valve 官方 PDF | 官方 PDF，可取得 | 有 4 条 TROUBLESHOOTING 项目符号 | 管道内嵌式橡胶拍门止回阀，不是泵站出口外部拍门，按任务边界不并入 | 不采用；C3 边界 |

## A1 手册卡

### 1. 厂家、系列与建议登记字段

| 字段 | 建议值 | 依据/说明 |
|---|---|---|
| line id（主审裁定） | `flap-gate-orbinox-rr-rc` | 按 `flap-gate-<brand>-<series>`；施工单预填 `flap-gate-<brand>`，最终由主审确认 |
| brand | ORBINOX | 封面、页脚、样本 |
| series | RR & RC Models Flap Gates | 手册标题；RR=圆形拍门，RC=方形拍门 |
| 设备名称 | 拍门（圆形 RR / 方形 RC） | 手册标题；不写“闸阀/蝶阀/止回阀/启闭机/鸭嘴阀” |
| 覆盖型号/规格 | 仅 RR、RC 两种型号；样本称标准范围 150×150 mm 至 2000×2000 mm，更大尺寸可联系 ORBINOX 定制；RC 尺寸表列 150×150–2000×2000 mm；RR 具体规格按样本与订单核对 | 手册第 2 页 `This manual only covers flap gates type models RR and RC.`；样本第 1 页、RC 尺寸表 |
| 安装形式 | 壁挂（Wall Mounted）、标准法兰（Standard Flange Mounted，2.2 正文只写 RR，样本第 5 页同时画 RC/RR）、墙洞式（Wall Thimble Mounted） | 手册 2.1–2.3 第 3–6 页；样本第 5 页 |
| 设计标准 | 一般按 DIN 19569-4 设计，也可按 BS 7775 等其他标准设计 | 样本第 1 页；不是单独的安全认证声明 |
| 密封设计水头 | 标准 RC/RR 可承受 `5 m.w.c.` 坐水水头（seating water head）；更高水头需联系 ORBINOX | 样本第 2 页；不是 PN 压力等级 |
| 开启水头 | 低开启水头约 50–300 mm，随尺寸不同；两侧水头相等时自动关闭 | 样本第 2 页；不把 50–300 mm 当现场验收阈值 |
| 泄漏等级 | 样本称泄漏率低于 DIN 19569-4 规定的最大允许值（class 3） | 样本第 2 页；手册未给现场量测方法/数值 |
| 材质（标准） | 门框、门板、铰臂、密封压板、铰轴：不锈钢 304/304L 或 316/316L；密封：EPDM；其他材质（如 904L、Duplex）可询 ORBINOX | 样本第 3–4 页；手册未列材质表，不得把 904L/Duplex 当标准配置 |
| 出厂状态 | 完全工厂组装并测试，现场不需调整 | 样本第 2 页；手册仍要求安装后检查密封面/导向无杂物 |
| 安装材料（示例） | 壁挂：机械锚栓（`Hilti Kwilt 3 or equivalent`）+ 建筑密封胶（`Sikabond/Sikaflex 11FC or equivalent`）；墙洞：六角螺栓 + 同类建筑密封胶（每米开口周长 200 ml/m 或 206 oz/ft）；标准法兰：六角螺栓 + 法兰垫片；锚栓/密封胶/螺栓标准型不随货提供，具体类型/尺寸/数量按 GAD | 手册 2.1–2.3 第 3–6 页 |
| 润滑/紧固材料 | 润滑脂：`Silica-Gel Silicone Grease Verkosil G-2`；瞬间胶：`Loctite 495` | 手册 4.1 第 7 页“Materials needed for maintenance and seal replacement” |
| 未给参数 | PN/压力等级、温度范围、流速/流量、螺栓扭矩、锚栓具体规格/数量（按 GAD）、密封条压缩量、门板-门框间隙、执行器/传感器/限位开关、控制电源 | 手册与样本均未见；现场按 GAD、铭牌、合同和随机资料核对 |

### 2. 结构与工作原理

- 结构组成（样本标准材料表，第 3–4 页）：（1）门框 Frame、（2）门板 Flap、（3）铰臂 Pivot Arm、（4）密封 Seal（EPDM）、（5）密封压板 Seal Retainer、（6）铰轴 Hinge Pin；均为不锈钢 304/304L 或 316/316L，密封为 EPDM。
- 手册密封更换章节（第 8–9 页）按装配图使用以下编号/名称：RC 图 6/7：弹簧销、垫圈、铰销（items 1,2,3）、门板（item 4）、螺栓螺母（items 2,3）、侧向/水平压板（items 4,5）、密封条（item 6）；RR 图 8：螺栓螺母（items 5,8）、压板（item 6）、密封条（item 7）；具体零件号/尺寸以 GAD 为准。不要把手册图示编号与样本材料表编号混为同一套零件号。
- 工作原理（样本第 1–2 页）：拍门用于堤防、污水管和排水管等排放口；门板保持关闭以防倒流，当上游水头（unseating water head）高于下游坐水水头时自动开启，两侧水头相等时自动关闭。采用双铰接铰臂（Double jointed pivot arm）和自调节唇形密封，标准型在低坐水水头下也保持密封。
- 手动操作说明（第 6 页）原文写 “The RR and RC Flap Gate is operated (opened) automatically, when the seating water head is higher than the unseating water head”，与样本第 2 页相反；本文件以样本的逻辑表述为准，并把手册第 6 页原文列为 A3 疑点，不用于 B 阶段开启逻辑。
- 安装形式：壁挂式用机械锚栓与建筑密封胶固定门框到混凝土墙；墙洞式通过六角螺栓和建筑密封胶固定到墙洞；标准法兰式通过六角螺栓与法兰垫片连接。不同安装形式的密封路径不同，见 A3 疑点。

### 3. 章节结构与关键安全/维护原文

| 章节 | 内容 | 页码 |
|---|---|---|
| 0 | Introduction（手册范围、GAD、责任声明） | p2 |
| 1 | Handling and Storage（搬运与存放） | p2 |
| 2 | Installation（2.1 Wall Mounted、2.2 Standard Flange Mounted、2.3 Wall Thimble Mounted） | p3–6 |
| 3 | Operation（Initial Operation、Operation） | p6 |
| 4 | Maintenance（4.1 Cleaning and lubrication、4.2 RC Seal Replacement、4.3 RR Seal Replacement） | p7–9 |
| 5 | Trouble Shooting（故障表） | p10 |
| 6 | Environmental considerations（包装/报废回收） | p10 |

关键操作/维护原文：
- p6 Initial Operation：“Before operating the flap gate, make sure there are no foreign deposits or materials on the seals, guides or sealing area. Gate seals could be damaged if the area is not cleaned and coated with a light grease.”（运行前确认密封条、导向和密封区域无外来沉积物或杂物；若不清洗并涂薄层润滑脂，密封条可能损坏。）
- p7 维护周期：每 6 个月进行一次；用清水清洁拍门并清除沉积物，尤其是密封条和导向处；检查密封条，损坏则更换；密封条应保持湿润，长期干燥未使用时用清水润湿。
- p7 备件：ORBINOX 不建议业主库存备件（拍门设计寿命长）；需要维修件时联系 ORBINOX 并提供 S/O 号、GAD 号、项目名、供应商公司名。
- p3 安装安全警告：“Qualified and trained personnel must carry out the handling and maintenance of the flap gate”；“Use suitable Individual Protection Equipment (IPE) (gloves, safety footwear...)”（搬运/维护由合格受训人员执行；使用手套、安全鞋等个体防护）。
- p2 搬运存放：起吊时注意加工面；存放在干燥、清洁、平整且垫高的木质表面上，防止门框变形；不得堆叠滑闸门（原文 `Do not stack slide gates`）。项目补充：现场隔离、排空、气体检测、有限空间作业按厂内规程执行，不写入手册原文。

## A2 故障表逐行清单（第 10 页 `5. TROUBLE SHOOTING`）

说明：行号按表内 `CAUSE` 行顺序编号；`SYMPTOM` 合并单元格只在组首行记原文。原文使用 `weir gate` 的措辞照录，见 A3 疑点。表下第 10 页还有 `6. ENVIRONMENTAL CONSIDERATIONS`，不属于故障表。

| cause_key | SYMPTOM（原文） | CAUSE（原文） | SOLUTION（原文） | 项目译文 | 页码/表位 |
|---|---|---|---|---|---|
| `5-r1` | Leakage between weir gate and concrete wall | Concrete wall does not meet the required std. | Un-install the weir gate and fix the wall | 拍门与混凝土墙之间渗漏；原因：混凝土墙未达到要求标准；处置：拆下拍门并修复墙体 | p10，第 5 节表第 1 组第 1 行 |
| `5-r2` | （同上组） | Not enough construction sealant. | Un-install the weir gate, clean the wall and apply a new layer of construction sealant | 原因：建筑密封胶不足；处置：拆下拍门，清洁墙体，重新涂一层建筑密封胶 | p10，第 5 节表第 1 组第 2 行 |
| `5-r3` | （同上组） | Loose anchor bolts | Tighten anchor bolts | 原因：锚栓松动；处置：紧固锚栓 | p10，第 5 节表第 1 组第 3 行 |
| `5-r4` | （同上组） | Incorrect anchor bolts | Check the „General Arrangement Drawing‟ and make sure the right anchor bolts have been installed | 原因：锚栓用错；处置：核对总布置图（GAD），确保已安装正确锚栓 | p10，第 5 节表第 1 组第 4 行 |
| `5-r5` | Leakage through the seal | Foreign material trapped between frame and seal | Remove the foreign material. Check if there is any damage to the seal | 拍门密封处渗漏；原因：门框与密封条之间夹有异物；处置：清除异物，并检查密封条是否损坏 | p10，第 5 节表第 2 组第 1 行 |
| `5-r6` | （同上组） | Damaged seal | Replace seal | 原因：密封条损坏；处置：更换密封条 | p10，第 5 节表第 2 组第 2 行 |

## A3 与现有条目的差异、阈值、传感器、疑点

### 1. 与现有阀门/闸门/启闭机系列的差异

| 现有 line | 结构/适用 | 与本 line 的关键差异 | 可否互套 |
|---|---|---|---|
| `valve-claval-580-581`（6 条/11 原因） | 对夹式/球式静音止回阀，弹簧+中心导向阀塞，泵出口/清水管线防止倒流和水锤 | 无铰接门板、无混凝土墙门框、无建筑密封胶/锚栓；故障表含“阀瓣卡涩/打不开/关不严/异响”等条件，与本手册仅 2 类渗漏不同 | 不可互套；本手册无弹簧、阀塞、导向套、执行器条目 |
| `valve-hugong-hd741h`（9 条/21 原因） | DN600–3000，PN0.6–1.6 MPa，液动止回蝶阀，液压站+电控箱，快关/缓闭 | 有液压站、电磁阀、蓄能器、行程开关、电控；本 ORBINOX 为无源拍门，无执行器、无电气/液压系统 | 不可把液压/电控故障挂到本 line；本 line 无传感器/限位开关 |
| `valve-avk-s36-s570`（5 条/6 原因） | DN80–750 弹性座封楔式闸阀，饮用水/污水，手轮/齿轮操作，闸板升降 | 闸阀为管道切断阀，非排放口自动拍门；故障表为阀杆/阀盖/管道连接/承插口泄漏、楔形螺母/推力轴承磨损、内件结垢 | 不可互套；本 line 无阀杆填料、阀盖、楔形螺母等 |
| `valve-avk-756`（5 条/12 原因） | 双偏心蝶阀，阀轴+蝶板+阀座，可带执行器 | 结构为蝶板旋转阀，非铰接拍门；无混凝土墙锚栓/建筑密封胶密封路径 | 不可互套 |
| `valve-vag-beta200`（5 条/12 原因） | 楔式闸阀，弹性座封，管道隔离 | 同上，属管道闸阀，不是拍门 | 不可互套 |
| `penstock-weilian-qld`（4 条/4 原因） | 仅 QLD 电动螺杆启闭机（电机、减速箱、丝杆、电控箱），不覆盖闸门门体 | 本 ORBINOX 只覆盖拍门门体/门框/铰轴/密封，无启闭机、丝杆、电机、控制箱 | 不可把启闭机故障挂到本 line；本 line 无开度/限位/过载等电气条目 |

### 2. 阈值、参数与传感器

- 标准坐水水头 `5 m.w.c.`；更高水头询 ORBINOX；开启水头约 50–300 mm（随尺寸）；标准规格 150×150–2000×2000 mm，更大可定制；泄漏率低于 DIN 19569-4 class 3；设计一般按 DIN 19569-4 或 BS 7775；标准材质 304/304L 或 316/316L + EPDM。
- 安装材料示例：锚栓 `Hilti Kwilt 3 or equivalent`；建筑密封胶 `Sikabond/Sikaflex 11FC or equivalent`，每米开口周长 200 ml/m（206 oz/ft）；标准法兰用六角螺栓+法兰垫片；墙洞用六角螺栓+建筑密封胶；具体规格/数量/扭矩按 GAD，手册未给数值。
- 维护材料：润滑脂 `Silica-Gel Silicone Grease Verkosil G-2`；瞬间胶 `Loctite 495`；每 6 个月清洁/检查密封；长期干燥未使用时清水润湿密封条。
- 混凝土条件：壁挂/墙洞安装的混凝土面须平整、水平、垂直，符合 DIN 18202 或 ACI 117-06；必要时用无收缩灌浆料（non-shrink grout）达到要求。
- 手册/样本未给：PN/压力等级、允许温度、流速/流量、锚栓直径/长度/材质/数量（按 GAD）、锚栓扭矩、密封条压缩量、门板与门框间隙。
- 传感器/执行器：无。手册没有位置开关、液位计、压力/流量传感器、PLC、控制电源、液压站；不得从其他 line 补入。

### 3. 疑点与使用边界

1. **`weir gate` 措辞**：第 10 页故障表两处写 `Leakage between weir gate and concrete wall`，第 2 页 GAD 说明也写 `prior to the production of the weir gate`，第 4 页施工步骤写 `Remove the weir gate from the wall`；第 2 页存放还写 `Do not stack slide gates`。这些与手册标题/范围 RR & RC `FLAP GATES` 不一致，疑似沿用堰门/滑闸模板措辞；本摘录逐字保留，B 阶段不得据此把设备改称“堰门/滑闸门”，也不得并入堰门线。
2. **第 6 页开启逻辑与样本相反**：手册第 6 页写 “operated (opened) automatically, when the seating water head is higher than the unseating water head”；样本第 2 页写 “The flap opens with low unseating heads (50mm to 300mm...) ... If the water head on both sides of the flap gate is equal, the flap closes automatically.” 第一章样本第 1 页亦写“opens automatically when the unseating water head is higher than the seating water head”。本文件认为样本的物理逻辑正确，第 6 页为笔误；B 阶段如写开启条件，应只引样本并注明手册第 6 页存在相反表述，不得把两版拼成新阈值。
3. **安装形式适用范围**：`5-r1`–`5-r4` 的原因（混凝土墙不合格、建筑密封胶不足、锚栓松动、锚栓用错）明显对应壁挂式混凝土墙安装；手册 2.3 墙洞式也要求混凝土面达标并使用建筑密封胶/六角螺栓，但故障表未区分；2.2 标准法兰式只用六角螺栓+法兰垫片（原文写“Standard Flange Mounted RR Flap Gates”，未写 RC，但样本第 5 页同时画了 RC/RR 标准法兰安装）。B 阶段如把 `5-r1`–`5-r4` 用于 RR/RC，必须写明“壁挂式/墙洞式等混凝土墙体安装，按 GAD 与安装形式核对”，不得写成所有 RR/RC 通用；标准法兰式不能直接套用锚栓/墙体密封胶原因。
4. **密封条 vs 建筑密封胶**：`5-r2` 的 `construction sealant` 是门框/墙洞与墙体之间的建筑密封胶（Sikabond/Sikaflex 11FC 或等效），不是门板上的 EPDM 密封条 `seal`；两者不得混为一谈。`5-r5`/`5-r6` 的 `seal` 才是门框与门板之间的密封条。
5. **故障表不完整于运维经验**：手册仅列渗漏 2 类/6 原因；没有“拍门不开/关不上/卡死/铰链锈蚀/门板变形/锚栓锈断/液位/水头不足”等条目。第 6 页投运前检查 `seals, guides or sealing area` 无杂物，第 7 页维护清洁 `seals and guides`，但未把 `guide` 列为故障表原因，不能新增 `guide` cause_key。
6. **锚栓/密封胶/扭矩**：手册只给示例品牌和“按 GAD 确定类型/尺寸/数量”，未给锚栓规格/数量/扭矩；`5-r3`/`5-r4` 只写紧固/核对正确锚栓。B 阶段不得从 Hydro Gate 或其他厂家套用 0.004 in 塞尺、锚栓背母、灌浆/环氧等数值或工艺（混凝土找平用无收缩灌浆料是 ORBINOX 原文，但未给厚度/牌号）。
7. **安装注意（可用于安全门/检查，但非故障表原因）**：壁挂安装时若拍门未完全贴合墙面，不得过度拧紧锚栓，过度拧紧可能使门框弯曲或变形；墙面平整度/垂直度符合标准时，建筑密封胶会填满残余空隙（p4）。密封胶不得粘到拍门密封条或导向处，否则可能造成渗漏或损坏（p4）。
8. **旧版手册链接**：ORBINOX 中国站 RC 产品页当前仍链接 `man-rc_en_09.2020.pdf` 旧版；本 line 采用官方直链且页脚为 `EDITION 06-2024` 的新版 `man-rr-rc_en-06.2024.pdf`，并在 A1 记录 URL。若主审要求与产品页版本一致，可退回 09.2020 版重核，但不得两版混用。
9. **样本与手册的版本/范围差异**：样本为 `OBX 03/26 Rev.7`（2026-03），手册为 `EDITION 06-2024`；样本给出 5 m.w.c.、50–300 mm、150–2000 mm、DIN 19569-4 class 3 等参数，手册本身未列这些数值。B 阶段引用参数时注明“同厂样本”，引用故障表时只引 06-2024 手册第 10 页。

## A4 改动文件

- 新建：`references/manuals/flap-gate-orbinox-rr-rc.md`（本文件）
- 新建案例：`references/cases/aurora-sps-flap-gate-debris-2018.md`、`references/cases/guangzhou-shahe-flap-valve-debris-2009.md`、`references/cases/suzhou-lousong-flap-gate-seal-2026.md`（见 C 区）
- 修改：`子agent交接/共享施工单-内容扩充144-拍门止回拍门.md`（仅 A 区、C 区；第 0 节/B 区/主审区未动）
- 未改动：`references/faults/`、`catalog.yaml`、`tests/`、`README.md`、`SKILL.md`、`docs/`；未运行 git。
