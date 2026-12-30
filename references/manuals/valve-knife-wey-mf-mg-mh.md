# WEY KNIFE GATE VALVE MF/MG/MH — 安装操作维护手册摘录

## 0. 主源与本次 A 岗结论

**结论：采用 WEY（SISTAG 品牌）官方英文 PDF《WEY KNIFE GATE VALVE MF/MG/MH — Instruction manual》（文档号 2.30.12，Version 2016.07）作为唯一主源。建议 line id `valve-knife-wey-mf-mg-mh`（主审可最终确认），建议归入新设备类型 `knife-gate-valve`（隶属 `valve-gate` 大类）；不与现有 `gate-valve` 的楔式闸阀/蝶阀/止回阀或 `penstock` 渠道闸门/启闭机合并。**

- 文档号：2.30.12（封面；页脚文件编码 `2_30_12_en`）
- 版本/日期：Version 2016.07（封面）
- 页数：PDF 14 页（页码 1/14–14/14）
- 语言：英文
- 厂家/品牌：WEY（封面 `A SISTAG BRAND`；页脚 `weyvalve.ch`；PDF 内未给公司注册地址与中文名）
- 来源性质：厂家官网公开原版 PDF（OEM 原始 Instruction manual，非文库转载、非第三方摘要）；本轮从 Wey 官网产品页链接 `https://www.weyvalve.com/downloads/products-knife-gate-valves/2_30_12_en.pdf` 下载，SHA-256 与搜索快照同版一致
- URL：https://www.weyvalve.com/downloads/products-knife-gate-valves/2_30_12_en.pdf
- 摘录日期：2026-12-30
- 只收：WEY Knife Gate Valve **MF / MG / MH** 三个系列（手册三系列共用同一安装操作维护说明与同一张故障表）。不并入 WEY 的 VM、VL、VS、FB、W、HSI、SG、DB、TI3 等其他系列，不并入 SISTAG 其他产品、AVK 702/715、DeZURIK KGI/KGC/KSV、Stafsjö、Orbinox、GEFA 或国内厂家刀闸阀。
- 选源记录（核对后择优）：DeZURIK KGI Iron Knife Gate Valve Instruction D10523（2024-08，12 页）有完整故障表但仅 3 个现象/10 条原因；Stafsjö `is-VALVE.pdf` 为全品牌通用安装服务说明、未限定具体系列；Orbinox VG/BC/CR/TH/VP 手册未见完整故障表；国内“西虎刀闸阀安装调试维护手册”正文系本 WEY 英文手册的中文译本，但 PDF 元数据误作“蝶阀使用手册”，不另作独立主源；太原太航德克森 DQZ 说明书故障表文本抽取错列较多，不作为首选。故以 WEY 官方英文 MF/MG/MH 手册为唯一主源。
- 手册定位：完整的安装、调试、维护、故障排查说明（含 §6 Trouble Shooting 6 个故障现象组 / 17 条原因行），但无 DN–PN 矩阵、无零件爆炸图/件号表、无设计压力/温度/材质/密封材料的具体数值；这些均按铭牌与项目资料（§1.4 Marking、§3.5、§7 末段），本摘录不补造。

---

## 1. 手册卡（A1）

### 1.1 设备类型、型号与覆盖范围

- 设备类型：`Knife gate valve`（刀闸阀，标题与 §1.2、§3.5 原文）。薄闸板（gate）在阀体与阀座/横向密封之间上下移动，用于承压管道的切断（shut-off）；可作对夹（wafer）和管线末端（end-of-line）阀门；手册未称其为楔式闸阀、蝶阀、止回阀或渠道闸门。
- 型号/系列：封面标题 `WEY KNIFE GATE VALVE MF/MG/MH`；正文 §3.5 写 `Wey Knife gate valves MF, MG, MH are provide as wafer type valve and as end-of-line valve.`（原文如此）。
- 手册内未列 MF/MG/MH 的 DN、PN、温度、压力、材质、法兰钻孔矩阵；§1.4 只说明铭牌（Marking）应标出 manufacturer、type/material、size/flange drilling、year/fabr. no.、nominal pressure、operating pressure、medium temp.、ambient temp.、air supply pressure、conformity/no notified body；§1.2/§1.5/§3.5 明确具体尺寸、材料、使用范围见项目资料（respective documentation/project data documentation/maintenance manual）。
- **官网产品页背景（非手册原文，只作选型背景，不进 quote）**：Wey 官网 `https://www.weyvalve.com/en/products/knife-gate-valves` 当前列：
  - MF Series：Nominal sizes 50–2000 mm；Material Cast iron, Ductile iron；Pressure rating 0–10 bar；Flange drilling PN6, PN10, PN16, ANSI Class 150, BS10-D, BS10-E, AS2129-D, AS2129-E；Face to face EN 558 series 20。
  - MG Series：Nominal sizes 50–800 mm；Material Stainless steel, Ductile iron, Special material；Pressure rating 0–16 bar；Flange drilling PN10, PN16, ANSI Class 150, BS10-D, BS10-E, AS2129-D, AS2129-E；Face to face EN 558 series 20。
  - MH Series：Nominal sizes 100–400 mm；Material Stainless steel, Ductile iron, Special material；Pressure rating 0–25 bar；Flange drilling PN25, ANSI Class 150, ANSI Class 300；Face to face EN 558 series 16。
  - 具体型号、DN、PN、连接/法兰钻孔、材质、介质温度、密封材料、执行机构配置按铭牌、合同与项目资料，不以官网概览替代逐台确认。
- 不并入：现有 `gate-valve` 的 `valve-hugong-hd741h`（液动止回蝶阀）、`valve-avk-s36-s570`（弹性座封楔式闸阀）、`valve-avk-756`（双偏心蝶阀）、`valve-vag-beta200`（弹性座封楔式闸阀）、`valve-claval-580-581`（静音止回阀）及 `penstock` 的 `penstock-weilian-qld`（渠道闸门启闭机）；不并入 AVK 702/715 刀闸阀、DeZURIK KGI/KGC/KSV、Stafsjö、Orbinox、GEFA 等其他厂家刀闸阀，也不并入独立执行器/定位器/气动附件。

### 1.2 结构、驱动与关键部件

- §1.3 Structure and function（Figure 1）：`A Body with seal`（带密封的阀体）、`B Gate`（闸板）、`C Manual actuation`（手动执行）、`D Pneumatical actuation`（气动执行）、`E Electrical actuation`（电动执行）、`F Hydraulic actuation`（液动执行）。手册未给零件号/爆炸图，不补造。
- 阀体与连接：§3.5 `Wey Knife gate valves are installed between two piping flanges with thru bolts and with bolts for body blind holes.`；`Valves of the middle flange design have flanges with through holes.`；MF/MG/MH 提供 wafer type 与 end-of-line valve（Figure 6：Mounting as head valve / Mounting between flanges）。§3.5：管线不对中不得用阀体强行校正；螺栓盲孔不得顶底；不得倾斜，应对角均匀拧紧；法兰螺栓力矩按 Table 1（M16 60、M20 120、M24 220、M27 320、M30 440、M33 600、M36 770 Nm）。螺栓/法兰尺寸数量见项目文件，手册未给逐口径表。
- 密封/阀座相关部件（§5、§6）：body seal（阀体密封；损坏需拆阀更换）、transverse seal（横向密封；可在阀体侧面补填/更换）、sealant between body halves（两片阀体之间密封胶）、gate（闸板）、stem/stem nut/clevis（阀杆/阀杆螺母/连接叉）、packing screws（填料螺栓）、packing pellet（补填料粒）、piston rod seal/cylinder seals（活塞杆密封/气缸密封）。手册未给密封材质牌号、填料截面、密封扭矩或泄漏率。
- 驱动与附件：支持手动（手轮/拉/活塞杆）、气动、液动、电动；电动执行器限位开关/扭矩开关按供应商说明书；手册无独立执行器内部零件号、无控制柜/PLC/传感器故障代码表。§4.4：气动最大罐压不得超过 8 bar；气源按 ISO 8573-1 Class 4/5 干燥过滤（最大尘粒 40 µm、最高粉尘 10 mg/m3、最大残油 5 mg/m3、压力露点低于最低环境温度），电磁阀尽量靠近气缸，闭阀时活塞须持续受压；不得瞬时关闭以免压力冲击。§4.5：液动管路投用前彻底清洗，不得瞬时关闭。§4.6：电动接线遵守当地规范，核对接地；首次电动操作前用手动将闸板置于中间位置；相序错误时限位与扭矩开关无效；关向通常由限位开关切断、例外（磨蚀工况）由扭矩开关切断；开向仅限位开关切断，扭矩开关作过载保护。§3.3：DN400 及以上或重/长执行器非垂直安装时建议现场支撑，管线可能振动时也建议支撑。
- 地脚/端部阀：§1.2 允许按 PED Art. 4(3) 分类作 end-of-line；§3.5 作 head/end valve 时下游侧不得人员可及（`In service, the downstream side must not be accessible for persons.`）；危险介质须用双横向密封及泄漏口并强制接至受控排放。

### 1.3 介质、限值与安装操作维护

**介质、压力、温度（§1.2、§1.4、§3.1、§4）**
- §1.2：Wey 刀闸阀设计用于承压管道切断；按结构、配置与材料可用于 PED 2014/68/EU fluid group 1 和 2，最高 category III；`The max. working pressure must not exceed 0.73-times of the max. nominal pressure at room temperature.`；在爆炸性区域使用时阀门及电气/非电气附件须满足 ATEX RL 2014/34/EU；具体工作限制见项目数据文件与维护手册。
- 手册没有给出 pH、密度、含固率、颗粒/纤维尺寸、介质温度上下限、黏度、试验压力/保压时长、阀门寿命或开关次数上限；仅在 §4.2 提到热气体/热流体须防止人员接触高温表面；§4.3 压力试验不得超过阀门最大允许试验压力（数值见项目文件）。不推算、不套其他厂家数值。
- §3.4 流向/压力方向：双向设计；液体/气体/气力输送固体可 A/B 双向；若带入口侧 wear ring（B）须注意；压力方向优先“against gate bevel preferred (A)”；粉料/颗粒重力卸料（垂直管道）刀口斜面在下侧（B）；在 60–100% 额定压力工况尤其注意优先压力方向。

**安装/调试（§3、§4）**
- §3.1 安装前确认工况（腐蚀、压力、温度、爆炸区域），校正管线不对中，清除防腐层，闸板、阀杆、活塞杆无尘无污。
- §3.2 安装位置须便于检查和维修，阀体小侧留出补填料空间（Figure 2）；室外防雪/冰/恶劣天气遮盖；危险/防爆区遵守附加规定。
- §3.3 按 Figure 3 推荐方位安装，避免其他方位；DN400 及以上重/长执行器非垂直安装需支撑。
- §3.5 运输/储存损伤检查；施工现场保护；补漆不得涂到阀杆、活塞杆、电气附件和外露闸板；喷砂前遮盖；带加长杆时法兰孔与加长杆方向对齐；螺栓过孔/盲孔按 Figure 5；按 Table 1 力矩对称拧紧；检查法兰连接密封；核对静电接地（通常经法兰螺栓，否则接保护线）；电动阀安装后若延迟通电须先接执行器内置加热器防凝露或放干燥剂。
- §4.1 投用前彻底清洁闸板/阀杆/活塞杆，清除砂粒、焊珠、铁锈；粉料/颗粒工况清除受潮粘 Gate 的结块；按工况重新润滑（推荐拒水、耐温、长效润滑剂）。
- §4.2 自动阀门运动可能伤人处须围栏/护罩；热表面隔离；防止控制回路外部干扰导致误动作。
- §4.3 投用前至少全开全关 1 次；管道试压不得超过阀门最大允许试验压力。
- §4.4–4.6 气动/液动/电动调试要求见 §1.2；气动/液动不得瞬时关闭。

**维护（§5、§7 末段）**
- §5.1 危险介质尤其须定期检查向大气侧密封性，发现泄漏迹象须补填料。
- §5.2 每个服务年度至少 4 次操作循环，检查所有部件；严苛工况增加频次。
- §5.3 补填料：长期储存或温度波动可能使横向密封填料收缩而渗漏；先对称拧紧侧面 4 个填料螺栓 1–2 圈；仍漏则退出螺栓、加入填料粒（packing pellet）并用工具压紧，直至不漏；避免单边/过于用力补填料导致闸板偏压阀体卡死；补填料时阀门最好不要处于全工作压力。
- §5.4 密封更换：若通孔 passage 泄漏，多数为阀体密封损坏/磨损；阀体密封只能在阀门从管线拆下后由培训人员按说明更换或返厂。
- §5.5 清洁/润滑：阀杆、拉杆、活塞杆保持清洁并良好润滑；手轮轴承按工况定期润滑，至少每 3 个月一次；带缓冲气缸的活塞杆密封自润滑，气缸任何泄漏需更换全部密封件；电动执行器驱动润滑点按执行器供应商说明书；闸板按工况清洁并轻微润滑。
- §6 与 §7 安全：拆卸前确认管线可能带压、介质危险，采取防护；带压时原则上不得拆执行器；电动执行器断电，气动/液动执行器泄压并断开供气/供油；只拆一侧管道时须先确保阀门不能被误操作，防止闸板误开喷介质/误关夹人；残留沉积物可能有危险。手册未给 LOTO、有限空间、PPE 具体条款，按项目安全门补充。

### 1.4 安全门（B 条目与未知树共用）

- 拆卸/维护前隔离、泄压、排空、切断气/液/电源并防误动作；带压不得拆执行器/阀体/密封（§5.3、§7 末段）。
- 作 head/end-of-line valve 时下游侧人员不可及；危险介质双横向密封泄漏口须接至受控排放（§1.2、§3.5）。
- 自动阀运动部件设护罩/围栏，热表面隔离，防止控制回路误动作（§4.2）；未加护罩的自动阀不得投运（§4.2）。
- 管线不对中不得用阀体强行拉正，法兰螺栓不得顶底、不得倾斜，按对角/交叉顺序和 Table 1 力矩（§3.1、§3.5）。
- 气动/液动不得瞬时关闭以免压力冲击；气动最大罐压 ≤8 bar，仅用干燥过滤空气（§4.4、§4.5）。
- 电动相序正确、接地可靠；相序错误时限位/扭矩开关失效；开向仅限位切断，扭矩开关作过载保护（§4.6、§3.5）。
- 补填料不得单边过量，防止闸板偏压卡死（§5.3）；带压补填料须谨慎，手册写“最好不要处于全工作压力”。
- 严禁超过阀门最大允许试验压力/最大工作压力（0.73×室温最大公称压力）和项目文件限值（§1.2、§4.3）。

---

## 2. 故障表逐行清单（A2）

> 原文位置：§6 `Trouble Shooting`，PDF 第 13 页（页码 13/14）。原表为 3 列 `Trouble` / `Possible Cause` / `Elimination`，无行号；`cause_key` 为本项目按表格从上到下、同一现象组内按 Possible Cause 从上到下编号 `6-r1`–`6-r17`。原表同一原因格内用短横线并列多项原因时拆为独立原因行，但处置格如为多执行器共用段落则照录并保持共用关系，不编造逐条对应关系。

| cause_key | 原文章节 / 页码 / 表位 | 故障现象 Trouble（原文 quote） | 可能原因 Possible Cause（原文 quote） | 处置 Elimination（原文 quote） | 项目译文（原因 → 处置） |
|---|---|---|---|---|---|
| 6-r1 | §6 Trouble Shooting，p13，第1组第1行 | `Leakage at gate in body chest area` | `Transverse seal untight` | `Repacking of transverse seal according to instructions` | 闸板在阀体上部 chest 区域泄漏：横向密封不紧 → 按说明补填横向密封 |
| 6-r2 | §6，p13，第1组第2行 | `Leakage at gate in body chest area` | `Transverse seal damaged` | `Replacement of transverse seal according to instructions, cleaning of valve gate, if neccessary replacement of gate` | 闸板在阀体上部 chest 区域泄漏：横向密封损坏 → 按说明更换横向密封、清洁闸板，必要时更换闸板 |
| 6-r3 | §6，p13，第2组第1行 | `Leakage in bore passage of valve` | `Valve gate not completely closed` | `Open valve slightly and repeat closing action`；`Remove jammed particles`（原表为 Manual / Pneumatically and hydraulically / Electrically actuated valves 三套处置，此句为共同处置之一） | 阀通孔流道泄漏：闸板未完全关闭 → 略微开启再重复关闭动作；清除卡住颗粒（按手动/气动液动/电动分处置） |
| 6-r4 | §6，p13，第2组第2行 | `Leakage in bore passage of valve` | `Jammed particles between gate and body internals` | `Open valve slightly and repeat closing action`；`Remove jammed particles`；`Check, if necessary new setting of clevis, resp. stroke` | 阀通孔流道泄漏：颗粒卡在闸板与阀体内部之间 → 重复关开、清异物；气动/液动必要时重新调整连接叉或行程 |
| 6-r5 | §6，p13，第2组第3行 | `Leakage in bore passage of valve` | `Jammed particles between stem nut, resp. clevis and body chest` | `Open valve slightly and repeat closing action`；`Remove jammed particles`；`Check, if necessary new setting of clevis, resp. stroke` | 阀通孔流道泄漏：颗粒卡在阀杆螺母（或连接叉）与阀体 chest 之间 → 重复关开、清异物；必要时重新调整连接叉/行程 |
| 6-r6 | §6，p13，第2组第4行 | `Leakage in bore passage of valve` | `Body seal damaged` | `Remove valve, replace seals according to instruction` | 阀通孔流道泄漏：阀体密封损坏 → 拆下阀门，按说明更换密封 |
| 6-r7 | §6，p13，第3组第1行 | `Leakage through valve body halves` | `Valve distorted during mounting` | `Untighten flange bolts and re-tighten according to instructions` | 两片阀体之间泄漏：安装时阀门变形 → 松开法兰螺栓并按说明重新拧紧 |
| 6-r8 | §6，p13，第3组第2行 | `Leakage through valve body halves` | `Sealant between body halves damaged` | `Remove valve and replace sealant according to instructions` | 两片阀体之间泄漏：两片阀体之间密封胶损坏 → 拆下阀门，按说明更换密封胶 |
| 6-r9 | §6，p13，第4组第1行 | `Valve gate is not movable` | `Actuating components damaged` | `Check, clean stem or stem nut, replace if necessary, lubricate`；`Check supply pressure`；`Check if current onto solenoid exists`；`Check if motor defect`；`Check if limit switches defect or adjusted`；`Check if gear, stem or stem nut damaged` | 阀门不动作：执行部件损坏 → 手动检查/清洁/更换/润滑阀杆或阀杆螺母；气动/液动查气源压力、电磁阀通电与损坏、液压缸密封；电动查电源、电机、限位开关、齿轮/阀杆/阀杆螺母并清洁润滑或更换损坏件 |
| 6-r10 | §6，p13，第4组第2行 | `Valve gate is not movable` | `Valve clogged` | `remove valve, clen, possibly disassemble completely`（`clen` 原文如此） | 阀门不动作：阀门堵塞 → 拆下阀门清洁，必要时完全解体 |
| 6-r11 | §6，p13，第4组第3行 | `Valve gate is not movable` | `Valve gate contaminated` | `remove valve, clen, possibly disassemble completely`（`clen` 原文如此） | 阀门不动作：闸板污染 → 拆下阀门清洁，必要时完全解体 |
| 6-r12 | §6，p13，第5组第1行 | `Closing or opening stroke ceasing or stagnating` | `Insufficient supply pressure` | `Check supply pressure, possibly increase supply pressure` | 关/开行程中止或停滞：供气/供液压力不足 → 检查供压，必要时提高供压 |
| 6-r13 | §6，p13，第5组第2行 | `Closing or opening stroke ceasing or stagnating` | `Solenoid valve dirty` | `Remove and clean solenoid valve, possibly install filter` | 关/开行程中止或停滞：电磁阀脏堵 → 拆下清洗电磁阀，必要时加装过滤器 |
| 6-r14 | §6，p13，第5组第3行 | `Closing or opening stroke ceasing or stagnating` | `Piston rod seal damaged` | `Remove and clean piston rod seal, exchange and lubricate cylinder seals` | 关/开行程中止或停滞：活塞杆密封损坏 → 拆下清洁活塞杆密封，更换并润滑气缸密封 |
| 6-r15 | §6，p13，第5组第4行 | `Closing or opening stroke ceasing or stagnating` | `Valve clogged` | `Clean valve and lubricate` | 关/开行程中止或停滞：阀门堵塞 → 清洁阀门并润滑 |
| 6-r16 | §6，p13，第6组第1行 | `Pressure loss on supply net` | `Control pipe connection damaged` | `Check pipe connections, tighten, replace if necessary` | 供气/供液管网失压：控制管路接头损坏 → 检查管路连接，紧固，必要时更换 |
| 6-r17 | §6，p13，第6组第2行 | `Pressure loss on supply net` | `Cylinder seals damaged` | `Check and replace cylinder seals, lubricate`；`Check piston rod seal, clean, lubricate` | 供气/供液管网失压：气缸密封损坏 → 检查更换气缸密封并润滑；检查活塞杆密封、清洁并润滑 |

**自检汇总**：6 个现象组、17 条 cause_key（6-r1–6-r17）唯一无重漏；`Leakage at gate in body chest area` 2 条、`Leakage in bore passage of valve` 4 条、`Leakage through valve body halves` 2 条、`Valve gate is not movable` 3 条、`Closing or opening stroke ceasing or stagnating` 4 条、`Pressure loss on supply net` 2 条；同一原因文字 `Valve clogged` 在 6-r10（Valve gate is not movable）与 6-r15（stroke ceasing/stagnating）出现两次，按原表分别保留；原文 `clen`、`resp.`、`Wey Knife gate valves MF, MG, MH are provide` 等拼写照录；无数字故障代码/报警代码；表内无温度、压力、振动、泄漏量或绝缘动作阈值。

### 2.1 原文故障表（PDF 第 13 页文本层逐行照录）

> 以下为 `wey_official.pdf` 第 13 页文本层按阅读顺序的逐字摘录（保留原拼写、短横线与大小写），供逐字子串校验；表格层级以第 13 页页面图像核对（同一 Possible Cause 格内多短横线项拆为 6-r3–6-r5 等）。

```text
6
Trouble Shooting

Trouble
Possible Cause
Elimination
Leakage at gate in body chest area
Transverse seal untight
Repacking of transverse seal according to instructions
Transverse seal damaged
– Replacement of transverse seal according to instructions, cleaning
of valve gate, if neccessary replacement of gate
Leakage in bore passage of valve
– Valve gate not completely closed
– Jammed particles between gate and
body internals
– Jammed particles between stem nut,
resp. clevis and body chest
Manual valves
– Open valve slightly and repeat closing action
– Remove jammed particles
Pneumatically and hydraulically operated valves
– Open valve slightly and repeat closing action
– Check, if necessary new setting of clevis, resp. stroke
– Remove jammed particles
Electrically actuated valves
– Open valve slightly and repeat closing action, check, possibly reset
switches (upon supplier’s recommendation)
– Remove jammed particles
Body seal damaged
Remove valve, replace seals according to instruction
Leakage through valve body halves
Valve distorted during mounting
Untighten flange bolts and re-tighten according to instructions
Sealant between body halves
damaged
Remove valve and replace sealant according to instructions
Valve gate is not movable
Actuating components damaged
Manual valves
– Check, clean stem or stem nut, replace if necessary, lubricate
Pneumatically and hydraulically operated valves
– Check supply pressure
– Check if current onto solenoid exists
– Check solenoid for damage
– Check hydraulic cylinder for damage (seal)
– Clean and lubricate; if necessary replace damaged components
acc. To supplier’s instructions
Electrically actuated valves
– Check if current exists
– Check if motor defect
– Check if limit switches defect or adjusted
– Check if gear, stem or stem nut damaged
– Clean and lubricate; if necessary replace damaged components
acc. to supplier’s instructions
– Valve clogged
– Valve gate contaminated
remove valve, clen, possibly disassemble completely
Closing or opening stroke ceasing or
stagnating
Insufficient supply pressure
Pneumatically and hydraulically operated valves
Check supply pressure, possibly increase supply pressure
Solenoid valve dirty
Remove and clean solenoid valve, possibly install filter
Piston rod seal damaged
Remove and clean piston rod seal, exchange and lubricate cylinder
seals
Valve clogged
Clean valve and lubricate
Pressure loss on supply net
Control pipe connection damaged
Check pipe connections, tighten, replace if necessary
Cylinder seals damaged
– Check and replace cylinder seals, lubricate
– Check piston rod seal, clean, lubricate
```

---

## 3. 与现有条目的差异、阈值、传感器与疑点（A3）

### 3.1 与现有 `gate-valve` 及 `penstock` 条目的差异（不得互套）

- 与 `valve-vag-beta200`（VAG BETA 200 弹性座封楔式闸阀，5 条/12 原因）：VAG 为弹性座封楔式闸阀，故障表为关不上/打不开/阀盖漏/阀杆轴承漏/O 形圈/刮垢环；WEY 为薄闸板刀闸阀，故障表为阀体 chest 横向密封漏、通孔泄漏、两片阀体间漏、闸板不动作、行程中止/停滞、供压网失压。不得把 VAG 的 stem nut、wedge、stem bearing、O-ring、scraper ring、profiled seal 条目套到 WEY，也不得把 WEY 的 transverse seal/body seal/body halves/actuator supply 条目套到 VAG。
- 与 `valve-avk-s36-s570`（AVK S36/S570 弹性座封楔式闸阀，5 条/6 原因）：AVK 为楔式闸阀的阀杆/填料、阀盖/阀体、管道连接、承插/插口、阀难操作等；WEY 没有 AVK 的阀盖螺栓/阀杆填料/管道法兰接头泄漏条目，WEY 的横向密封是刀闸阀阀体 chest 密封，不是 AVK 的阀盖/阀杆填料；不互套，不借用 AVK 的暗杆/推力轴承、扭矩、DN 范围。
- 与 `valve-avk-756`（AVK Serie 756 双偏心蝶阀，5 条/12 原因）：启闭件为蝶板，故障表为噪声/不能操作/阀座漏/汽蚀/操作力矩大；与 WEY 刀闸阀结构、密封、执行机构完全不同，不互套。
- 与 `valve-hugong-hd741h`（上海沪工 HD741H 液动止回蝶阀，9 条/21 原因）：HD741H 为液动止回蝶阀，含液压站、蓄能器、电磁阀、油泵、油缸、压力/保压等条目；WEY 手册只有刀闸阀本体及通用气/液/电执行检查项，不把液压站/蓄能器/油泵/电控箱条目挪入 WEY，也不把 WEY 6-r16/6-r17 供压网失压写成 HD741H 的液压站故障。
- 与 `valve-claval-580-581`（Cla-Val 580/581 静音止回阀，6 条/11 原因）：Cla-Val 为止回阀/静音止回，靠介质开启/关闭；WEY 为主动切断刀闸阀（gate 由执行机构上下移动），不互套。
- 与 `penstock-weilian-qld`（江苏蔚联 QLD 电动螺杆启闭机，4 条/4 原因）：QLD 为渠道闸门启闭机，条目为电机烧损、行程/力矩控制、位置指示等；WEY 为管道压力刀闸阀（wafer/end-of-line），不并入渠道闸门/启闭机、拍门或门槽/导轨，不互套。
- 与同手册系列外：不并入 AVK 702/715、DeZURIK KGI/KGC/KSV、Stafsjö、Orbinox、GEFA、上海沪工/冠龙/苏阀/良工/纽威/塘沽等刀闸阀；本手册不涉及刀闸阀以外的闸阀、蝶阀、止回阀、截止阀、调节阀、减压阀、水泵控制阀、电磁阀或独立执行器/定位器/气动附件。

### 3.2 阈值、传感器与仪表口径

- 手册无温度、压力、压差、振动、噪声、泄漏量、绝缘、扭矩、开度或动作次数传感器/报警定值；§1.4 铭牌列 nominal pressure、operating pressure、medium temp.、ambient temp.、air supply pressure，但手册未给具体数值，不得补造。
- §1.2 `max. working pressure must not exceed 0.73-times of the max. nominal pressure at room temperature` 是压力上限规则（不是报警/跳闸值）；具体 nominal pressure 以铭牌/项目资料为准。
- §3.5 Table 1 螺栓力矩（M16 60、M20 120、M24 220、M27 320、M30 440、M33 600、M36 770 Nm）是安装螺栓紧固力矩，不是执行器/阀门动作力矩；不得把螺栓力矩写成手轮/执行器操作力矩。
- §4.4 气动最大罐压不超过 8 bar、气源 ISO 8573-1 Class 4/5（40 µm/10 mg/m³/5 mg/m³）是供气品质/压力上限；§4.5 不得瞬时关闭（防压力冲击），无关闭时间数值；§5.2 每年至少 4 次操作循环是维护周期，不是报警阈值。
- §4.6 电动执行器相序错误时限位/扭矩开关无效；开向限位切断、扭矩开关作过载保护；扭矩/限位整定值见执行器供应商说明书，手册未给数值。
- 传感器/附件：无 PLC、无温度/振动/压力/流量/开度传感器故障表；只有限位开关（limit switches）、扭矩开关（torque switches）、电磁阀（solenoid valve）、执行器内置加热器（electric actuator integral heater）等启闭控制附件；B 不得生成传感器报警代码条目。

### 3.3 疑点与边界

1. **无 DN/PN/温度/材质矩阵**：手册正文未列 MF/MG/MH 的 DN、PN、压力/温度上下限、材质/密封牌号；官网产品页概览仅作选型背景，具体参数按铭牌与项目资料，不写成手册结论。
2. **型号写法**：封面 `MF/MG/MH`；正文 §3.5 写 `Wey Knife gate valves MF, MG, MH are provide as wafer type valve and as end-of-line valve.`，不拆分成三个独立 series，三系列共用同一手册/故障表；具体某项目是 MF/MG/MH 哪一型按铭牌。
3. **多原因共用处置**：6-r3–6-r5 在原表中共用一组按 Manual / Pneumatically and hydraulically / Electrically actuated valves 分列的处置，且原表把这些处置合并在一个合并单元格中；B 建条目时保留共用处置关系，不强行把每条原因与单一处置逐条一一对应，也不把三套执行器处置混成一条不区分。
4. **重复原因**：`Valve clogged` 在 `Valve gate is not movable`（6-r10，处置 `remove valve, clen, possibly disassemble completely`）与 `Closing or opening stroke ceasing or stagnating`（6-r15，处置 `Clean valve and lubricate`）分别出现，按原表保留两条 cause_key，不合并；`clen` 为原文拼写错误，照录并注疑为 `clean`，不擅改原文。
5. **横向密封泄漏修复与安全**：§5.3 补填料写“最好不在全工作压力下”，不是“可带压作业”的许可；B 安全门须写隔离/泄压/防误动作，不得写成带压拆阀。
6. **故障表无“法兰垫片/接头泄漏”“阀杆填料泄漏”“独立阀难操作”“独立执行器电气故障”条目**：这些在安装/调试/维护正文有检查要求（§3.5、§4、§5.5），但不在 §6 故障表内；B 不新增原因，不把正文检查项改写成故障表原因，除非主审另行裁定“案例补充”并走 triage 变更流程。
7. **无噪声/振动/汽蚀/水锤损伤条目**：§4.4/§4.5 仅警告不得瞬时关闭以免压力冲击；§6 无噪声、振动、汽蚀、水锤损伤原因，不补造。
8. **执行器内部故障边界**：§6 6-r9、6-r12–6-r17 列出执行部件损坏、供压不足、电磁阀脏、活塞杆密封/气缸密封损坏、控制管路损坏等通用项，并注明按手动/气动/液动/电动分别检查；但手册明确电动执行器详见其各自供应商说明书（§4.6），不把独立电动执行器内部故障表、PLC/变频器故障代码、气动附件/定位器故障表并入本系列。unknown-tree 是否单列刀闸阀分支由主审 B 阶段决定，A 未改 unknown-tree。
9. **同厂其他/新版手册差异（不并入本系列故障表）**：核对 Wey 官网时另见两份 WEY 刀闸阀手册——（a）2021-12-23 通用版《WEY KNIFE GATE VALVES — Instruction, Operation and Maintenance Manual》（`Wey_Knife_Gate_Valve_en.pdf`，Edition No. 1221-R2，17 页），未限定 MF/MG/MH 具体系列，其 §6 在 `Leakage through valve body halves` 组新增一条原因 `Loose bolts from transport or vibration during service` → `Tighten body bolts in leaking area to the recommended torque value (See Chapter 3.8)`（对应 17 页版第 3.8 节螺栓力矩，非本手册 Table 1）；（b）WEY VN/VS 专用手册（`2_30_14_en.pdf`，Version 2016.07，14 页，封面 `WEY KNIFE GATE VALVE VN/VS`）故障表未含 `Loose bolts...` 该条，其余与本手册同为 17 条原因。当前选定 MF/MG/MH 2.30.12 2016.07 手册无 `Loose bolts from transport or vibration during service` 这一行；B 不得把该新版/通用版新增原因或 2021 版第 3.8 节力矩值直接写入本系列 6-r1–6-r17 或篡改选定手册的 quote。若主审认为应按最新通用版覆盖 MF/MG/MH，需另行裁定改选主源并重做 A 区，而不是在 B 中混版。

### 3.4 安全门原文依据与项目补充边界

- §7 末段：`Before removing the valve, consider that the pipe system can be under pressure and that hazardous media could get into the environment. Respective precaution measures must be taken.`；`Actuators must, in principle, not be removed if pipeline system is under pressure.`；`Electric actuators must be made current less, respectively disconnected from circuit.`；`Pneumatic and hydraulic actuators must be pressure less and disconnected from supply lines.`；`ensure before that the valve cannot be operated.`；`Unintentional opening of the valve can be hazardous to people and environment due to drain-off of service medium.`；`Unintentional closing can be very harmful, if a person (or body part) is within the area of the valve gate travel.`
- §3.5：`In service, the downstream side must not be accessible for persons.`；`For hazardous service media double transverse seals with respective leakage ports are incorporated and must be compellingly connected to ensure a controlled drain-off of possible leak fluids.`
- §4.2：`For automated valves installed in an area where valve movement could be dangerous for people (or animals/objects), it must be ensured by the user on-site that all moving parts are fenced with a suitable cover or protection shield.`；`Unprotected valves must not be commissioned.`
- §4.4：`Preventive measures must be taken, that the maximum tank pressure is not exceeding ( 8 bar), also not in a breakdown situation.`；`For operation of the actuator use only dry, filtered air acc. Class 4/5 ISO 8573-1`。
- §4.6：`With wrong phase sequence, limit and torque switches are ineffective.`
- §3.5 螺栓：`Wrong assembly. Tightened bolts shall not touch the bottom of the tapped blind holes.`；`No tilting, steady crosswise tightening.`；`Piping system misalignments must never be corrected using the valve body.`
- 项目安全门补充（非手册原文，条目中标“项目补充”）：LOTO/上锁挂牌、有限空间作业许可与气体检测、临水/高处防坠、吊装、PPE、介质残留洗消；CJJ 60-2011 相关条文如引用须与项目既有安全门口径一致。

### 3.5 未解/待主审确认

- 1）line id 采用建议 `valve-knife-wey-mf-mg-mh` 还是主审统一为 `valve-knife-wey`（A 区文件按前者命名，主审可改）。
- 2）新 type id `knife-gate-valve` 的中文名、归属 `valve-gate` 大类的层级、alias/unknown-tree 由主审 B 阶段确认；A 未改 catalog/unknown-tree。
- 3）6-r9 的 `Actuating components damaged` 是笼统“执行部件损坏”，处置按执行器类型分列；B 建条目时可保留为一问分支，不扩写成具体轴承/齿轮断裂等手册未写原因。
- 4）6-r3–6-r5 是否拆为独立 triage 分支（闸板未关到位 / 闸板与阀体间卡颗粒 / 阀杆螺母或连接叉与阀体 chest 间卡颗粒）由 B 按可观察现场表现设计，不在 A 阶段改 faults。
- 5）手册 §1.4 铭牌和 §3.5 螺栓表没有 DN/PN 逐档值，官网产品页背景是否有版本差异需主审复核；本摘录已明确“官网背景非手册原文”。

---

## 4. A4 实际改动文件

- 新增：`references/manuals/valve-knife-wey-mf-mg-mh.md`（A 岗唯一仓库文件；未改 catalog/faults/cases/tests/scripts/docs/unknown-trees，未运行 git）。
- 已填写共享施工单 A 区。