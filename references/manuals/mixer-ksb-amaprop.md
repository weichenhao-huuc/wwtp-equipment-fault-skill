# KSB Amaprop 潜水搅拌机 Installation/Operating Manual 摘录（Mat. No. 01070280，2021；附 2013 版交叉核对）

- 文档：`Submersible Mixer Amaprop — Installation/Operating Manual`（Original operating manual）
- 厂家：KSB SE & Co. KGaA（Frankenthal）
- 文档号 / 版本 / 日期：`Mat. No.: 01070280`；版权 `© KSB SE & Co. KGaA, Frankenthal 08/03/2021`；页脚 `1592.89/14-EN`
- 页数：66 页 PDF（正文 `1 of 66`–`66 of 66`），无缺页
- 语言：英文
- 原文链接（主源）：https://www.bluetec.com.tr/wp-content/uploads/2024/03/KSB-Amaprop-Isletme-Talimati.pdf
- 来源性质：KSB 土耳其经销商 Bluetec Endüstri 站点公开托管的 PDF，非 `ksb.com` 官网直链；文件为 KSB 原版 2021 手册（含 KSB 页眉/页脚、Mat. No.、版权与完整章节），未取得 KSB 官网正式文档库直链。A1 需主审按“厂家手册的经销商托管副本”口径确认。
- 旧版交叉核对：Goodnal STP ST041 项目 vendor manual《KSB Amaprop Installation and Operating Manual》（`GDSTP-24130-MAN-0004_P1`，2013，60 页，ManualsLib 第三方镜像 `https://www.manualslib.com/manual/2317796/Ksb-Amaprop-Gdstp-24130-Man-0004-P1.html`）；仅用于版本差异核对，不作 quote 主源。
- 本地副本：`C:\Users\31315\AppData\Local\Temp\ksb_amaprop\KSB-Amaprop-Isletme-Talimati.pdf`（6.4 MB）；逐页文本提取副本 `...\KSB-Amaprop-Isletme-Talimati.txt`
- 摘录日期：2026-12-29
- 说明：本文件只摘录项目会引用的范围、参数、安全门和故障表，非全文。**本轮按手册 `Mat. No. 01070280`（2021）建 line，只收该手册表 5 设计代号覆盖的 Amaprop；不并入 2024 年新一代 Amaprop（IE5 同步磁阻等 2021 手册未列规格）、Amaprop 1000 的样本、Amamix、Amaline、AmaRoc、AmaPorter 及 `mixer-hengfengtai`。** 主审终裁：本机实际为潜水搅拌机（Submersible mixer），按目录边界归入 `submersible-mixer` 作为第三 active 系列，不修改 `mixer` 子类边界；line id 保留 `mixer-ksb-amaprop`（与 `mixer-ksb-amamix` 同前缀），手册文件名与条目路径保持 `references/manuals/mixer-ksb-amaprop.md`。

## 0. 选型结论与候选对比（A1 结论，先看）

**结论：主审接受 KSB 2021 版《Installation/Operating Manual Amaprop》作为 Amaprop 系列主源并接受 Bluetec 经销商托管副本（原版完整手册、非 ksb.com 官网直链，如实标注）；按设备实际归入 `submersible-mixer` 第三 active 系列，line id 保留 `mixer-ksb-amaprop`，不修改 `mixer` 子类边界。**

理由：
- 原版完整手册 66 页，含安装、试车、运行限值、维护、传感器测试、拆装和润滑，第 8 章第 51 页 `Trouble-shooting` 表 16 为 A/B/C/D 四现象列 × 13 条原因行的结构化故障表，每条均有 `Possible cause` 和 `Remedy`，满足“完整手册 + 故障表”的内容门槛。
- 手册明确覆盖 KSB Amaprop 一个系列、规格 1000–2500 与 1801，结构为卧式整机潜没、带齿轮箱、ECB 自清洁轴流叶轮、串联双道双向机械密封，和 `mixer-hengfengtai` 顶入式立式搅拌装置不是同一结构；和 `submersible-mixer` 的 Amamix 则是同大类不同系列（Amaprop 带齿轮箱，Amamix 无齿轮箱），不得互套故障表/阈值。
- 主要风险：①设备归类与任务单 `mixer` 冲突；②来源为经销商托管而非 KSB 官网直链；③2021 手册表 7 最低液位公式与其算例存在数值不一致（见 A3），B 必须按具体型号/数据表核对，不能把算例 3.18 m 当通用阈值。

候选对比：

| 候选 | 资料性质 | 优点 | 缺什么/为什么不选 |
|---|---|---|---|
| **KSB Amaprop 2021 IOM（Mat. 01070280，66 页，Bluetec 托管）** | 经销商站点托管的 KSB 原版完整手册 | 覆盖范围、安装、运行限值、维护、传感器、故障表 13 行齐全 | 非 KSB 官网直链；设备归类与 `mixer` 冲突；表 7 液位算例与表值不一致 |
| **KSB Amaprop 2013 Goodnal STP vendor manual（60 页，ManualsLib 镜像）** | 项目 vendor manual 的第三方镜像，版权 KSB Aktiengesellschaft Halle | 可核对旧版差异（页数、biogas 变频要求、润滑油量、液位表/公式） | 旧版、第三方镜像；不用作 quote 主源；p44 故障表全文未能从镜像提取，未逐行替代 |
| **KSB Amaprop 2024 样本（第三方托管）** | 产品样本，非 IOM | 可核对更新代际的型号/IE5 等新规格 | 无故障表，不能当手册；且含 2021 手册未覆盖的新规格，不能纳入本 line |
| **KSB 官网产品页 / 2024 新品新闻** | 厂家产品宣传 | 可交叉核对 Amaprop 名称、齿轮箱/密封结构 | 产品页/新闻，无故障表，非完整手册 |
| **道客巴巴/豆丁《推流器维修及其安全技术规程》** | 未署名企业内部规程（文库副本），适用型号写 Amaprop V88-1600/54URG | 有故障现象/原因/排除表，可作边界线索 | 无厂家落款/版本/日期，无具体污水厂/事件/处置结果；属维护规程非 L2 案例，不能当主源或案例 |
| **KSB Amaprop 采购/维修公告（莒县水务、重庆水务、合肥王小郢、常州城北、中信兰州等）** | 水务集团/水司采购或中标公告 | 可证明在役型号和维修需求 | 采购公告/中标公告无完整“具体故障事件—检查—处置结果”，按任务口径只作 C3 边界，不挂原因、不作案例 |

## 1. 范围、结构、型号与主要参数（A1 手册卡）

### 1.1 设备名称与结构（§4.3–§4.6，PDF 第 16–18 页）

- 设备名称：潜水搅拌机（Submersible mixer），`Amaprop®`。
- 用途原文：“Submersible mixer with self-cleaning propeller for handling municipal or industrial waste water and sludges, as well as for use in biogas systems.”
- 结构原文（§4.5、§4.6）：
  - “Fully floodable submersible mixer”“Horizontal installation”
  - “Axial propeller”“Self-cleaning ECB propeller”
  - “Three-phase asynchronous squirrel-cage motor”
  - “Two bi-directional mechanical seals in tandem arrangement, with liquid reservoir”
  - “Additional leakage chamber between the seat ring holder and the gear unit”
  - “Grease-packed rolling element bearings sealed for life in motor”“Oil-lubricated rolling element bearings in gear unit”
  - §4.6：“Submersible mixer with gear unit and self-cleaning propeller (5) for mixing and keeping in suspension municipal or industrial waste water and sludges.”
- 结构要点：整机潜没、卧式安装；电机—齿轮箱—齿轮轴—ECB 自清洁轴流叶轮；电机内为终身密封润滑脂滚动轴承，齿轮箱内为稀油润滑滚动轴承；齿轮轴处两道串联双向机械密封，中间有润滑油腔；油腔与齿轮箱之间另有泄漏腔，可选装泄漏传感器；电机内设绕组 PTC 温度传感器和泄漏电极 B2。
- 不并入：顶入式/立式/侧入式/底入式搅拌机（含 `mixer-hengfengtai`）；Amamix（无齿轮箱）、Amaline、AmaRoc、AmaPorter；2024 年后新一代 Amaprop（IE5 同步磁阻等 2021 手册未列规格）；其他厂家潜水搅拌器/推流器；独立电机、减速机、控制柜内部元件。

### 1.2 覆盖型号/规格（§4.3 表 5，PDF 第 16 页）

表 5 设计代号示例：`Amaprop V 042 2500 / 5 4 UPG IE3`

- 系列：`Amaprop`
- 叶轮材质：`V` = Composite material（复合材料）
- 公称转速：`42` = Nominal speed of the axial propeller [rpm]（示例值；具体按型号/铭牌）
- 规格/叶轮公称直径：`1000, 1200, 1400, 1600, 1800, 1801, 2000, 2200, 2500` [mm]
- 电机规格：`11, 15, 22`（Amaprop 1000）；`1, 2, 3, 4, 5, 7`（Amaprop 1200 to 2500）
- 电机极数：`4`
- 电机变型：`UP` = Non-explosion-proof, for fluid temperatures of up to 40 °C；`YP` = Explosion-proof `II2G Ex db h IIB T4 Gb`, for fluid temperatures of up to 40 °C
- 壳体材质：`G` = Grey cast iron
- 电机效率等级：空白 = No efficiency classification；`IE3` = Premium Efficiency（脚注说明 IEC 60034-30 对潜水搅拌机不具约束力）
- 边界：上述范围为 2021 手册表 5；2024 年样本/新一代出现的 IE5 同步磁阻等 2021 手册未列规格不在本手册范围，不登记为本 line 型号。具体功率、电压、频率、转速、电流、重量按铭牌；手册不给逐型号性能表。

### 1.3 主要技术参数与限值（按手册原文）

**安装/试车：**
- 接地导体电阻（§7.2.1.2）：“The resistance must be lower than 1 Ω.”
- 绝缘电阻（§7.2.1.1）：最大测量电压 `1000 V`；绕组对机壳、绕组温度传感器对机壳绝缘电阻“must not be lower than 1 MΩ”；低于 1 MΩ 时分别测电缆和电机；电缆低于 1 MΩ 判为 defective 并更换；电机绝缘过低则绕组绝缘 defective，“must not be returned to service”。
- 电机温度传感器（表 9）：端子 `10 and 11`，电阻 `100 to 1000 Ω`；超差时断开电缆在电机内部复测，仍超差则更换绕组。
- 电机泄漏电极（表 10）：端子 `9 and earth conductor (PE)`，电阻 `> 60 kΩ`；低于该值提示水进入电机，需打开电机段检修。电极继电器 `K1` 跳闸电阻 `3 and 60 kΩ`；DANGER 条要求电压 `< 30 V AC`、跳闸电流 `< 0.5 mA`。
- 机械密封泄漏传感器（可选，表 11）：端子 `6 and 7`，电阻 `> 60 kΩ`；低于该值提示泄漏腔进液，需检查泄漏腔。电极继电器要求：传感器回路 `10 to 30 V AC`、跳闸电流 `0.5 to 3 mA`（相当于 `3 to 60 kΩ`）。
- 泄漏腔检查（§7.2.1.5.3）：无泄漏或运行多年后少量（`less than 0.2 litre`）属机械密封正常；超过 `0.2 litres` 判为机械密封 defective，必须更换。
- 回装后泄漏试验（§7.5.4）：在润滑剂加注口进行；试验介质 compressed air；试验压力 `0.5 bar maximum`；保压 `2 minutes`；“The pressure must not drop during the test period.”
- 最小液位（§6.2.2.1 表 7）：`h1 = 0.20 m`（沼气应用 `0.30 m`）；`h2 = (nSubmersible mixer / nmax)² × h2*`；`h2* = 1.00 m`（Amaprop 1000 为 `0.75 m`）；`Wt = Ø D + h1 + h2`。**注意：同页算例 `Amaprop V 40-2500/44`、n=40、nmax=46 取 `h2* = 0.50 m`，得 `h2 = 0.38 m`、`Wt = 2.50 + 0.30 + 0.38 = 3.18 m`，与表 7 的 h2*=1.00 m 不一致；B 不得把 3.18 m 作为通用阈值，需按具体型号/工艺向 KSB 或数据表确认。**
- 启动频率（表 6）：`Maximum frequency of starts` 每小時 `10` 次；适用于 mains start-up（DOL/星三角/自耦/软启动），不适用于变频器运行。
- 电压偏差（§6.2.3）：普通型最大 `±10%`，防爆型 `±5%`；相间电压差不得超过 `1%`。
- 变频运行（§5.4.1.3、§6.2.4）：仅适用 VSI + PWM，载波频率 `1 and 16 kHz`；电流限值设 `max. 1.2 times the rated current`；启动斜坡“maximum 5 seconds”；最早 `2 minutes` 后才允许变速控制；运行时只利用额定功率 `P2` 的 `95 %`；频率范围 `25 to 50 Hz`；沼气应用 `30 to 50 Hz`。沼气系统：`Amaprop 1000` 可在 50 Hz 电网运行，`Amaprop 2500` 必须用变频器。
- 频率/温度/介质：`UP`/`YP` 设计代号均写 fluid temperatures up to `40 °C`，但手册反复要求以数据表/铭牌最高温度为限；手册规定结冰条件下不得运行；密度、含固量按数据表，手册未给数值；磨损性介质应把维护间隔减半。
- 电机/防护（铭牌图 6 示例）：`IP 68`、`SUBM. MAX. 30 m`、`CLASS F`、`3~`、`S1`；具体 kW/V/Hz/A/cosφ/min⁻¹按铭牌。

**维护与润滑（§7.2，PDF 第 36–42 页）：**
- 每 `8000 operating hours`（至少每年一次）：绝缘电阻测量、检查动力电缆、目视检查卸扣/吊绳。
- 每 `16000 operating hours`（至少每三年一次）：检查传感器、更换润滑剂。
- 每五年：General overhaul；超过 5 年的潜水搅拌机建议更换全部弹性体密封。
- 机械密封润滑油量（表 12）：所有规格 `1.9 l`；齿轮箱油量（表 13）：`SP 189`（轴中心高 158 mm）`1.9 l`；`SP 190/SP 190 X`（轴中心高 192 mm）`2.6 l`；Amaprop 1000 带 pitch adapter（15° 或 30° 向上俯仰）`4.3 litres`。
- 齿轮油品质：流体温度 `≤45 °C` 用 ISO VG 320；`45 °C to 60 °C` 用全合成 CLP 320 PAO。

### 1.4 安全门（按手册原文摘录，缺项须 B 补项目安全门）

1. “Never start up the submersible mixer when there are persons inside the tank.”“Disconnect or electrically disable the submersible mixer before entering the tank.”（§5.1）
2. “Never place your hands, other body parts or foreign objects into the propeller or propeller intake area.”（§5.1、§5.5）
3. “Never allow an explosion-proof submersible mixer to run dry!”“Never allow the liquid level to drop below the submersible mixer during mixer operation (not even for short periods).”（§5.4.1.2）
4. “Always operate the submersible mixer in fully submerged condition only (incl. propeller).”“Observe the minimum level of the fluid handled.”（§6.2.2.1）
5. 启动前须确认：“The submersible mixer is correctly mounted to the submersible mixer stand.”“The submersible mixer is electrically connected to all protection devices in accordance with regulations.”“Operating data, lubricant level and direction of rotation have been checked.”（§6.1.1）
6. “Do not re-start the submersible mixer before it has come to a standstill.”“Never start up a submersible mixer running in reverse rotation.”（§6.1.2）
7. 转向检查：“Propeller rotation must be clockwise (see rotation arrow on housing).”；检查时设备须完全在液外，“Run the submersible mixer for a short period of time only (max. 1 minute) when checking the direction of rotation.”“Never lower the submersible mixer into the fluid while checking the direction of rotation.”（§5.5）
8. “Never start up a submersible mixer with incompletely connected power cable or non-operational monitoring devices.”（§5.4.1.4、§5.4.2）
9. “Never operate a submersible mixer without operational temperature monitoring equipment.”；防爆型须用带手动复位且 ATEX 认可的 thermistor tripping unit（§5.4.1.4.1）。
10. 泄漏电极连接：“Voltages must be < 30 V AC and tripping currents < 0.5 mA.”；电极继电器跳闸必须使搅拌机停机（§5.4.1.4.2）。
11. “Never retrofit an explosion-proof submersible mixer with such a leakage monitor in the leakage chamber.”（§5.4.1.4.3）
12. 严禁带电触摸运行设备：“Make sure that the submersible mixer cannot be touched during operation.”（§5.4.2）
13. 检修前置：“Always make sure the electrical connections are disconnected before carrying out work on the submersible mixer.”“Make sure that the submersible mixer cannot be started up unintentionally.”（§6.3.1、§7.1）
14. 防爆检修：“Always perform maintenance work on explosion-proof submersible mixers outside potentially explosive atmospheres only.”；“Only use original screws/bolts on explosion-proof submersible mixers.”；火焰路径不得损伤；封闭防爆腔的螺纹连接须涂 `Loctite type 243`（§7.1、§7.5）。防爆型禁止外部等电位连接改造：“Explosion-proof submersible mixers installed in a tank must never be retrofitted with an external potential equalisation connection!”（§5.4.2）
15. 吊装：“Never suspend the submersible mixer by its power cable.”“Never use the lifting ropes included in KSB's scope of supply for lifting loads other than the KSB product supplied.”（§7.1）
16. 检修前冷却、去污：热表面待冷却到环境温度；有害流体须去污、冲洗并附去污证书（§6.3.1、§7.3、§7.4）。
17. **手册缺项（非原文）**：手册没有完整的 LOTO 上锁挂牌程序、有限空间作业许可、池边/临水防坠、吊装专项方案、动火许可、气体检测；只在进入池体、检修、吊装处要求断开/隔离电源、防止意外启动。B 条目必须按项目安全门补足，不能把本手册当完整安全规程。
18. **传感器/保护整定值只适用于本手册对应型号**：PTC、泄漏电极、机械密封泄漏传感器、绝缘、接地等数值不得套到 Amamix、ABS RW、恒丰泰或其他厂家。

### 1.5 故障章节位置与表结构

- 章节：第 8 章 `Trouble-shooting`，第 `51 of 66` 页（PDF 第 51 页）`Table 16: Trouble-shooting`。
- 现象列（原表横向 A–D，逐字）：
  - A `Submersible mixer does not generate flow`
  - B `Insufficient flow`
  - C `Excessive current/power input`
  - D `Vibrations and noise during mixer operation`
  - 注：任务单摘要写“Excessive current/power consumption”，但原表实际印 `Excessive current/power input`，以原表为准。
- 表结构：三列（A/B/C/D 现象勾选；`Possible cause`；`Remedy`），纵向 13 条原因行；无编号列，本文件按全表连续编号 `8-r1`–`8-r13`。原表每行只勾选对应现象列，未勾选列照录为 `-`。
- 章首 WARNING：“Improper work to remedy faults — Risk of injury! For any work performed to remedy faults, observe the relevant information given in this operating manual and/or in the product literature provided by the accessories manufacturer.”；表前注：“If problems occur that are not described in the following table, consultation with the service is required.”
- 手册无数字故障代码表；不以“故障代码”叫法补造代码。

## 2. 故障表逐行清单（A2）

> 以下 quote 均取自 2021 PDF 第 51 页 `Table 16: Trouble-shooting` 原文；`✘` 表示原表该现象列有勾选，`-` 表示原表该列为空。原文标点、大小写、缩写照录。

| cause_key | A | B | C | D | 原文 `Possible cause`（quote） | 原文 `Remedy`（quote） | 备注 |
|---|---|---|---|---|---|---|---|
| 8-r1 | - | ✘ | - | - | `Unfavourable installation of submersible mixer` | `Check installation – Check the flow area for obstacles and remove.` | 仅 B（流量不足）；原文破折号为 en dash |
| 8-r2 | - | - | ✘ | ✘ | `Propeller covered in solids; density of fluid handled is too high` | `Clean the propeller, check power data and direction of rotation.` | C、D；同一原因含“固体覆盖”和“介质密度过高”两项，按原文不拆行；“covered in solids”不改写为“缠绕纤维” |
| 8-r3 | - | ✘ | - | ✘ | `Propeller damaged` | `Replace the propeller.` | B、D；只写 damaged，未写断裂/腐蚀 |
| 8-r4 | - | ✘ | ✘ | ✘ | `Wrong direction of rotation` | `If the direction of rotation is incorrect, check the electrical connection of the submersible mixer and the control system if necessary.` | B、C、D；无 A（不出流）勾选 |
| 8-r5 | - | - | ✘ | - | `Wrong supply voltage` | `Check mains voltage; check electrical cable connections` | 仅 C；原文句末无句号 |
| 8-r6 | ✘ | - | - | - | `Motor is not running due to lack of power supply.` | `Check electrical installation, inform electric utility company.` | 仅 A（不出流） |
| 8-r7 | ✘ | - | - | - | `Motor winding or power cable are defective.` | `Replace by new original KSB parts or contact KSB.` | 仅 A；绕组/电缆二选一，按原文保留“or” |
| 8-r8 | - | - | - | ✘ | `Defective rolling element bearing` | `Contact KSB.` | 仅 D；原文未限定电机轴承或齿轮箱轴承，B 不得擅自限定部位 |
| 8-r9 | - | ✘ | ✘ | - | `In case of star-delta configuration: motor running in star configuration only` | `Check star-delta contactor.` | B、C；D 未勾选；原文无句号 |
| 8-r10 | - | ✘ | - | ✘ | `Liquid level in the tank is too low.` | `Check level control equipment.` | B、D；仅液位过低，不是“密度过高” |
| 8-r11 | ✘ | - | - | - | `Winding temperature monitor has tripped as a result of excessive winding temperature.` | `Have cause determined and eliminated by qualified and trained personnel.` | 仅 A；温度监控动作 |
| 8-r12 | ✘ | - | - | - | `Motor has been tripped by leakage monitor.` | `Have cause determined and eliminated by qualified and trained personnel.` | 仅 A；电机泄漏监控动作 |
| 8-r13 | ✘ | - | - | - | `Mechanical seal monitor has tripped.` | `Have cause determined and eliminated by qualified and trained personnel.` | 仅 A；机械密封泄漏监控（可选）动作 |

**行数汇总**：13 条原因行；A 现象 5 行（r6、r7、r11、r12、r13）；B 现象 5 行（r1、r3、r4、r9、r10）；C 现象 4 行（r2、r4、r5、r9）；D 现象 5 行（r2、r3、r4、r8、r10）。**校验：A=5，B=5，C=4，D=5；13 行全覆盖，无重漏。** 无数字故障代码；r11/r12/r13 的处置相同但原因分别是绕组温度、电机泄漏、机械密封泄漏，**不得合并**。

## 3. 与相邻设备的边界、常见误判、unknown-tree 对照与疑点（A3）

### 3.1 分类与相邻系列边界（重要，交主审）

- **任务单 vs 目录冲突（主审已裁定）**：任务单原写“设备类：`mixer`（搅拌机）”“为 `mixer` 子类新增第二个 active 系列，现有 active 仅 1 条 `mixer-hengfengtai`”。但本手册设备为 **Submersible mixer（潜水搅拌机）**；目录 `dosing-mixing / mixer` 的 `excludes` 明确写“潜水搅拌器（整机在水下）”，`mixer-hengfengtai` 的 note 与 `mixer-hengfengtai.md` 也明确“不并入潜水搅拌器/推流器”。同时 `dosing-mixing / submersible-mixer` 当前为 active（已有 `abs-rw400-650-ng`、`mixer-ksb-amamix` 两个 active 系列）。主审裁定：按设备实际归入 `submersible-mixer` 作第三 active 系列，不修改 `mixer` 子类边界、不并入 `mixer-hengfengtai`；line id 保留 `mixer-ksb-amaprop`（与 `mixer-ksb-amamix` 同前缀），手册文件名与条目路径保持 `references/manuals/mixer-ksb-amaprop.md`。
- **与 `mixer-hengfengtai`**：恒丰泰是罐顶干式安装、电机—减速机—长轴—多级桨叶，轴封在液面以上；Amaprop 是整机潜没、卧式安装、带齿轮箱和两道串联机械密封，靠导杆/支架固定在池内。二者故障表、参数、传感器、安全门不能互套；恒丰泰的减速机漏油/中间底支撑/轴封附件不能挂到 Amaprop；Amaprop 的 PTC/泄漏电极/最低液位也不能套到恒丰泰。
- **与 `mixer-ksb-amamix`**：二者同为 KSB 潜水搅拌机，但 Amamix 无齿轮箱、电机直联；Amaprop 手册 §4.5/§4.6 明确有 gear unit、齿轮轴、齿轮箱油润滑滚动轴承、齿轮箱油量（SP 189/SP 190X）和 pitch adapter 4.3 L。Amaprop 8-r8 `Defective rolling element bearing` 原文不限定电机或齿轮箱轴承，B 不能套用 Amamix 的“电机径向轴承”写法；Amaprop 故障表为 13 行，Amamix 为 15 行，不得互用 cause_key/阈值/案例。
- **与 `abs-rw400-650-ng`**：ABS RW 为 7 条项目符号故障（无结构化 A-D 表）、无齿轮箱；Amaprop 为 A-D 四现象列 13 行表、带齿轮箱；转向、液位、密封、传感器数值均不得互套。
- **与 Amaprop 2024 新一代/样本**：2024 年样本/新闻出现 IE5 同步磁阻等 2021 手册未列规格，本 line 只按 2021 手册表 5 的规格/型号/变体，样本只作产品背景，不作 quote 或扩大型号覆盖。
- **与齿轮/齿轮箱**：8-r8 只写 `Defective rolling element bearing`（滚动轴承），没有“齿轮磨损/断齿/齿轮箱堵转”独立原因行；C 区检索到的采购公告提到“齿轮包 Z1–Z4”“齿轮箱堵转”，但采购公告不能新增原因；B 不得把“齿轮磨损/堵转”写成 8-r8 的原文 quote，也不得新增手册没有的条目。

### 3.2 常见误判（读表时容易挂错）

- `8-r1` 是“安装位置不利”，不是“安装螺栓松动”或“支架断裂”；`8-r1` 处置是“Check installation – Check the flow area for obstacles and remove.”，未写紧固螺栓/更换支架。
- `8-r2` 原因是一行内两项：“Propeller covered in solids; density of fluid handled is too high”；不能拆成两条原因，也不能把 `covered in solids` 改写成“缠绕纤维”“叶轮缠塑料袋”；处置含“check power data and direction of rotation”，不只是清理叶轮。
- `8-r4` 勾选 B/C/D，未勾 A；不要写成“不出流”条目。`8-r9` 勾选 B/C，未勾 D；原文限定“star-delta configuration: motor running in star configuration only”，不要扩大到所有电机/所有启动方式。
- `8-r8` 仅勾 D（振动和噪声），原文 `Defective rolling element bearing` 未限电机/齿轮箱；不能把现场“电机轴承坏”直接写成型号级结论，也不能把齿轮箱齿轮磨损混入。
- `8-r11`/`8-r12`/`8-r13` 均仅勾 A（不出流），分别是绕组温度监控、电机泄漏监控、机械密封监控动作；三者处置句相同但原因不同，不能合并；不要把它们写成“流量不足”或“振动噪声”。
- 手册没有“电机不转”单独条目；8-r6/8-r7 是 A 不出流现象下的电源缺失/绕组或电缆 defective；不要改写成“电机不转”或“启动跳闸”。8-r13 “Mechanical seal monitor” 是可选机械密封泄漏传感器，非“机械密封损坏”直接结论。
- 表 16 列名是 `Excessive current/power input`，不是“电流/功率消耗过大”摘要可替代的原文；quote 必须保留 input。
- 手册 8-r2 `density of fluid handled is too high` 与 §6.2.2.3 `Excessive density of the fluid handled` 有关联，但 8-r2 把“叶轮被固体覆盖”和“密度过高”并列；B 不得只引后半句而删“Propeller covered in solids”。

### 3.3 与 `references/unknown-trees/` 的对照（只读，不改树）

- `references/unknown-trees/mixer.yaml` 的 id/name 是 `mixer` / “立式/桨式搅拌机”，前置问题围绕“搅拌轴/桨叶、罐/池顶部平台、减速机/轴承座”等；本手册是整机潜没、导杆/支架固定的潜水搅拌机，**不应走 `mixer.yaml` 顶入式分支**，应按 `submersible-mixer.yaml` 的潜水搅拌器/推流器分支初筛（q_wrapped→q_install→q_process；q_jam→q_electrical；q_noise→bearing；q_seal 等）。这也是 A1 分类冲突的体现。
- `submersible-mixer.yaml` 的 `catalog_status` 为 `planned`，与 catalog 当前 `submersible-mixer` active（2 条 line）不一致；`mixer.yaml` 的 `catalog_status` 也写 `planned`，与 catalog 当前 `mixer` active 不一致。两处均为只读发现，未改，交主审核对。
- 树中可对应本手册的现象/原因：q_wrapped（叶轮被固体覆盖/卡阻→8-r2/r3）、q_install（安装不利→8-r1）、q_noise（振动噪声→8-r2/r3/r4/r8）、q_seal（机械密封泄漏监控→8-r13，电机泄漏→8-r12）、q_power/q_electrical（电源/缺相/电压→8-r5/r6/r7/r9）、q_jam（叶轮卡阻/轴承/机械卡阻→8-r2/r3/r8）。树中“减速箱”“齿轮磨损”“支架断裂”“电缆破损”等无对应独立原因行，B 不得反向写入。
- 手册未给“故障代码”“振动烈度”“轴承温度报警”“运行电流百分比”阈值；8-r5 只写 Wrong supply voltage，不给 ±10%/±5% 作为故障触发值（±10%/±5% 是 §6.2.3 供电电压运行限值，B 不得直接写成跳闸阈值）。8-r9 只写 star-delta 星形运行，不给时间/电流判定值。

### 3.4 与 2013 Goodnal STP 手册的版本差异（只用可核对页/摘要）

- 2013 版：60 页，封面 `Goodnal STP ST041 Biological Treatment (KSB Amaprop Installation and Operating Manual) Vendor Manual`，`GDSTP-24130-MAN-0004_P1`，Ident. number `01070280`，`Q-Pulse Id VM386`，`Active 29/10/2013`，版权 `KSB Aktiengesellschaft Halle`；第 8 章 `Trouble-shooting` 在 p44，四现象列仍为 A/B/C/D。
- 2021 版：66 页，版权 `KSB SE & Co. KGaA, Frankenthal 08/03/2021`，第 8 章 p51；章节更细（新增/改写选型代号表、液位公式、传感器接线、装配/泄漏试验、扭矩/工具等）。
- 已核对差异：①沼气变频：2013 p19 写“Amaprop 1000 or 2500 mixers installed in biogas plants must be operated with frequency inverters!”，2021 p23 改为“Amaprop 1000 can be operated at 50 Hz mains power. Amaprop 2500 mixers installed in biogas systems must be operated on frequency inverters.”；②变频频率范围：2013 p28 只写 `25 to 50 Hz`，2021 p33 增加沼气应用 `30 to 50 Hz`；③齿轮箱油量：2013 p33 表 12 为 SP 189 `2.0 l`、SP 190 `2.6 l`，2021 表 13 为 SP 189 `1.9 l`、SP 190/SP 190 X `2.6 l`，并增加 Amaprop 1000 pitch adapter `4.3 litres`；④最低液位：2013 p26 表 6 按 ØD 给数值（1000 为 0.20 等），2021 表 7 改为 `h1/h2/Wt` 公式并给算例（且算例 h2* 与表值不一致）；⑤传感器测试：2013 p32 明确“Never test the sensors with voltages exceeding 30 V”，2021 §7.2.1.4 改为“Use a commercially available ohmmeter”，未在该节重复 30 V（30 V 出现在电机泄漏电极 DANGER）。**B 以 2021 版为准；2013 版只作版本差异提示，不把 2.0 l、旧液位表或旧沼气要求混入 2021 条目。**

### 3.5 未解决疑点（交主审）

1. **设备归类（主审已裁定）**：本手册是潜水搅拌机，任务单原指定 `mixer`（目录明确排除潜水搅拌器），`submersible-mixer` 已有 Amamix/ABS 两个 active；主审裁定归入 `submersible-mixer` 第三 active 系列，`mixer` 子类边界不变，line id 保留 `mixer-ksb-amaprop`，不并入 `mixer-hengfengtai`。
2. **Table 7 液位算例矛盾**：表 7 给 `h2* = 1.00 m`（Amaprop 1000 `0.75 m`）、`h1 = 0.20 m`（沼气 `0.30 m`），同页算例对 `Amaprop V 40-2500/44` 用 `h2* = 0.50 m`、`h1 = 0.30 m` 算得 `WT = 3.18 m`；无法判定算例适用条件，B 不得把 3.18 m 当全系列阈值（条目与 catalog 已按此处理）。
3. **8-r8 轴承部位**：原文 `Defective rolling element bearing` 不限定电机/齿轮箱；条目已保留原文“滚动轴承损坏（原文未限定电机轴承或齿轮箱轴承，按现场拆检确认）”，不写成单一部位。
4. **泄漏电极继电器参数不一致**：§5.4.1.4.2 电机泄漏电极 DANGER 写 `Voltages < 30 V AC`、`tripping currents < 0.5 mA`；§5.4.1.4.3 机械密封泄漏传感器写 sensor circuit `10 to 30 V AC`、tripping current `0.5 to 3 mA`。两者是不同传感器回路，条目已分开写，未合并成同一整定值。
5. **来源性质（主审已接受）**：主 PDF 是 Bluetec 经销商托管，非 KSB 官网直链；主审按“KSB 原版完整手册的经销商托管副本”接受，并已在手册摘录与 catalog note 如实标注；2013 版为 ManualsLib 第三方镜像且未提取 p44 表格全文，只作版本对照，不替代 2021 主源。
6. **安全门缺口**：手册缺完整 LOTO、有限空间作业许可、临水/高处防坠、吊装专项方案、动火许可、气体检测；4 条条目均已逐条标项目补充。手册没有 pH/密度/含固率数值、没有齿轮磨损/断齿原因、没有故障代码，均未补造。
7. **分类/命名（主审已裁定）**：归入 `submersible-mixer`，line id 保留 `mixer-ksb-amaprop`（与 `mixer-ksb-amamix` 同前缀），手册文件名保持 `mixer-ksb-amaprop.md`；不移动文件、不修改 `mixer` 目录边界。

## 4. 本轮改动文件（A4，仅列磁盘文件）

- `references/manuals/mixer-ksb-amaprop.md`（本文件，新增）
- 共享施工单 `共享施工单-内容扩充88-搅拌机第二系列.md` A 区/C 区（另填）
- `references/cases/`：本轮 C 区未新增/修改案例文件（同品牌同型号 L2 四要素案例 0 篇，见施工单 C3）
- 未改 `references/catalog.yaml`、`faults`、`tests`、`README`、`SKILL.md`、`docs`、`unknown-trees`；未运行 git。