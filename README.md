# 污水厂设备故障排故 Skill

一个给 AI Agent 用的**设备故障排故知识包**：把设备厂家说明书里的“故障现象—原因—排除方法”表，改写成**能一步步追问的决策树**，每条原因都带原文出处；安全红线用《城镇污水处理厂运行、维护及安全技术规程》（CJJ 60-2011）条文原文。

- 对象是**设备本体故障**（泵、格栅、鼓风机……），不是工艺异常诊断（出水超标、污泥膨胀那类明确不接）。
- **零大模型调用、零密钥**：仓库里只有知识条目 + 纯 Python 脚本，模型由宿主 Agent 自带。

> 当前状态：**v2 试点（8 类设备、46 个 active 系列 + 1 个 planned 系列）** —— 潜水排污泵：**Sulzer J / JS / J LS**（J4、J7、JS4、JS7、JS8、J4 LS、J7 LS）4 个现象 / 19 条原因，**DESMI XP**（铭牌 XP 开头，如 XP100-70-12/5.5/4）5 个现象 / 31 条原因，**格兰富 SL1 / SLV**（1.1–11 kW，50/60 Hz DIN，8 类故障表全覆盖）8 个现象 / 26 条原因，**格兰富 SE / SL 9–30 kW**（官方中文《SE and SL, 9-30 kW 安装和操作说明书》98142266 / ECM 1463063 / 09.2026，PDF 44 页；50/60 Hz、DIN、Generation A；SE 带冷却套管、SL 不带，S-tube / SuperVortex 非切割叶轮；Ex 与非 Ex 版本均有，Ex 证书只覆盖 II 2G Ex db IIB T4/T3 Gb、不含概念 h；pH 6–14（波动 4–14）、密度 1000 kg/m³ 与粘度 1 cSt 为基准、液体 0–40 ℃、20 次/h、20 m、IP68、H 级 180 ℃；标准 3 只双金属热敏开关 150 ℃，PTC 选配；电机液体 SML3，SE 12.5/13.8 L、SL 4.1/5.1 L；仅立式潜水自动耦合 + 立式/卧式干式（必须带冷却套管）；与旧 SL1 / SLV 1.1–11 kW 不同手册不同功率段）6 个现象 / 31 条原因（第 9 章 p27–28：无原因无法启动或自行停机 1、保护/断路器跳闸 8、达不到额定流量 10、启动即停 3、振动噪音 8、电机液体液位过低 1），**KSB Amarex N**（DN 50–100，2 极 002–042 / 4 极 004–044，无 ATEX）5 个现象 / 34 条原因（表 27 的 A–E 五类故障全覆盖），**KSB Amarex KRT**（KSB 原版俄文 IOM 01228612，26.06.2013，88 页，第三方 InterPumps 托管；DN 40–300，2/4/6/8 极，50 Hz；叶轮 F/E/K/D/S，S 型切割叶轮仅 40-250/G 可选，非全系切割型，仍归普通潜水排污泵；仅 K/S 固定湿式 + P 移动湿式，无干装与冷却夹套；无 60 Hz、材质牌号、pH、含固率、粘度与电机热保护动作温度，不推算）5 个现象 / 40 条原因（第 8 章表 30，单一矩阵表 5 个现象列 × 23 行原因；按列拆分为 A 泵不输送液体 10、B 流量过低 9、C 电流/功率消耗过大 7、D 扬程过低 6、E 运行不平稳/有噪声 8），**Xylem Flygt 3102 / 3127 / 3085 / 3069**（英文 IOM 90016001_2.0 / 90016101_2.0 / 898548_10.0 / 885842_25.0，含 Adaptive N™ 或 D/F/M/N 液压）与 **Xylem Flygt 3171**（西班牙文手册 90049305_1.0，覆盖 3171.091/.095/.181/.185/.350/.360/.390/.660/.670/.800/.810/.820/.830/.840/.860 共 15 个型号，含 N / F Abono / F Desmenuzador 液压；3171.350/.390 为切碎液压，按切割型现场对待，但 15 个型号共用同一张故障表、当前未单列切割条目）与 **Xylem Flygt 3202**（英文 IOM 894445_22.0，覆盖 3202.090/.095/.180/.185/.350/.390/.660/.670/.800/.810/.820/.830/.840/.850/.860/.870 共 16 个型号，N/F 共用故障表；3202.350/.390 为 Hard-Iron™ Chopper 切割型，当前未单列切割条目）与 **Xylem Flygt 3301**（西班牙文 IOM 90049605_1.0，第 3.1 节列 3301.090/.095/.180/.185/.660/.670/.800/.810/.820/.830 共 10 个型号，均为 N 液压；技术规格 883456_6.0 另列 .860/.870，未在本 IOM 型号表内）与 **Xylem Flygt 3312**（俄文共用 IOM 887315_5.0，覆盖 N3231/N3306/N3312/N3356/N3400 五个 N 液压型号，本系列只收 N3312；驱动单元分 ≤1 kV 与 1.2–6.6 kV，冷却/密封润滑按驱动单元分水+油或水乙二醇）与 **Xylem Flygt 3315**（西班牙文 IOM 899123_26.0，6 个 N 液压型号 3315.090/.095/.180/.185/.660/.670，.090/.095/.670 防爆；低压系列，叶轮三叶片，冷却液 55/9.5 L，暖液型 ≤70 °C 且须带冷却套）与 **Xylem Flygt 3356**（同一俄文共用 IOM 887315_5.0，本系列只收 N3356；仅 ≤1 kV 驱动 605/615、665/675、705/715/735/745/765/775、706/716/736/746/766/776，无 8xx/9xx 与中压；安装型式按技术规格为 P/T/Z；冷却/密封润滑按驱动分水+油或水乙二醇，水乙二醇有套 71/87/100 L、无套 5.2 L，油 5.5/5.2 L；CLS 仅标准驱动 605/665、705/735/765）与 **Xylem Flygt 3400**（同一俄文共用 IOM 887315_5.0，本系列只收 N3400；驱动含 7xx/8xx 低压 705/715、735/745、765/775、706/716、736/746、766/776、805/815、835/845、865/875、806/816、836/846、866/876 及 1.2–6.6 kV 中压 862/872、882/892、863/873、883/893；安装型式按技术规格 `884362_8.0` 与产品页为 P/T/Z；冷却/密封润滑按驱动分水+油或水乙二醇，油有套 5.5/11 L、无套 11.5 L，水乙二醇有套 76/92/105 L 或 122/143/164/195 L、无套 11.5 L；CLS 仅标准驱动 705/735/765、805/835/865、862/882；温度监测含低压 140 °C 与中压 155 °C/145 °C 两套）与 **Xylem Flygt 3531**（N3531 单型号俄文 IOM 885392_3.0，124 页，2016-01，xylrus.com 托管；与 C3531 同名不同系列；安装型式仅 P/T/Z；驱动含 7xx/8xx/9xx 低压 705/715、735/745、765/775、706/716、736/746、766/776、805/815、835/845、865/875、885/895、905/915、935/945、965/975 与 1.2–6.6 kV 中压 862/872、882/892、950/960、985/995、988/998，无 6xx；7X6 水乙二醇有套 77/93/106 L、无套 8.4 L，7X5/8X5/9X5 密封用油、油量有套 5.5/11/9 L、无套 8.4/8.4/9 L；7X6 不做密封冲洗；CLS 仅标准驱动适用；温度监测含低压 140 °C 与中压 155 °C/145 °C 两套）与 **Xylem Flygt 3231**（同一俄文共用 IOM 887315_5.0，本系列只收 N3231；与 C3231 同名不同系列；仅 ≤1 kV 的 6xx/7xx 驱动 605/665、705/735/765、706/736/766 及防爆 615/675、715/745/775、716/746/776，无 8xx/9xx 与中压；安装型式 P/S/T/Z 四型；叶轮铸铁/双相不锈钢/Hard-Iron™，双相叶轮配铸铁插入环；6X5/7X5 密封用油有套 5.5 L、无套 5.2 L，7X6 水乙二醇有套 71/87/100 L、无套 5.2 L，7X6 不做密封冲洗；CLS 仅标准驱动 605/665、705/735/765；仅低压 140 °C 温度监测；绝缘 ≤1 kV 相对地 >5 MΩ，中压条款不适用）与 **Xylem Flygt 3306**（同一俄文共用 IOM 887315_5.0，本系列只收 N3306；与 C3306 同名不同系列；仅 ≤1 kV 的 6xx/7xx 驱动 605/665、705/735/765、706/736/766 及防爆 615/675、715/745/775、716/746/776，无 8xx/9xx 与中压；安装型式 P/S/T/Z 四型；叶轮只有铸铁、Hard-Iron™ 两种（无双相不锈钢），Hard-Iron 为可选不是强制；6X5/7X5 密封用油有套 5.5 L、无套 5.2 L，7X6 水乙二醇有套 71/87/100 L、无套 5.2 L，7X6 不做密封冲洗；CLS 仅标准驱动 605/665、705/735/765；仅低压 140 °C 温度监测；仅 SUBCAB™ 600–1000 V 电缆；绝缘 ≤1 kV 相对地 >5 MΩ，中压条款不适用）与 **EBARA DKEU / DKEXU**（EBARA Pumps Americas 英文 IOM `DKEU-DKEXU_iom.pdf`，28 页，rev. A0106-02，©2018；§3.1.1 Table 1 覆盖 50–250 口径、1.5–45 kW（2–60 hp）共 47 个型号行（含 DKEB(X)U 变体），DKEU 为非 FM/FMc、DKEXU 为 FM/FMc（据官方 QDC Data）；只收湿井安装（池底直立或 QDC 导杆自动耦合），无干装/移动式；冷却液 50/50 丙二醇/水 9.5–40 L，1.5–3.7 kW 标准油冷 1.1–1.4 L；IOM 无 ATEX 证书号，仅警告 FM 防爆改线须 FM 认证车间，官方 Brochure 列 DKEXU 的 FM 等级 Class 1 Div. 1 Grp C & D、T3C；北美 208/230/460/575 V，无 380 V/50 Hz 数据）5 个现象 / 29 条原因（§7 Troubleshooting：Pump fails to start 5、Pump fails to function despite motor operation 6、Insufficient capacity 9、Excessive current 3、Vibration and/or noise 6）与 **南方泵业 WQ / WQF / WQ(JY) / WQ-QG**（杭州南泵流体机械有限公司《WQ/WQF/WQ(JY)/WQ-QG 50Hz 污水污物潜水电泵》产品综合样本/使用说明书，封面编号 20250810，样本页码 1–49；WQ 50–500 mm / 0.75–315 kW 123 行 + 40 口径补充 4 型号，WQF 不锈钢型 50–150 mm / 0.75–15 kW 33 行，WQ(JY) 搅匀型为 WQ/WQF 可选配置，WQ-QG 切割型 50–100 mm / 0.75–7.5 kW 21 行（带刀盘，暂保留在本 line）；380 V/50 Hz、介质 ≤40 ℃、密度 ≤1050 kg/m³、pH 4–10、IP68、F 级、油室 5# 白油、PTC 105 ℃ / 漏水探头 / 浮子开关均选配，仅湿井 Z/Y/R 安装，样本未见防爆认证）5 个现象 / 25 条原因（样本第 44 页：泵不出水或流量不足 8、不能启动 6、吐出压力波动大 3、电流过大 5、轴承发热 3）与 **上海连成 WQ(II)**（上海连成（集团）有限公司《WQ(II)系列小型潜水排污泵》中英双语产品样本/使用说明书，2018 年第一版第一次印刷，样本页码 1–13，PDF 9 页 2-up；32–150 mm、0.75–7.5 kW 共 26 个型号（32WQ(II)8-10-0.75 至 150WQ(II)150-10-7.5）；单/双流道叶轮，结构图无刀盘、非切割型，与同品牌 WQX 切割型为不同系列；380 V/50 Hz（偏差 ±5%）、介质 ≤40 ℃、密度 ≤1200 kg/m³、pH 5–9、F 级绝缘（最高工作温度 155 ℃）、IPX8、介质直接冷却、两道单端面机械密封、油室 N10 机械油；仅湿井自动耦合 / 移动硬管 / 移动软管，无干装；3 只串联热控开关（2018 主源中文写常温常闭、定子 125 ℃ 打开；2023 重印版写 115 ℃，两版英文误写 N.O.，条目不写动作值）；漏水探头报警停泵；500 V 兆欧表绝缘不低于 2 MΩ；样本无防爆认证、无材质表）4 个现象 / 18 条原因（样本第 12 页：流量不足或不出水 5、不能起动 5、定子烧坏 5、电流过大 3）与 **Wilo-Rexa PRO-S04**（切割型，WILO SE 官方中文《Wilo-Rexa PRO-S04 安装及操作说明》6094311 Ed.02/2026-05，PDF 32 页；DN 40/50 径向切刀双级切碎机潜水泵，具体型号/功率/电压/频率按铭牌；仅立式固定湿式/立式便携湿式，无干装/干井、无卧式安装；介质 3–40 ℃、短时 60 ℃/3 min、IP68、H 级、最大潜水 20 m、最大启动 15 次/h；密封室油 1800 ml Marcol 52/82 或 Finavestan A 80 B；双金属双温度回路（低温自动重启、高温手动重启）+ 选配 PTC，动作温度手册未给数值；外部铅芯湿度电极 30 kOhm；IECEx/ATEX II 类 2 类 1/2 区、FM Class I Div 1、CSA-Ex 否；2026-05 主源写 H 级而旧版/产品页写 F 级，以铭牌为准；无 pH/密度/含固率与逐型号性能表）6 个现象 / 38 条原因（第 10 章 p24–25：水泵不启动 3、启动后很快就触发电机保护 7、运行无流量 5、启动但达不到工况点 11、运行不安静噪声大 8、密封室监控设备报告故障或关闭水泵 4）、**Wilo-Rexa PRO-S03**（切割型，WILO SE 官方中文《Wilo-Rexa PRO-S03 安装及操作说明》6092606 Ed.02/2026-05，PDF 36 页；DN 32/40 径向切刀完全潜水式切碎机潜水泵，手册未写“双级”；1~ .../M .../O 与 3~ .../T .../O；介质 3–40 ℃、短时 60 ℃/3 min、IP68、F 级可选 H、最大潜水 20 m、最大开关频率 60 次/h；标配双金属 1 回路温度限制、2 回路温度调节选配，动作温度未给；密封室油按 P2 900/1500 ml；仅立式固定湿式与立式便携湿式；IECEx/ATEX II 类 2 类 1/2 区、FM Class I Div 1、CSA-Ex 否）6 个现象 / 38 条原因（第 10 章 p26–27，6 组组名与 S04 相同，但 quote/阈值/型号均按 S03 手册）、**EBARA DL W/C**（切割型，EBARA Pumps Europe 官方 IOM《DL-DLW-C-DML-DMLV-DS-DVS instruction manual》Cod. 442170135 Rev. D - 02.2018，PDF 144 页多语言，英文官方译文；全家族共用故障表，quote 用英文原文 + 项目中文翻译；65DLW/C、80DLW/C、100DLW/C、100DLB W/C 等，1.5–45 kW，具体型号/功率/电压/频率按铭牌；切割结构为产品页/样本所述开式单流道 cutter 叶轮 + 半开式防堵叶轮，不是 IOM 条文；pH 5–9、液体 0–40 ℃（without float）、游离氯 ≤10 mg/l、氯离子 ≤200 mg/l、最大浸没 7 m；禁止变频器驱动；启动次数 ≤7.5 kW 10 次/h、>7.5 kW 6 次/h；过热保护 ≤7.5 kW 为 Motor protection、>7.5 kW 为 Heat probe（第 11 章又写 overload protection，无型式与动作温度）；预检 <20 MΩ 应检查、运行 ≤1 MΩ 立即断电；油品 ISO VG32 或 CAS 8042-47-5，油量 1.5 kW 920 ml 至 15–22 kW 6200 ml；仅立式安装（无干装/卧式），手动型无内置浮球；IOM 无 ATEX/Ex 标识、无泄漏/油中含水传感器；绝缘等级/IP/极数/电压均 See Nameplate（产品页 F、IP68、4 极、3~380–415 V ±10% 另注来源）；材质仅产品页/样本给铸铁壳/叶轮、AISI 403 轴、SiC/SiC/NBR 与碳/陶瓷/NBR 密封）6 个现象 / 43 条原因（第 12 章 PDF 第 12 页英文 / 第 6 页意文：水泵不启动或启动后立即停止 15、启动后短时间停止 2、过载保护跳闸 3、流量不足 12、过电流 8、振动并发出大噪声 3；12-r1、12-r10 仅限带浮球开关型号）、**Wilo-Rexa MINI3-S**（切割型，WILO SE 官方中文《Wilo-Rexa MINI3-S 安装及操作说明》6092615 Ed.03/2025-06，PDF 16 页，正文印刷页 4–11；官方 URL 路径为 wilo680011，实际下载为 6092615 Ed.03/2025-06，预读旧版 680011 Ed.02/2024-04 未取得全文、不逐版对照；1.4 进水口装有切碎机（旋转和固定叶片、从外部可接触），2.1 写“完全潜水式切碎机水泵”“具有双重剪切效应的径向切刀”，2.3 S 切刀，手册未出现“双级”，按原文只写切碎机/双重剪切径向切刀；DN 32、DN 40，PN 10，2.1 三种结构 1~ 带电容箱和插头 ...M...P、1~ 带电容箱和浮子开关和插头 ...M...A、3~ 带裸露电缆端部 ...T...O，具体型号/功率/电压/频率/扬程/流量按铭牌（电压代码 23 未给对应数值，不写 230 V）；5.2.1 图 2/附件清单的 DN 40/50 为悬挂装置/附件规格而非泵口径；介质 3–40 ℃、短时 3 分钟栏为“−”（无短时高温值）、最大潜水 7 m、最大开关频率 60 次/h、IP68、F 级；浸水 S1、未浸入 S3 10%（运行 1 min/暂停 9 min），2.1 另写“适用于间歇运行模式下的固定和移动湿式安装”；未给 pH/密度/含固率/颗粒与纤维尺寸/重量/电缆长度/电压功率段/电容值/绝缘电阻限值；仅垂直固定湿式、垂直移动湿式，无干装/干井、无卧式安装；3.1 允许“含有粪便的污水”“废水（含少量沙子）”、符合 EN 12050-1，3.2 禁止“原污水”、海水、易燃易爆等，禁止干转；1.9/5.3 要求 30 mA RCD、最大 16 A 保险丝；1~ 插头 CEE 7/7（不防水）+ 自切换式电机过热保护（2.5.1 冷却后自动重启），3~/不带插头型需外部具备温度补偿、差分触发和重启锁定功能的热敏继电器/电机保护开关，3~ 热电机监控为双金属 1 回路温度限制（最大 250 V AC、2.5 A，阈值由传感器给定，无动作温度数值，3~ 是否自动重启手册未明确）；禁止变频器/软启动控制器、岛式逆变器、多头插座、“节能插头”；无 PTC、无湿度/泄漏电极、无密封室监控；密封室油 220 ml，换油 720 个运行小时或每年 1 次（Marcol 52/82、Total Finavestan A 80 B），运行 1500 小时后须由客户服务部检查；2.1 三种结构均“水泵不得用于潜在爆炸环境”、2.3“- 非防爆级”，无 ATEX/IECEx/Ex 认证；材质仅灰口铸铁水力部件壳体/叶轮、硬化刀片钢切刀、不锈钢电机外壳，无牌号/硬度；与 Rexa PRO-S03/S04、Rexa MINI（无 S）、Rexa FIT 不互套）3 个现象 / 13 条原因（第 11 章 p10–11：水泵不启动或者短时间后关闭 4[11-r1 供电中断、11-r2 电机过热保护脱扣、11-r3 进水口/滤网/叶轮瘀塞/堵塞、11-r4 浮子开关无法正常工作（仅 -A 带浮子型号）]、水泵运转但不输水 5[11-r5–r9]、水泵运转输出量降低 4[11-r10–r13]）；与 **Sulzer ABS XFP PE1–PE3**（Sulzer 官网英文 Original Instructions `6005675en 07 01.2026`，54 页，第 3.1 节 Table 1 覆盖 PE1/PE2/PE3 的 50 Hz 与 60 Hz 型号，含 Chopper 型号 100E-CP、150G-CP；只收 PE1–PE3，不含 PE4–PE6/PE7/AFLX/VUPX；CB=Contrablock、VX=Vortex、CP=Chopper；安装型式湿井立式/移动式/干装卧式/干装立式，XFP-CP 仅湿井；ATEX 标配 `Ex II 2G Ex h db IIB T4 Gb`）4 个现象 / 12 条原因（第 15 章 Table 16：Pump does not run 5、Pump switching on/off intermittently 1、Low head or flow 3、Excessive noise or vibration 3）；其余 Flygt N 型号各 5 个现象 / 23 条原因（第 7 章故障排查 7.2–7.6 或 7.1–7.5）；切割型潜水排污泵：**Xylem Flygt 3153**（3153.350/.390 为 Hard-Iron™ Chopper 切割型，德文 IOM 895519_13.0 第 7 章摘录 + 项目中文翻译）5 个现象 / 23 条原因，**KSB Amarex N S 32-160**（切割型，手册 2563.86/06-ZH-CHS，无 ATEX，结构尺寸 32-160、叶轮 S、材料 G）5 个现象 / 33 条原因（第 8 章表 22，19 行，比 Amarex N 表 27 少“泄漏监控装置”一行），**上海连成 WQX**（14 个型号，40WQX7-7-0.75 至 65WQX30-30-7.5）4 个现象 / 18 条原因；非泵类试点 **格栅机**：**南京兰江泵业 回转式格栅清污机** 4 个现象 / 10 条原因（厂商技术文章摘录，网页资料，不是正式 PDF 说明书；用于验证“未知设备定位 → 新大类 → 子类 → 条目”整条路径）；**转鼓格栅**：**江苏如克环保设备有限公司 转鼓式格栅除污机（RZGS 系列）**（《转鼓式格栅操作维护说明》，厂商在环保在线发布的技术文章网页，2023-08-10，非正式 PDF 说明书、无文档号/版本号；原文未列具体型号，同厂 RZGS 产品页只作背景，具体型号/功率/电压/频率/材质按铭牌/订货确认；故障表 8 个故障情况组、22 条原因 cause_key 5-1-r1–5-1-r22，拆为 8 条条目：电机无法起动 3、电机转向相反 1、保险丝熔断或继电器跳开 3、电机过载 5、减速机故障 1、螺旋体堵塞 5、衬套松开 2、衬套磨损 2；5mm 楔形栅孔、35° 安装、栅渣含水率约 65%、可承受 >1.0m 水位差、油标 1/2、螺旋磨损前最多磨掉原始尺寸 10%、每 2 个月保养、叶片活动间隙 2–3mm 换轴套、累计 5000 h 换减速机机油等仅按原文引用；未给完整型号表/电气图/材质牌号/电机铭牌参数/噪声振动温度阈值，不推算；第 21 次新增 3 篇跨品牌弱旁证案例 `lv-wei-shaftless-screw-idle-wear-2007`、`northumbrian-seaham-drum-screen-overload-2019`、`gumi-dogae-drum-screen-gear-wear-2026`，弱挂 5-1-r13（减速机内部机件磨损/损坏）、5-1-r21（物料改变/超原设计/运行时间长）、5-1-r22（空转时间过长），全系列 3 篇案例共 3 次引用；覆盖 2/8 条目、3/22 原因，不新增原因、不套数值、不计型号级覆盖，其余 6 条目 / 19 原因零案例；无如克同品牌/同型号案例）；**板框压滤机**：**佛山市金凯地过滤设备有限公司 厢式与板框式压滤机系列**（《压滤机使用说明书》，金凯地官网托管 19 页 PDF/印刷页 1–38，无文档号/版本号；catalog 品牌采用 PDF 封面“佛山市金凯地过滤设备有限公司”，保留官网品牌“金凯地环保工程”作别名；型号编码 X 厢式、B 板框，含隔膜压榨/程控/滤板材质尺寸等代号，无完整型号表/性能表，具体型号/泵功率/电压/过滤面积/滤板尺寸数量按铭牌/合同/随机资料，不拆子系列、不并入隔膜专机或其他厂家压滤机；印刷页 11 唯一故障表 10 个物理行、无印刷行号，按 11-r1–11-r10 建 10 条条目、拆 36 条原因记录：压力不足 6、保压不足 4、滤板之间漏料 4、滤板破裂 5、滤板向上抬起 2、滤液浑浊 4、液压系统有噪声 3、主梁弯曲 2、过滤效果差 3、拉板脱钩 3；原文 `堵窭`、`液压由`、`怡当`、`蚀损`、`重斯装上` 等错字、存放温度/垒放块数冲突、`1 至 5MPa` vs `1 至 5Ma` 单位不一致均照录不合并；20mpa/25mpa、0.7/1/1.6/2.0mpa、拉板 1-2Mpa 仅按原文，未给额定过滤压力/滤板滤布密封件额定值/油缸耐压/噪声振动温度阈值不推算；3 篇水司/企业官网案例 `suqian-no2-waterworks-plate-filter-2015`、`suqian-no1-waterworks-plate-filter-2016`、`shuifu-yuntianhua-plate-filter-2025` 为跨品牌同结构弱旁证，仅挂压力不足（油缸密封圈磨损）与保压不足（活塞密封圈磨损）；第 20 次案例补充新增 `kelamayi-petrochemical-filter-press-2012`、`tianzhuang-coal-prep-filter-press-2013`、`matou-coal-prep-filtrate-2020` 三篇跨品牌/跨行业弱旁证，挂压力不足 4 条、保压不足 2 条、滤板破裂 3 条、滤液浑浊 1 条，全系列 6 篇案例共 15 次引用，覆盖 4/10 条目、12/36 原因，不新增原因、不套数值、不计型号级覆盖，其余 24 条原因零案例；无金凯地同品牌/同型号具体厂案例）；**离心脱水机**：**成都智楷分离科技有限公司（智楷分离） 卧螺离心机（两相/三相操作指南通用）**（智楷分离官网在线《卧螺离心机操作指南》https://www.zkseparation.com/manual/decanter/op.html ，网页资料、不是正式 PDF，无文档号/版本号/发布日期；只以 op.html 为主源，不拼安装/维护页；页面未列具体型号/型号表/性能表，官网产品页的 LW/LWS 等型号仅作背景，具体型号/转鼓直径/转速/功率/电压/材质按铭牌/合同/随机资料；不并入叠螺脱水机、带式/板框压滤机、碟式/管式离心机或其他厂家卧螺离心机；故障表“故障分析及排除”25 个物理行 F-r1–F-r25（原表无行号，按表顺序编）覆盖 12 个故障现象，按“1 个物理行 1 条条目、原因格内 1)2)3) 并列项拆独立 cause”建 12 条 / 92 原因：无法起动 8、振动过大 10、有异常噪音 12、主轴承温度过高（超过70℃）4、差速器温度过高（超过75℃）7、差转速波动大 4、运行中停车 11、不排料 7、排料中含水量高 10、清液中含固量高 10、负荷大但不排料 3、主电机电流大过热 6；原文 `磨擦`、`佛`、`值值`、`重零部件` 等错字照录，部分处理列合并故 fix 用原行对应项或整行照录；操作/维护/润滑/温度阈值 70℃/75℃/差速≤35/扭矩 30%/1.6mm/2000h/8000h/48h/滤布等均只按原文引用，未给型号性能表、材质牌号、噪声/振动/轴承间隙/泄漏量/滤层与转速限值，不推算；第 19 次新增 `zhuyingchun-andritz-d5lx-2022`（安德里茨 D5LX 进料端轴承过热磨损，挂主轴承温度 c3、运行中停车 c1）与 `ningxia-sinopec-centrifuge-liner-2023`（宁夏能化离心机四氟衬板变形无法继续运行，仅弱挂运行中停车 c5），并复用卢沟桥 2006、绍兴 2014、绍兴 2020 三篇既有案例，挂运行中停车 c2/c4/c8、清液含固 c3、无法起动 c4、振动 c2；全系列 5 篇有效案例共 17 次引用，覆盖 6/12 条目、16/92 原因；`wuyang-surface-waterworks-centrifuge-blockage-2025` 仅列边界未挂；不新增原因、不套数值、不计型号级覆盖；无智楷同品牌/同型号具体厂案例，其余 76 条原因零案例）；**鼓风设备**：**山东华东风机 HDSR 系列三叶罗茨鼓风机**（HDSR-50 至 HDSR-300）10 个现象 / 42 条原因（厂家使用说明书第九章故障表，风机侧 + 电机侧全表覆盖），**百事德 BK 型三叶罗茨鼓风机**（《BK型罗茨风机使用说明书2011》，百事德机械（江苏）有限公司，第三方文档站人人文库托管的 17 页全文副本、非官网直链；主源第七章“故障原因及措施”5 个现象 / 26 条原因，cause_key 7-r1–7-r26；主源用“泄压阀”、220 号重负荷工业齿轮油，2016/2023 转载本改“安全阀”、ISO460，不拼版，现场以随机说明书/铭牌/厂家确认为准；最高排出压力 0.8 kgf/cm²（80 kPa）、环境 -15–40℃、机房 ≤40℃、每 3 个月换油、150 h 补脂；未列具体型号/性能/电机/振动噪声温度阈值/油量/冷却水/停机顺序，不推算；C 区零案例）、**百事德 BKW 型三叶罗茨鼓风机** 5 个现象 / 26 条原因（厂家使用说明书第七章故障表；第三方文档站托管的 PDF 全文，来源性质已在手册摘录中标注），**章丘市锦工机械 JGR 系列三叶罗茨鼓风机**（JGR-50(H) 至 JGR-250HB，12 个型号）10 个现象 / 42 条原因（厂家官网 16 页正式 PDF 第九章故障表，含“*排气压力突然上升”脚注子表），**山东章丘丰源机械 FSR 系列罗茨鼓风机**（普通/高压系列，FSR40/50/65/80/100 等，覆盖口径 Φ40–Φ650）9 个现象 / 32 条原因（28 页正式 PDF 第八章故障表，第三方环保公司网站托管的厂家说明书）。；**计量泵/加药泵**：**ProMinent Sigma/2 Basic S2Ba**（ProMinent 官方英文《Operating instructions Diaphragm Motor-Driven Metering Pump Sigma / 2 Basic Type S2Ba》Part no. 985908，BA SI 088 01/19 EN，2019-03，PDF 96 页，主源；2014 英文 68 页与 2022 中文 80 页只作版本差异核对，不拼版；只收 Sigma/2 Basic S2Ba，容量代码 16050/16090/16130/07120/07220/04350，泵头材质 PV/SS/TT，位移体 S/A/H，IP55 / ATEX Exe T3 / Exd T4，具体按铭牌；不含 Sigma/1、Sigma/2 S2Ca/S2Cb/SCKa、alpha、gamma、Grundfos DDA/DMH；2019 英文/2022 中文拧紧扭矩 7.5±0.5 Nm（2014 旧版 4.5–5.0 Nm）、齿轮油 0.5 vs 0.55 L、60 Hz 16130 流量 156 vs 163 L/h，按 2019 英文主源，现场以随机手册/铭牌为准）6 个现象 / 10 条原因（第 13 章 Troubleshooting p61–63 单一表 7 个故障描述、11 条原因行：不上量 2、达不到高压力 3、背板漏液 2、溢流阀大量泄漏 1、隔膜破裂传感器触发 1、驱动电机很热 1；13-r11“All other faults / Call ProMinent Service”不单独建条目，由各条目 other 兜底）；**叠螺脱水机**：**浙江立丰环保设备有限公司 MDS410 系列叠螺式污泥脱水机**（《叠螺式脱水机 MDS410 系列使用说明书》，33 页中文，无文档号/版本号，第三方 B2B 平台谷瀑 img2.goepe.com 托管的完整厂商手册，来源性质已如实标注；封面/前言写 MDS410 系列，正文型号表只列 MDS-412、MDS-413，p6 安全标签出现 MDS-411 型，p31 易损件表写 410 型；具体型号/功率/电压按铭牌，不并入 MDS100/MDS130/MDS200/MDS510/MDS1451 或其他厂家叠螺机；p25 故障表 10 个异常部位组 40 条原因 trouble-r1–trouble-r40，按异常部位+异常内容拆为 24 条条目；p5/p20 螺旋轴转向原文冲突、p20 示例 30 vs 120 kg-DS/h、r9“叶轮”、r29“液位调节关”均照录并注明；p25 原表原因栏为“-”的 4 行 r37–r40 保留为“原表原因栏为‘-’（未列具体原因）”，不补造；手册未给材质牌号、电机功率/电流/极数、IP/绝缘/防爆、泥饼含水率目标、进料/加药限值、滤液含固率阈值、轴承/润滑、急停/故障代码表，不推算）24 个现象 / 40 条原因（p25：电控柜灯不亮 1、电机不动 3、电机异常发热 3、电机异常杂音 2、电机振动 2、电机漏油 1、定时器不动 1、定时器不按设定值运行 1、变频器不按设定值运行 1、变频器异常发热 2、变频器振动 2、变频器显示屏和 LED 灯不亮 2、背压板间隙不合适 1、泥饼含水率变化幅度太大 1、游动环不动 1、滤缝漏泥太多 3、滤液含固率太高 3、电磁阀不动 3、电磁阀不能完全开关 2、电磁阀漏水 1、絮凝混合槽平流管或电极污泥堆积 1、螺丝螺帽松动 1、配管阀门松动 1、配管阀门破裂破损 1）；40 个 cause_key 中 r2/r3/r4/r5/r25/r28 已挂跨品牌叠螺机 L2 旁证 `meishan-sc303-screw-press-2016`（仅同机理、不套 SC-303 数值，不计型号级覆盖；r40 配管阀门未挂，案例为橡胶软管老化），r23 已挂 `miao-ping-2023`，r24 已挂 `shanghai-waterworks-screw-wear-2025`（原文只写游动环磨损、未写游动环不动），r38 已挂 `xiangyang-mawangmiao-pump-screw-2024`（水厂排污泵泵体螺丝松动异响，跨设备弱旁证）；9 个原因有旁证，17 条条目 / 25 条原因整条零案例（全系列共 31 条原因暂无已挂载公开案例）；**带式压滤机**：**广州市龙粤环保机械设备有限公司 渣（泥）带式（辊式）脱水机 / 带式压滤机**（《广州市龙粤环保机械设备有限公司 渣（泥）带式（辊式）脱水机 操作使用及维护保养说明书》，16 页中文，无文档号/版本号；第三方 B2B 平台机电之家 img.jdzj.com 托管的完整厂商 PDF、非官网直链；PDF 元数据时间 2016-07-21 仅作文件时间；封面机型号空白，第 5 页只示例 DYJ2000P1，第 11–12 页按带宽 500–3000 mm 分档，无完整型号规格/性能表，具体型号、功率、电压按铭牌/合同；官网产品页 DYJN...P1-2FZ、DYJ...P3、YODYJ 只作背景；不并入叠螺机/板框/离心脱水机或其他厂家带式压滤机；第 10 章 p8–9“十、常见故障及排除”10 个物理行、10-r1–10-r10，每行原因格内“或/、”并列项照录不拆行，无其他/联系厂家兜底行；PAM 浓度第 4/6/9/10 页、使用期限 30 vs 24 h、搅拌速度 80–120 vs 100–150 r/min 前后冲突照录不合并；总气压 3~5mpa 等原文小写 mpa 不换算；材质牌号、主电机功率/电压/IP/绝缘、泥饼含水率目标、噪声/振动/轴承温度/泄漏限值、PLC/故障代码均未给，不推算）10 个现象 / 10 条原因（电控柜不能通电/不能启动电机、气压表不能调节大小、主机自动停机、滤网跑偏过限或引起打皱、辊轴不能转动、滤饼含水率较高、挤压段两侧漏泥、压滤液或清洗水悬浮物过多、滤网清洗不干净、污泥絮凝效果差；10-r4/10-r7/10-r9 已挂跨品牌弱旁证 `sandashuitang-belt-filter-2013`，不套数值、不计型号级覆盖，其余 7 行零案例）；**潜水搅拌器/推流器**：**Sulzer（苏尔寿）ABS RW 400 / RW 650 [NG]**（Sulzer 官网英文 Original Instructions 6006546-03 (07.2023)，42 页，官方直链；中文 6006183-07 (04.2026) 44 页覆盖 RW 300–900/RCP 250–800/SB-KA 等更宽范围，只作交叉核对、不拼版；只收 RW 400 / RW 650 [NG] 潜水搅拌器，50 Hz 基本型号 RW 4021–4024、4031–4033、6521–6525、6531–6533，60 Hz 基本型号 RW 4021–4024、4031、6521–6522、6531–6535，flow ring 为选配变体不另建型号；不含共用手册中的 RCP 400/500 回流泵（r6 RCP inflow cone 排除）、XRW、RW 300/900、RW 480、RW 550 DM、RW 400/650 LW 及其他厂家搅拌器；§7.2.1（p38）不是结构化故障表，而是统一现象“heavy vibrations develop or uneven flow patterns occur”下 7 条 Possible causes 项目符号 + 统一立即停机检查处置，取 RW 相关 6 条 r1 浸没不足、r2 叶轮区曝气、r3 转向错误、r4 螺旋桨损坏、r5 RW flow ring 受阻（仅装导流圈时）、r7 安装件损坏/松动建 1 条条目 / 6 条原因；r4 原文只写 Propeller，按 RW 螺旋桨纳入并注明；段末过载频繁跳闸、DI 密封或定子温度传感器动作只是同样立即停机的通用触发，不另编原因；手册无故障代码表、无齿轮箱，不把 unknown-tree 的原因反向写入；浸没/转向/防爆等关键边界与版本冲突照录不推算；6 个 cause_key 中 7.2.1-r4 已挂同品牌旧型号 `sulzer-jiangxinzhou-rw6553-propeller-break-2006` 作 L2 旁证（非当前 [NG] 型号级覆盖，不套 470 r/min、229 kg、3 mm、45° 等数值）；其余 5 个暂无已挂载案例；同型号 Crispijana RW6533 高浓度污泥轴承损坏/电机烧毁案例不属 §7.2.1 任一原因、不挂载，仅作边界）；**螺杆泵**：**NETZSCH（耐驰）NEMO NM BY 系列**（NETZSCH Pumps North America 英文 Operating and Maintenance Instructions，Model Number: NM BY，60 页，附 2011-11 VFD 专页，第三方 E.W. Process 托管、非官网直链，来源性质如实标注；泵规格 NM 015、021、031、038、045、053、063、076、090、105、125，具体订单型号/级数/压力/材质/转速/功率按铭牌与订货确认书；不含 NEMO NS、BP、SA、BT、MY 等其他系列及其他品牌；第8章 8.1 Trouble Chart（p36）为 11 个现象列 P1–P11 × 30 条原因行 8-r1–8-r30 的矩阵，p37 为同行 30 条 Remedy，90 个矢量 X 已逐格还原，按现象列拆为 11 条条目、90 条原因记录（30 条原因行全覆盖，跨列重复原因保留在各条目本地 c1…）；8-r11 原表只在 P2–P5 勾选、未在 P11 勾选，照录不补；8-r7/8-r8 未在 P3/P4 勾选，不挪列；8-r26 Remedy 写“page 7.4”与本书 §7.4 双端面机封缓冲液不符，照录；严禁干运转/禁止对关闭阀门运行/正排量爆管压力/变频须恒转矩 VFD 且接 PTC 等安全门照录；未给非防爆温度上下限、粘度/密度/含固率/功率等不推算；unknown-tree 缺口只记录不改树；已挂 7 条原因行（8-r3、8-r4、8-r15、8-r16、8-r18、8-r29、8-r30）的 L2 旁证，对应 11 个原因记录（第 11 次新增：8-r29 挂同系列 NM063BY01L06V 期刊案例与魏村跨品牌弱旁证，8-r30 挂同系列 NM063BY01L06V；魏村为低—中置信跨品牌弱旁证，不计型号级覆盖）；其余 23 条原因行（79 条原因记录）暂无公开可溯源合格案例，品牌级边界案例 Leesburg VFD 启动不挂载）11 个现象 / 90 条原因记录（覆盖 30 条原因行）。共 **284 条故障条目、1280 条原因**，全部逐字出自对应厂商资料摘录并带原文出处；另补 **143 篇公开维修案例（L2）** 作为旁证（含水泵、罗茨风机、格栅、叠螺脱水机、带式压滤机、螺杆泵、潜水搅拌器等；已引用 107 篇，另 36 篇为尚未挂载的边界/搜索记录）；284 条故障条目中 228 条、1280 条原因中 383 条已有至少 1 条案例旁证（共 570 次引用），剩余 897 条原因暂无任何案例；整条零案例 56 条：EBARA DL W/C 的 `short-stop`（2 原因），格兰富 SE/SL 9–30 kW 的 `no-start`（1 原因），HDSR 漏油、锦工漏油（各 1 原因），ProMinent Sigma/2 Basic S2Ba 的 `low-pressure`、`relief-leak`、`overheat`（3 条条目 / 5 原因），立丰 MDS410 的 17 条条目（25 原因）、NETZSCH NEMO NM BY 的 5 条条目（40 原因记录）、百事德 BK 的 5 条条目（26 原因）、龙粤带式压滤机的 7 条条目（7 原因）、江苏如克转鼓格栅的 6 条条目（19 原因；减速机故障与衬套磨损 2 条已有跨品牌弱旁证）、智楷卧螺离心机的 6 条条目（37 原因，全部零案例；另有 6 条部分挂载条目余 39 条零原因）、唐山天兴 CG7D-6000 中心传动刮泥机的 3 条条目（3 原因，全部零案例；第三方文库全文副本、仅单一型号）；安全门引 CJJ 60-2011。设备目录 `references/catalog.yaml`（8 大类 21 子类，其中普通潜水排污泵 24 个 active 系列（南方泵业 WQ-QG 切割型暂保留在 cnp-wq 单 line；KSB Amarex KRT 仅部分规格可选 S 型切割叶轮，暂保留在 ksb-amarex-krt 单 line）、切割型潜水排污泵 7 个 active 系列、Flygt N（其他型号）1 个 planned 系列、格栅 `bar-screen` 1 个 active 系列（lanjiang-rotary-screen）、`drum-screen` 1 个 active 系列（ruke-drum-screen）、板框压滤机 `plate-filter` 1 个 active 系列（plate-filter-jinkaidi）、`decanter` 1 个 active 系列（decanter-zhikai）、刮泥机 `scraper` 1 个 active 系列（tianxing-cg7d）、罗茨鼓风机 5 个 active 系列、计量泵/加药泵 1 个 active 系列、叠螺脱水机 `screw-press` 1 个 active 系列（lifeng-mds410）、带式压滤机 `belt-filter` 1 个 active 系列（longyue-belt-filter）、螺杆泵 `screw-pump` 1 个 active 系列（netzsch-nemo-nm-by）、潜水搅拌器/推流器 `submersible-mixer` 1 个 active 系列（abs-rw400-650-ng），其他设备 planned）+ `scripts/resolve.py` 未知设备定位 + `lookup.py` 按系列过滤，见 `docs/framework.md`。早期 CJJ 60 条文版 3 条已移到 `references/_archive_v1/`，只作对照。
>
> 为什么换源：CJJ 60 是“应…”的义务条款，不是“坏成什么样、怎么查”的排故知识；排故知识在厂家型号手册的故障表和现场案例里。CJJ 60 现在只当安全门和阈值用。

> 未知型号模式（v3）：不知道品牌/系列/型号也能排故。`references/unknown-model.md` + `scripts/unknown_model.py` 给第一轮通用现场初筛；`references/unknown-trees/*.yaml` 21 张通用物理因果决策树 + `scripts/unknown_diagnose.py` 按“现象分流 → 外部条件 → 本体 → 电气/保护/控制 → 待拆检”逐问，把现场可观察证据收敛到**已确认 / 高度怀疑 / 待拆检 / 安全停机**四类终点。覆盖目录全部 8 大类 / 21 类型，不引用任何型号级 cause、阈值或案例；具体间隙/阈值/绝缘值/轴承型号/PLC 参数在未知型号下统一标“需查型号手册/铭牌/拆检”。`unknown_diagnose.py --check` 校验 21/21 全覆盖、可达性、无环、无品牌名；`--check-paths` 把 21 张树全部 2259 条根→终点路径逐条实跑；评测集 28 条自然语言推断 + 77 条代表路径；演示脚本与验收记录见 `docs/unknown-mode-demo.md`。

## 和最近的邻居差在哪

| | [wastewater-ops-agent](https://github.com/xianyouxupeng/wastewater-ops-agent) | 本项目 |
|---|---|---|
| 覆盖面 | 10 条故障树，其中 8 条是**工艺异常**（氨氮/COD/TN/TP 超标、污泥膨胀、生物泡沫、二沉池漂泥、污泥老化），设备类只有曝气系统 1 条 | 只做**设备本体故障**，并下钻到**型号**（`applies_to` 写明品牌/系列/型号） |
| 形态 | 静态故障树 + Streamlit 应用，必须接 Ollama 或在线 API | **追问树**：一次只问一个问题，走 `then / conclude / see / other` 四种落点；Skill 包离线可跑，宿主自带模型 |
| 溯源 | 大量引用“厂内SOP-A03/B01/E01”这类不可核编号 | 每条原因 `quote` 逐字出自厂家说明书摘录，`validate.py` 去空白后子串比对，对不上 CI 就红；131 篇补充维修案例的 `quote` 同样逐字出自 `references/cases/` 摘录并带题录；安全条款逐字出自 CJJ 60 摘录 |
| 质量保证 | `validate.py` 65 条全过 | `validate.py` 284 条全过；结构+追问树可达性+引文校验+目录校验 + `unknown_diagnose.py --check` 21/21 通用树校验 + `--check-paths` 2259 条路径实跑 + `eval.py` 跑检索分类、设备定位、追问路径、未知型号推断与诊断路径（2639 项），GitHub Actions 自动跑 |

## 仓库结构

```
├── SKILL.md                    # 给宿主 Agent 的说明书：流程、输出模板、硬规则
├── references/
│   ├── catalog.yaml            # 设备目录：大类→子类→品牌系列→条目索引（含位置/特征/别称）
│   ├── schema.md               # 条目字段定义与校验规则
│   ├── manuals/
│   │   ├── sulzer-j-series.md  # 厂家说明书摘录（表6故障排除表、表5 C.W.L.、绝缘电阻等）
│   │   ├── desmi-xp.md         # DESMI XP 说明书摘录（第7节故障诊断表，多源对照用）
│   │   ├── liancheng-wqx.md    # 连成 WQX 说明书摘录（4 类故障表，已建条目）
│   │   ├── grundfos-sl1-slv.md # 格兰富 SL1/SLV 说明书摘录（第 10 节 8 类故障表，已建条目）
│   │   ├── ksb-amarex-n.md     # KSB Amarex N 说明书摘录（第 8 章表 27 故障帮助，已建条目）
│   │   ├── ksb-amarex-krt.md   # KSB Amarex KRT 俄文 IOM 01228612（2013-06-26，88 页，InterPumps 托管；第 8 章表 30 单一矩阵表 5 列 × 23 行；非全系切割，仅 40-250/G 可选 S 型切割叶轮）
│   │   ├── flygt-3102.md       # Flygt 3102 英文 IOM 第 7 章摘录（英文原文 + 项目中文翻译）
│   │   ├── flygt-3127.md       # Flygt 3127 英文 IOM 第 7 章摘录（英文原文 + 项目中文翻译）
│   │   ├── flygt-3085.md       # Flygt 3085 英文 IOM 第 7 章摘录（英文原文 + 项目中文翻译）
│   │   ├── flygt-3069.md       # Flygt 3069 英文 IOM 第 7 章摘录（英文原文 + 项目中文翻译）
│   │   ├── flygt-3171.md       # Flygt 3171 西班牙文 IOM 第 7 章摘录（西班牙文原文 + 项目中文翻译）
│   │   ├── flygt-3202.md       # Flygt 3202 英文 IOM 第 7 章摘录（英文原文 + 项目中文翻译，72 页在线版）
│   │   ├── flygt-3301.md       # Flygt 3301 西班牙文 IOM 第 7 章摘录（西班牙文原文 + 项目中文翻译，86 页）
│   │   ├── flygt-3312.md       # Flygt 3312 俄文 IOM 第 7 章摘录（俄文原文 + 项目中文翻译，164 页，N 液压共用手册，仅收 N3312）
│   │   ├── flygt-3315.md       # Flygt 3315 西班牙文 IOM 第 7 章摘录（西班牙文原文 + 项目中文翻译，89 页，6 个 N 液压型号）
│   │   ├── flygt-3356.md       # Flygt 3356 俄文共用 IOM 第 7 章摘录（俄文原文 + 项目中文翻译，164 页，仅取 N3356）
│   │   ├── flygt-3400.md       # Flygt 3400 俄文共用 IOM 第 7 章摘录（俄文原文 + 项目中文翻译，164 页，仅取 N3400，含 7xx/8xx 低压与 1.2–6.6 kV 中压驱动）
│   │   ├── flygt-3531.md       # Flygt N3531 单型号俄文 IOM 885392_3.0 摘录（俄文原文 + 项目中文翻译，124 页，2016-01；仅 P/T/Z，含 7xx/8xx/9xx 低压与 1.2–6.6 kV 中压驱动）
│   │   ├── flygt-3231.md       # Flygt 3231 俄文共用 IOM 第 7 章摘录（俄文原文 + 项目中文翻译，164 页，仅取 N3231；仅 ≤1 kV，安装型式 P/S/T/Z）
│   │   ├── flygt-3306.md       # Flygt 3306 俄文共用 IOM 第 7 章摘录（俄文原文 + 项目中文翻译，164 页，仅取 N3306；仅 ≤1 kV，安装型式 P/S/T/Z，叶轮仅铸铁/Hard-Iron™）
│   │   ├── abs-xfp-pe1-pe3.md  # Sulzer ABS XFP PE1–PE3 英文 IOM 第 15 章摘录（英文原文 + 项目中文翻译，54 页，6005675en 07 01.2026；PE1–PE3 含 100E-CP/150G-CP，防爆标配 Ex h db IIB T4）
│   │   ├── ebara-dkeu-dkexu.md # EBARA DKEU / DKEXU 英文 IOM §7 摘录（英文原文 + 项目中文翻译，28 页，rev. A0106-02；50–250 口径 47 个型号行，仅湿井安装，DKEU 非 FM / DKEXU 为 FM/FMc）
│   │   ├── cnp-wq.md          # 南方泵业 WQ / WQF / WQ(JY) / WQ-QG 产品综合样本/使用说明书摘录（中文原文，编号 20250810，样本 p1–49；故障表 p44 共 5 组 25 条；WQ-QG 切割型暂留本 line，2026 版仅交叉核对）
│   │   ├── liancheng-wq2.md    # 上海连成 WQ(II) 系列小型潜水排污泵样本/使用说明书摘录（中英双语，2018 第一版第一次印刷，样本 p1–13；故障表 p12 共 4 组 18 条；非切割型，与 WQX 不同系列；2023 重印版仅边界）
│   │   ├── grundfos-se-sl.md   # 格兰富 SE / SL 9–30 kW 安装和操作说明书摘录（中文，98142266 / ECM 1463063 / 09.2026，PDF 44 页；第 9 章 p27–28 共 6 组 31 条；非切割，不含旧 SL1/SLV 1.1–11 kW）
│   │   ├── wilo-rexa-pro-s04.md # Wilo-Rexa PRO-S04 安装及操作说明摘录（中文，6094311 Ed.02/2026-05，PDF 32 页；切割型，第 10 章 p24–25 共 6 组 38 条；仅收 S04，不含 S03/S02）
│   │   ├── flygt-3153.md       # Flygt 3153 德文 IOM 第 7 章摘录（德文原文 + 项目中文翻译）
│   │   ├── huadong-hdsr.md     # 华东风机 HDSR 罗茨鼓风机说明书摘录（第九章故障表）
│   │   ├── baishide-bk.md      # 百事德 BK 型罗茨鼓风机说明书摘录（第七章故障表，17 页第三方全文副本）
│   │   ├── baishide-bkw.md     # 百事德 BKW 型罗茨鼓风机说明书摘录（第七章故障表）
│   │   ├── jingong-jgr.md      # 章丘锦工 JGR 系列三叶罗茨鼓风机说明书摘录（第九章故障表+脚注子表）
│   │   ├── fengyuan-fsr.md     # 山东章丘丰源 FSR 系列罗茨鼓风机说明书摘录（第八章故障表）
│   │   ├── longyue-belt-filter.md  # 广州龙粤环保 渣（泥）带式（辊式）脱水机说明书摘录（16 页第三方全文，第 10 章 10 行故障表）
│   │   ├── lanjiang-rotary-screen.md  # 南京兰江泵业回转式格栅清污机厂商技术文章摘录（安装/维保/4条故障表）
│   │   ├── ruke-drum-screen.md  # 江苏如克环保 转鼓式格栅除污机厂商技术文章摘录（网页资料，35°安装/维保/8组22条故障表）
│   │   └── plate-filter-jinkaidi.md  # 佛山市金凯地过滤设备有限公司 压滤机使用说明书摘录（19页PDF，10行故障表/液压/安全）
│   ├── standards/
│   │   └── cjj60-excerpts.txt  # CJJ 60 条文摘录（现只用于 safety 安全门）
│   ├── unknown-trees/          # 21 张未知型号通用诊断树 YAML（按 catalog 21 个类型 id 命名，schema_version: 1；每张含 safety/start/nodes/outcomes，4 级终点；结构与品牌名校验见 unknown_diagnose.py）
│   │   ├── submersible-sewage-pump.yaml   # 潜水排污泵
│   │   ├── submersible-cutting-pump.yaml  # 切割型潜水排污泵
│   │   ├── screw-pump.yaml / dosing-pump.yaml        # 螺杆泵 / 计量泵
│   │   ├── bar-screen.yaml / drum-screen.yaml        # 格栅机 / 转鼓格栅
│   │   ├── roots-blower.yaml / centrifugal-blower.yaml / surface-aerator.yaml  # 鼓风/曝气
│   │   ├── scraper.yaml / suction-dredger.yaml       # 刮泥机 / 吸泥机
│   │   ├── belt-filter.yaml / plate-filter.yaml / decanter.yaml / screw-press.yaml  # 污泥脱水
│   │   ├── submersible-mixer.yaml / mixer.yaml       # 加药与搅拌
│   │   ├── screw-conveyor.yaml / belt-conveyor.yaml  # 输送设备
│   │   └── gate-valve.yaml / penstock.yaml           # 阀门 / 闸门与启闭机
│   ├── cases/                  # L2 公开维修案例摘录（131 篇，逐字摘录+题录）
│   │   ├── xylem-swan-river-3171-2015.md # Flygt NZ-3171 替换受潮短路旧泵（厂商案例，3171 系列型号级记录，故障在旧泵）
│   │   ├── cqswjt-wulong-np3171-2025.md # 武隆厂采购原泵 NP3171.181MT433（采购公告，无故障描述，型号级边界记录，未挂原因）
│   │   ├── xylem-northumbrian-n3202.md # Xylem 官方案例：Northumbrian Water 泵站 N3202 节能记录（无故障描述，型号级边界记录，未挂原因）
│   │   ├── xylem-bromstensstaden-3301.md # Xylem 官方案例：斯德哥尔摩新建泵站安装 3 台 Flygt 3301（无故障描述，型号级边界记录，未挂原因）
│   │   ├── santacruz-puerto-deseado-3301-2025.md # 阿根廷圣克鲁斯省政府新闻：Puerto Deseado 泵站清淤防堵、优化 Flygt 3301 运行（无故障描述，型号级边界记录，未挂原因）
│   │   ├── xylem-onondaga-n3312-2018.md # Xylem 官方案例：纽约 Onondaga County 泵站 2 台 Flygt N3312 旁通 7 个月（无故障描述，型号级边界记录，未挂原因）
│   │   ├── xylem-columbia-n3312-2021.md # Xylem Rental 官方案例：田纳西 Columbia 1 台 Flygt N3312 旁通 8 个月（无 N3312 故障描述，型号级边界记录，未挂原因）
│   │   ├── santacruz-caleta-olivia-3315-2025.md # 圣克鲁斯省政府通报：Caleta Olivia 渗透水厂取水泵 Flygt 3315 定子绕组绝缘下降、抽泵修复（挂 3315 trip c5，供水工况仅作旁证）
│   │   ├── xylem-rome-vatican-3315-2024.md # Xylem 博客：罗马—梵蒂冈地下通道污水旁通部署 2 台 Flygt 3315（无故障描述，型号级边界记录，未挂原因）
│   │   ├── bluesprings-wwtp-3356-2024.md # 美国 Blue Springs 污水处理厂 Flygt 3356 拆检修理（JCI 报价，市议会 2024 通过）：蜗壳耐磨板/叶轮磨损、下密封失效进油（挂 3356 low-flow c6，仅磨损事实型号级旁证）
│   │   ├── rde-korolev-3400-805-2021.md # 俄罗斯科罗廖夫污水泵站 3 台 Flygt 3400/805 流量降至 60–70%，空化+磨粒磨损（РДЭ 服务商案例页；挂 3400 low-flow c6，型号级磨损旁证）
│   │   ├── rde-3400-835-2024.md # 俄罗斯 РДЭ 大修 1 台 Flygt 3400/835（恢复定子绕组参数、换轴承/机械密封，2 年前曾换叶轮）；无故障现象，未挂原因（边界记录）
│   │   ├── rde-mineralnye-vody-3400-2023.md # 俄罗斯矿水城 Flygt 3400 拆检发现 CAS/振动传感器失效；泵本体失效原因未披露，未挂原因（边界记录）
│   │   ├── rde-stavropol-3400-monitoring.md # 俄罗斯斯塔夫罗波尔 Flygt 3400 大修时发现无有效监控保护；无故障现象，未挂原因（边界记录）
│   │   ├── xylem-scottish-water-3400-2025.md # Xylem 案例：苏格兰 Irvine Harbour 污水泵站 1 台 Flygt 3400 作暴雨备用；无故障描述，未挂原因（边界记录）
│   │   ├── rde-gatchina-3531-865-overhaul-2024.md # 俄罗斯加特契纳 Flygt 3531/865（275 kW，2006 年产）返厂大修，eco61 佐证该站为 N 3531；无故障现象/根因，未挂原因（边界记录）
│   │   ├── rde-3531-835-overhaul-2024.md # 俄罗斯 РДЭ 大修 Flygt 3531/835（215 kW，24,000 h 计划大修，换轴承/机封/密封圈/油）；N/C 未写明、疑似 N3531，未挂原因（边界记录）
│   │   ├── rde-veshnyaki-vladychino-nz3531-project.md # 莫斯科 КНС Вешняки-Владычино 6 台 FLYGT NZ 3531 卧式干装（4 用 2 备，215 kW）；零故障部署，未挂原因（边界记录）
│   │   ├── xylem-los-angeles-3531-bypass-2020.md # 洛杉矶 4 台 Flygt 3531 应急旁通（Xylem WEFTEC 2020，335 HP）；原文未写 N/C（24 英寸与 N3531 500 mm 不符），堵塞检测/反冲洗不挂原因（边界记录）
│   │   ├── xylem-columbus-oars-np3306-715-2017.md # 哥伦布 OARS 深隧泵站安装 1 台 Flygt NP3306.715（100 hp）作砂泵（Xylem 案例 + Wastewater Digest 同稿）；部署/无故障记录，不挂原因
│   │   ├── sulzer-kaimai-xfp100e-2013.md # 新西兰 Kaimai Valley 换用 ABS XFP 100E-CB1 PE60/4（Sulzer 厂商案例 A10145）；旧泵堵塞、XFP 零堵塞部署，不挂原因
│   │   ├── sulzer-winslow-xfp100g-xfp150e-2014.md # 美国 Winslow Township 换用 ABS XFP 100G CB1 PE210/4 与 150E CB1 PE75/4（Sulzer 厂商案例 A10140）；旧泵堵塞、XFP 零堵塞部署，不挂原因
│   │   ├── huang-jie-2001.md       # 电机腔凝水→绝缘不达标→跳闸（水泵技术）
│   │   ├── zhang-hui-2024.md       # 叶轮堵转/缺相烧毁（电器工业）
│   │   ├── hu-kai-2025.md          # 干转故障报警（工业案例库）
│   │   ├── guo-lin-song-2022.md    # 叶轮缠绕抱死（中国给水排水）
│   │   ├── wang-youjun.md          # 流量不足五类原因：口环磨损/叶轮堵塞
│   │   ├── yuan-bao-guo-2023.md    # 排水泵站潜污泵轴承/叶片磨损，靠噪音振动发现（期刊网）
│   │   ├── shi-yong-2021.md        # 机械密封损坏→油室进水→保护停机
│   │   ├── yu-ming-2012.md         # 罗茨风机叶轮损坏/同步齿轮断齿/振动噪声超标（风机技术）
│   │   ├── chen-lin-qiong-2018.md  # 罗茨风机轴承损坏频谱分析及现场处理（工业、生产）
│   │   ├── kang-ning-2016.md       # 罗茨风机出口管线堵塞→电流高、前轴承温度高跳闸（中国高新技术企业）
│   │   ├── liang-duo-lan-2009.md   # 罗茨风机转子腐蚀磨损/间隙增大/两转子撞击（河南化工）
│   │   ├── tang-jian-2011.md       # 罗茨风机齿轮箱密封失效→漏煤气带油（冶金动力）
│   │   ├── xu-jia-jian-2001.md     # 进口罗茨风机甩油盘松动→轴承缺油→断轴（水泥工程）
│   │   ├── huang-gang-2025.md      # 潜污泵叶轮堵塞+轴承破损→电流高、流量降（黄冈水务）
│   │   ├── xian-ning-2020.md       # 污泥池潜污泵叶轮异物堵塞/卡死→流量减少/不转（咸宁水务）
│   │   ├── jin-gong-jgr125-2021.md # 污水站 JGR-125 曝气风机出口压力高+地下池缺排气口→电机过载（锦工厂商案例）
│   │   ├── han-chuan-2025.md       # 污水站罗茨风机齿轮油牌号错+电机轴承缺脂→启动困难/异响（格林环保）
│   │   ├── kaopu-wwtp-2026.md      # 污水站曝气罗茨风机半年未换油+受潮锈蚀→盘车卡滞/异响/出口压力低（维修企业案例）
│   │   ├── zhongtian-wwtp-2026.md  # 污水厂罗茨风机叶轮点蚀积垢+同步齿轮/轴承磨损→风量降/异响/温升（维修企业宣传案例）
│   │   ├── tai-yuan-wwtp-2026.md   # 太原城南污水厂罗茨风机专项预防性维保（皮带/轴承/滤棉/润滑油）
│   │   ├── li-lin-wwtp-2026.md     # 惠州沥林八厂 2# 罗茨风机轴承磨损+超负荷→转子偏移→叶轮摩擦/无法运转（政府询价函，无型号）
│   │   ├── xi-feng-hang-2026.md    # 喜丰航污水厂 2 台曝气风机 BKW8016+S32 三叶/墙板磨损→性能下降（采购询价，型号级，未挂原因）
│   │   ├── xauat-grb125-2024.md    # 西安建大草堂污水厂 GRB-125 曝气风机更换齿轮/叶轮/轴承（采购公告，型号级，未挂原因）
│   │   ├── zxhn-bk5006-2026.md     # 孝南项目 6 厂区 8 台百事德 BK5006 委外维修（采购公告，无故障描述，型号级，未挂原因）
│   │   ├── bo-tuo-bang-bk5006-2020.md # 百事德 BK5006 备用风机故障灯亮→接触器线松发热（论坛 UGC，电气控制边界，未挂本体原因）
│   │   ├── nanjing-flygt-2021.md   # Flygt Steady 潜污泵机封磨损→油室/电机腔进水；上轴承跑外圆→转子扫膛→烧毁（维修企业自述）
│   │   ├── wwdmag-grundfos-2015.md # Grundfos SL1/SLV 提升泵站油脂球/抹布/施工垃圾堵塞→运行时间拉长（行业媒体）
│   │   ├── jiangsu-water-screen-2025.md # 回转式清污机单侧齿耙卡阻→齿耙倾斜、主链条脱槽（江苏水利，泵站场景）
│   │   ├── hua-dong-wwtp-2019.md   # 污水厂 125 口径曝气风机出口 55 kPa+地下池缺排气口→过载（华东风机，同 JGR-125 案例）
│   │   └── kaopu-bkw-2026.md       # 百事德风机轴承点蚀/游隙超标→金属敲击声、轴承座温升（维修企业复盘，无型号）
│   ├── faults/
│   │   ├── pump-sulzer-j-no-start.yaml   # 泵无法启动
│   │   ├── pump-sulzer-j-trip.yaml       # 启动即停（电机保护器动作）
│   │   ├── pump-sulzer-j-low-flow.yaml   # 扬程和泵送量偏低
│   │   ├── pump-sulzer-j-noise.yaml      # 噪音或振动
│   │   ├── pump-desmi-xp-no-start.yaml   # DESMI XP 无法启动
│   │   ├── pump-desmi-xp-trip.yaml       # DESMI XP 启动即停
│   │   ├── pump-desmi-xp-low-flow.yaml   # DESMI XP 流量不足
│   │   ├── pump-desmi-xp-noise.yaml      # DESMI XP 振动/噪音
│   │   ├── pump-desmi-xp-oil-seal.yaml   # DESMI XP 油室乳化/油位低
│   │   ├── pump-grundfos-sl-no-start.yaml   # 格兰富 SL1/SLV 电机不启动
│   │   ├── pump-grundfos-sl-trip.yaml       # 格兰富 SL1/SLV 运行不久保护断路器跳闸
│   │   ├── pump-grundfos-sl-thermal-trip.yaml # 格兰富 SL1/SLV 热敏开关不久跳闸
│   │   ├── pump-grundfos-sl-low-performance.yaml # 格兰富 SL1/SLV 低于标准性能/功率
│   │   ├── pump-grundfos-sl-no-water.yaml   # 格兰富 SL1/SLV 运转但不泵送液体
│   │   ├── pump-grundfos-sl-slv-high-power.yaml # 格兰富 SLV 功耗大
│   │   ├── pump-grundfos-sl-noise.yaml      # 格兰富 SL1 噪音和振动过度
│   │   ├── pump-grundfos-sl-clog.yaml       # 格兰富 SL1/SLV 水泵堵塞
│   │   ├── pump-ksb-amarex-no-liquid.yaml   # KSB Amarex N 泵运行但不输送液体
│   │   ├── pump-ksb-amarex-low-flow.yaml    # KSB Amarex N 输送流量太小
│   │   ├── pump-ksb-amarex-overcurrent.yaml # KSB Amarex N 电流/功率消耗过大
│   │   ├── pump-ksb-amarex-low-head.yaml    # KSB Amarex N 扬程偏低
│   │   ├── pump-ksb-amarex-vibration-noise.yaml # KSB Amarex N 振动和噪声
│   │   ├── pump-ksb-amarex-krt-no-liquid.yaml  # KSB Amarex KRT 泵运行但不输送液体
│   │   ├── pump-ksb-amarex-krt-low-flow.yaml   # KSB Amarex KRT 流量过低
│   │   ├── pump-ksb-amarex-krt-overcurrent.yaml # KSB Amarex KRT 电流/功率消耗过大
│   │   ├── pump-ksb-amarex-krt-low-head.yaml   # KSB Amarex KRT 扬程过低
│   │   ├── pump-ksb-amarex-krt-noise.yaml      # KSB Amarex KRT 运行不平稳、有噪声
│   │   ├── pump-flygt-3102-no-start.yaml    # Flygt 3102 泵不启动
│   │   ├── pump-flygt-3102-wont-stop.yaml   # Flygt 3102 使用液位传感器时泵不停止
│   │   ├── pump-flygt-3102-rapid-cycle.yaml # Flygt 3102 快速循环启停
│   │   ├── pump-flygt-3102-trip.yaml        # Flygt 3102 运行但电机保护跳闸
│   │   ├── pump-flygt-3102-low-flow.yaml    # Flygt 3102 输送水量太小或不出水
│   │   ├── pump-flygt-3127-*.yaml           # Flygt 3127 5 条（泵不启动/不停止/快速循环/跳闸/不出水）
│   │   ├── pump-flygt-3085-*.yaml           # Flygt 3085 5 条（同上）
│   │   ├── pump-flygt-3069-*.yaml           # Flygt 3069 5 条（同上）
│   │   ├── pump-flygt-3171-*.yaml           # Flygt 3171 5 条（同上，西班牙文手册 90049305_1.0）
│   │   ├── pump-flygt-3202-*.yaml           # Flygt 3202 5 条（同上，英文 IOM 894445_22.0）
│   │   ├── pump-flygt-3301-*.yaml           # Flygt 3301 5 条（同上，西班牙文 IOM 90049605_1.0）
│   │   ├── pump-flygt-3312-*.yaml           # Flygt 3312 5 条（同上，俄文 IOM 887315_5.0，仅收 N3312）
│   │   ├── pump-flygt-3315-*.yaml           # Flygt 3315 5 条（同上，西班牙文 IOM 899123_26.0，6 个 N 液压型号）
│   │   ├── pump-flygt-3356-*.yaml           # Flygt 3356 5 条（同上，俄文共用 IOM 887315_5.0，仅取 N3356，≤1 kV）
│   │   ├── pump-flygt-3400-*.yaml           # Flygt 3400 5 条（同上，俄文共用 IOM 887315_5.0，仅取 N3400，含 7xx/8xx 低压与 1.2–6.6 kV 中压）
│   │   ├── pump-flygt-3531-*.yaml           # Flygt 3531 5 条（N3531 单型号俄文 IOM 885392_3.0，仅 P/T/Z，含 7xx/8xx/9xx 低压与 1.2–6.6 kV 中压）
│   │   ├── pump-flygt-3231-*.yaml           # Flygt 3231 5 条（俄文共用 IOM 887315_5.0，仅取 N3231，≤1 kV，安装型式 P/S/T/Z）
│   │   ├── pump-flygt-3306-*.yaml           # Flygt 3306 5 条（俄文共用 IOM 887315_5.0，仅取 N3306，≤1 kV，安装型式 P/S/T/Z，叶轮仅铸铁/Hard-Iron™）
│   │   ├── pump-abs-xfp-pe1-pe3-*.yaml      # Sulzer ABS XFP PE1–PE3 4 条（英文 IOM 6005675en 07 01.2026 第 15 章 Table 16，4 组 12 行；PE1–PE3，含 100E-CP/150G-CP）
│   │   ├── pump-ebara-dkeu-dkexu-*.yaml     # EBARA DKEU / DKEXU 5 条（英文 IOM rev. A0106-02 §7 Troubleshooting，5 组 29 行；50–250 口径 47 个型号行，仅湿井）
│   │   ├── pump-cnp-wq-*.yaml              # 南方泵业 WQ / WQF / WQ(JY) / WQ-QG 5 条（产品综合样本/使用说明书 p44 常见故障及解决方法，5 组 25 行；WQ-QG 切割型暂留本 line，40 口径补充型号含在内）
│   │   ├── pump-liancheng-wq2-*.yaml       # 上海连成 WQ(II) 4 条（产品样本/使用说明书 p12 故障原因及排除方法，4 组 18 行；非切割型，与 WQX 不同系列）
│   │   ├── pump-grundfos-se-sl-*.yaml      # 格兰富 SE / SL 9–30 kW 6 条（中文 IOM 98142266 09.2026 第 9 章 p27–28，6 组 31 行；非切割，不含旧 SL1/SLV 1.1–11 kW）
│   │   ├── pump-wilo-rexa-pro-s04-*.yaml   # Wilo-Rexa PRO-S04 6 条（中文 IOM 6094311 Ed.02/2026-05 第 10 章 p24–25，6 组 38 行；切割型，仅收 S04）
│   │   ├── pump-liancheng-wqx-low-flow.yaml  # 连成 WQX 流量不足或不出水
│   │   ├── pump-liancheng-wqx-no-start.yaml  # 连成 WQX 不能起动
│   │   ├── pump-liancheng-wqx-stator-burn.yaml # 连成 WQX 定子烧坏
│   │   ├── pump-liancheng-wqx-overcurrent.yaml # 连成 WQX 电流过大
│   │   ├── screen-lanjiang-overload.yaml # 格栅过载报警、停机（卡阻/链条过紧）
│   │   ├── screen-lanjiang-chain-deviation.yaml # 格栅链条跑偏、单边磨损
│   │   ├── screen-lanjiang-poor-discharge.yaml  # 格栅卸渣不净、杂物粘连耙齿
│   │   ├── screen-lanjiang-noise.yaml    # 格栅运行异响、振动大
│   │   ├── screen-ruke-*.yaml             # 江苏如克转鼓格栅除污机 8 条（电机无法起动/转向相反/保险丝熔断或继电器跳开/电机过载/减速机故障/螺旋体堵塞/衬套松开/衬套磨损）
│   │   ├── plate-filter-jinkaidi-*.yaml     # 金凯地板框压滤机 10 条（压力不足/保压不足/滤板漏料/滤板破裂/滤板抬起/滤液浑浊/液压噪声/主梁弯曲/过滤效果差/拉板脱钩）
│   │   ├── blower-hdsr-*.yaml             # 华东风机 HDSR 罗茨鼓风机 10 条（风机不转/异响振动/过热/气流不足/超压/漏油/电机不转/反转/电机过热/转速过低）
│   │   ├── blower-bk-*.yaml               # 百事德 BK 罗茨鼓风机 5 条（不转/异响振动/过热/漏油/风量不足）
│   │   ├── blower-bkw-*.yaml              # 百事德 BKW 罗茨鼓风机 5 条（不转/异响振动/过热/漏油/风量不足）
│   │   ├── blower-jingong-*.yaml          # 锦工 JGR 罗茨鼓风机 10 条（不转/异响/过热/风量不足/漏油/电机不转/反转/过热/转速低/超压）
│   │   ├── blower-fengyuan-*.yaml         # 丰源 FSR 罗茨鼓风机 9 条（风量不足/超流/过热/撞击声/轴承齿轮/轴叶轮/漏油/振动/安全阀失灵）
│   │   ├── belt-filter-longyue-*.yaml      # 龙粤带式压滤机 10 条（电控不通电/气压表不能调/自动停机/滤网跑偏/辊轴不转/滤饼含水率高/两侧漏泥/滤液悬浮物多/滤网清洗不干净/絮凝效果差）
│   └── _archive_v1/            # 早期 CJJ 60 条文版 3 条，不参与校验
├── scripts/
│   ├── resolve.py              # 未知设备定位：型号/子类/大类/没认出，不猜
│   ├── catalog.py              # 设备目录查询：list / show
│   ├── lookup.py               # 零模型检索：先按型号锁定系列，再关键词打分
│   ├── triage.py               # 追问树执行器：按 answers 沿 triage 走到结论
│   ├── unknown_model.py        # 未知型号静态通用初筛 + 类型分类（覆盖 8 大类 / 21 类型）
│   ├── unknown_diagnose.py     # 未知型号通用诊断树引擎/校验器（21 类型；--check / --check-paths / --check-type / --list / --answers / --interactive）
│   ├── validate.py             # 结构 + 追问树完整性 + 引文逐字 + 目录一致性校验
│   └── eval.py                 # 跑 tests/ 下五个种子集：检索分类 + 设备定位 + 追问路径 + 未知型号类型推断 + 未知型号诊断路径
├── tests/
│   ├── cases.jsonl             # 427 题：检索分类（397 diagnose + 6 歧义 + 22 超范围 + 2 模糊）
│   ├── identify.jsonl          # 298 题：设备定位（型号/子类/大类/待收录/未认出/多系列歧义/多设备拆句/新品牌系列）
│   ├── unknown_cases.jsonl     # 28 题：未知名自然语言推断（21 类型 + 3 泛称 + 2 未识别 + 2 安全红线）
│   ├── unknown_paths.jsonl     # 77 条：21 类型代表回答路径（四类终点 + 本轮新增类型重点场景）
│   └── triage_paths.jsonl      # 1809 条：追问树有效路径（Sulzer 26 + DESMI 38 + 兰江格栅 14 + 连成 WQX 22 + 格兰富 SL1/SLV 34 + 格兰富 SE/SL 9–30 kW 37 + KSB Amarex N 40 + KSB Amarex N S 32-160 33 + KSB Amarex KRT 46 + Flygt 3102 28 + Flygt 3127 28 + Flygt 3085 28 + Flygt 3069 28 + Flygt 3171 34 + Flygt 3202 34 + Flygt 3301 34 + Flygt 3312 34 + Flygt 3315 34 + Flygt 3356 34 + Flygt 3400 34 + Flygt 3531 34 + Flygt 3231 34 + Flygt 3306 34 + ABS XFP PE1–PE3 16 + EBARA DKEU / DKEXU 34 + 南方泵业 WQ 30 + 上海连成 WQ(II) 22 + Wilo-Rexa PRO-S04 44 + Wilo-Rexa PRO-S03 44 + EBARA DL W/C 49 + Wilo-Rexa MINI3-S 16 + Flygt 3153 28 + 华东风机 HDSR 57 + 百事德 BK 33 + 百事德 BKW 33 + 锦工 JGR 56 + 丰源 FSR 42 + 立丰 MDS410 64 + ABS RW 400/650 7 + NETZSCH NEMO NM BY 101 + 龙粤带式压滤机 20 + 江苏如克转鼓格栅 79 + 金凯地板框压滤机 102 + 智楷卧螺离心机 159 + 唐山天兴刮泥机 9）
├── docs/
│   ├── framework.md            # 整体框架：设备目录、未知设备定位、按系列检索防串条目
│   ├── unknown-mode-demo.md    # 未知型号模式演示脚本与验收记录（9 个实际运行案例 + 自动化验收）
│   ├── authoring-workflow.md   # 写条目的工作流 SOP（分层、triage 规则、案例、自检表、坑位）
│   ├── multisource-comparison.md  # 多品牌手册对照（含 Sulzer / DESMI XP / 连成 WQX / KSB Amarex N / N S / Flygt 等差异、阈值口径）
│   └── prior-art.md            # 动手前的查重记录
└── .github/workflows/ci.yml
```

## 用法

```bash
pip install pyyaml

# 1. 校验全部条目与目录（结构、追问树、引文逐字比对、catalog 一致性）
python scripts/validate.py
# 施工中只查刚改的系列/大类（快，不打印全库）：
python scripts/validate.py --series flygt-3356
python scripts/validate.py --category pump

# 2. 不知道设备是什么：先定位
python scripts/resolve.py "进水渠上的齿耙卡住了"
python scripts/catalog.py list

# 2.1 不知道型号：先做第一轮通用现场初筛（不给型号级结论）
python scripts/unknown_model.py "潜水泵在水下，出水很小，有平稳嗡嗡声，阀门全开，没漏水"

# 2.2 不知道型号但要做决定性排故：沿 21 类通用诊断树逐问，收敛到四类终点之一
python scripts/unknown_diagnose.py --list                  # 查看 21 类型与目录状态
python scripts/unknown_diagnose.py --check                 # 校验 21/21 全覆盖、可达性、无环、无品牌名
python scripts/unknown_diagnose.py --check-paths           # 2259 条根→终点路径逐条实跑，覆盖 399 个终点
python scripts/unknown_diagnose.py "潜水泵在水下，出水很小，有平稳嗡嗡声，阀门全开，没漏水" --interactive
# 或脚本化回答（选项 key 见 YAML）：
python scripts/unknown_diagnose.py --type submersible-sewage-pump --answers "low_flow,running,open_low_pressure,enough,blocked"

# 3. 检索一条现场描述（自动按提到的品牌/型号过滤）
python scripts/lookup.py "Sulzer J7 的泵嗡嗡响但是不转"

# 4. 按追问树走（q1 回答 b，q4 回答 a）
python scripts/triage.py pump-sulzer-j-no-start --answers "q1=b,q4=a"

# 5. 跑种子评测（检索分类 427 + 设备定位 298 + 追问路径 1809 + 未知型号推断 28 + 未知型号路径 77 = 2639 项）
python scripts/eval.py
# 施工中只跑刚改的系列/大类相关用例：
python scripts/eval.py --series flygt-3356
python scripts/eval.py --category pump
```

未知型号模式的完整演示脚本与验收记录见 `docs/unknown-mode-demo.md`。

把 `SKILL.md` 交给能读本地文件的 Agent 宿主即可使用；脚本只是保证“不编”和“可复测”的护栏。

## 快速演示（5–10 分钟）

按下面 5 步演示“未知型号初筛/通用诊断 → 未知设备定位 → 型号检索 → 有案例旁证的追问 → 零案例边界”：

```bash
# 0. 不知道型号：先做通用现场初筛，并沿通用诊断树收敛到结论（不引用任何型号级结论）
python scripts/unknown_model.py "潜水泵在水下，出水很小，有平稳嗡嗡声，阀门全开，没漏水"
python scripts/unknown_diagnose.py --type submersible-sewage-pump --answers "low_flow,running,open_low_pressure,enough,blocked"

# 1. 未知设备先定位（格栅机，不猜型号）
python scripts/resolve.py "进水渠上的齿耙卡住了"

# 2. 按型号查条目（命中 KSB Amarex KRT 流量过低）
python scripts/lookup.py "KSB Amarex KRT 流量不足"

# 3. 沿追问树走到 c4“内部零件磨损”，输出里会带 KSB 本钢会议论文案例旁证
python scripts/triage.py pump-ksb-amarex-krt-low-flow --answers "q1=c,q2=c,q3=b,q4=b,q5=b,q6=b,q7=a"

# 4. 零案例边界：只输出手册出处和方法，不编造案例
python scripts/triage.py pump-grundfos-se-sl-no-start --answers "q1=a"
```

讲解要点：第 0 步展示“不知道型号也能先给安全通用初筛，再沿通用树用现场证据收敛到‘已确认/高度怀疑/待拆检/安全停机’，不把问型号当门槛”；第 3 步展示“手册原因 + 同品牌同系列公开案例旁证”；第 4 步展示“没有公开案例时，只给手册出处，不硬挂跨品牌案例”。更完整的边界和零结果说明见下节。

## 已知边界与零案例说明

- **未知型号模式**：用户没有品牌/系列/型号时，先按 `references/unknown-model.md` 和 `scripts/unknown_model.py` 给出 2–3 项现场可观察检查 + 安全提示，并索取铭牌/照片；再用 `scripts/unknown_diagnose.py` 沿 `references/unknown-trees/*.yaml` 的 21 张通用诊断树逐问，靠现场证据收敛到 **已确认 / 高度怀疑 / 待拆检 / 安全停机** 四类终点，并说明还需要查型号手册/铭牌/拆检的部分。覆盖目录全部 **8 大类 / 21 类型**（active 与 planned 类型都可走通用树；planned 类型仍明确“目录已建、条目未收录”）；未确认型号前不引用任何具体系列的原因、阈值或案例，不把“请提供型号”作为停止回答的理由；通用树不含品牌/系列名，也不改型号级 `references/faults/*.yaml`。
- **同品牌同系列待补 83 条**：R2–R4 检索后仍无“同品牌 + 同系列/明确型号 + 目标设备自身故障”的可溯源公开案例；其中 9 条完全无任何案例引用（ABS XFP PE1–PE3 的 `cycling`/`low-flow`、南方泵业 WQ 的 `bearing-heat`、EBARA DL W/C 的 `short-stop`/`vibration-noise`、格兰富 SE/SL 9–30 kW 的 `no-start`、HDSR 电机不转/漏油、锦工 JGR 漏油）。
- 其余 74 条只有跨品牌、同品牌其他系列或弱旁证；跨品牌不当作合格覆盖，不硬挂、不编造。
- **边界案例不挂载**：`sulzer-xfp-downtime-contrablock-2025`（XFP 堵塞/ContraBlock Evo 改造，未写 PE 机座）、`jingong-jgr-oil-leak-2021`（锦工官网机械密封技术文章自述）、`ksb-amarex-krt-shaft-break-2018` 等只作记录，不挂 cause_key。
- `ksb-bengang-krtk150-2005` 已挂到 KSB Amarex KRT 的 `low-flow` c4 与 `low-head` c2，只旁证“内部零件腐蚀/磨损”，原文未给磨损前后流量/扬程数值，不确认现象列、不套用阈值；`ksb-pukekohe-krt-2025` 在 `overcurrent`/`noise` 中仅作堵塞弱旁证；第 6 次增补复用既有案例补挂 KRT `low-flow` 8-r1（Terneuzen 跨泵型弱旁证）、8-r10/8-r18（安庆污泥泵夹气；r18 仅弱旁证）、`overcurrent` 8-r3（濮阳过载）、8-r16（黄冈轴承破损，原文未写滚动轴承），均不套数值；第 7 次补挂 `process-paifang-pump-overheat-2024`→`no-liquid` 8-r19（PROCESS《流程工业》2024(03)，某城市污水处理公司排涝泵站普通隔套冷却潜污泵超温报警→冷却后温度开关复位可重启；跨品牌弱旁证，非 KRT、非满水工况，不挂 8-r20/8-r21/8-r23）；KRT 40 个 cause_key 中 15 个有旁证、其余 25 个暂无公开案例。
- 以后若找到新的可溯源同品牌案例再补；没有就保持零结果。
- 第 11 次补充：`shaft-seal-leak` 的 `8-r29`（机械密封动环与配对环失效）由同系列具体型号 NM063BY01L06V 的期刊案例 `chemical-plant-nm063by-mech-seal-2020` 覆盖，并挂既有 `weicun-waterworks-screw-pump-seal-2024` 作跨品牌低—中置信弱旁证；`8-r30`（弹性体损坏/溶胀/发脆）由同一 NM063BY 案例覆盖。该条目整条零案例状态解除，NETZSCH 剩余 5 条条目 / 40 条原因、全库整条零案例 29 条 / 75 条原因；魏村不计型号级覆盖，NM063BY 案例厂名匿名、作者单位兰州石化维达公司不作事故厂名，不套用 20 次/20 d 等个案数值。
- **剩余零案例暂冻结（2026-12-26）**：第 10–11 次后原剩余 29 条条目 / 75 条原因均已进行专门检索或早期批次检索，本轮新增百事德 BK 5 条条目 / 26 条原因（零案例）、龙粤带式压滤机 7 条条目 / 7 条原因（其余 3 条有跨品牌弱旁证）也已完成 C 区检索，合计 41 条条目 / 108 条原因均已检索；暂未获得符合“具体厂/机 + 故障现象 + 检查原因 + 处置结果”的新公开案例，状态为“已检索、暂冻结”；其中 HDSR、JGR 漏油与 KRT 剩余 25 条维持冻结。后续不再单开零案例检索小轮次，有新公开材料再补；冻结不代表否定这些原因，只表示当前公开来源不足，跨品牌/弱旁证仍按已挂载口径保留。

## 怎么新增一条

1. 在 `references/catalog.yaml` 里确认/新建子类与系列（planned 只建目录，active 才挂条目）；
2. 把用到的厂家说明书段落逐字抄进 `references/manuals/<doc>.md`（写清文档名、原文链接、摘录日期）；
3. 新建 `references/faults/<id>.yaml`，按 `schema.md` 填 `applies_to`、`triage`、`causes`、`safety`，并把 id 登记到 catalog 对应系列的 `entries`；
4. `tests/identify.jsonl` 加定位用例，`tests/cases.jsonl` 加检索用例，`tests/triage_paths.jsonl` 加路径用例；
5. 施工中先跑增量自检：`python scripts/validate.py --series <line-id>`、`python scripts/eval.py --series <line-id>`（只看本轮系列；大范围改动可用 `--category pump`）；**提交前再跑一次全量** `python scripts/validate.py` 和 `python scripts/eval.py`，全过再提交（CI 也会跑全量）。

## 路线图

- [x] 整体框架：设备目录 `catalog.yaml` + 未知设备定位 `resolve.py` + lookups 按系列过滤 + 目录校验
- [x] 潜水排污泵扩到第二本手册（DESMI XP）：5 条条目（故障 1~7 全覆盖）+ 多源对照 + 双品牌歧义检索用例
- [x] 切割型潜水排污泵：连成 WQX 4 条条目（4 类故障表全覆盖，18 条原因）+ 型号核对 + 系列检索用例
- [x] 补 L2 期刊维修案例（`type: case`，现共 131 篇，题录+摘录原句；含三水大塘带式压滤机 `sandashuitang-belt-filter-2013`）
- [x] 降噪/振动现象补公开维修案例（袁保国 2023，跨品牌旁证）
- [x] 非泵类设备试点：格栅机（南京兰江泵业回转式格栅清污机，4 条条目 / 10 条原因，厂商技术文章摘录，验证未知设备定位 → 新大类 → 子类 → 条目整条路径）
- [x] 潜水排污泵补强（格兰富 SL1 / SLV）：8 条条目 / 26 条原因（第 10 节 10.1–10.8 全覆盖）
- [x] 潜水排污泵补强（KSB Amarex N）：5 条条目 / 34 条原因（表 27 的 A–E 五类故障全覆盖，无 ATEX，DN 50–100）
- [x] 潜水排污泵补强（Xylem Flygt 3102）：英文 IOM 手册 90016001_2.0 第 7 章摘录 + 项目中文翻译，5 条条目 / 23 条原因；无中文官方 IOM，来源性质已在手册摘录中标注
- [x] 潜水排污泵补强（Xylem Flygt 3127 / 3085）：英文 IOM 90016101_2.0 / 898548_10.0 第 7 章摘录 + 项目中文翻译，各 5 条条目 / 23 条原因
- [x] 鼓风设备首本手册（山东华东风机 HDSR 系列三叶罗茨鼓风机）：使用说明书第九章故障表，10 条条目 / 42 条原因（风机侧 + 电机侧全表覆盖）
- [x] 切割型潜水排污泵补强（Xylem Flygt 3153）：德文 IOM 895519_13.0 第 7 章摘录 + 项目中文翻译，5 条条目 / 23 条原因（3153.350/.390 为 Hard-Iron™ Chopper）
- [x] 潜水排污泵补强（Xylem Flygt 3202）：英文 IOM 894445_22.0 第 7 章 7.1–7.5，5 条条目 / 23 条原因；覆盖 16 个型号，N/F 共用故障表，3202.350/.390 为 Hard-Iron™ Chopper 切割型、当前未单列切割条目
- [x] 潜水排污泵补强（Xylem Flygt 3301）：西班牙文 IOM 90049605_1.0 第 7 章 7.2–7.6，5 条条目 / 23 条原因；IOM 型号表列 10 个型号（均为 N 液压），技术规格 883456_6.0 另列 .860/.870，差异见 docs 第 7E 节；冷却介质为冷却液非油
- [x] 潜水排污泵补强（Xylem Flygt 3312）：俄文共用 IOM 887315_5.0 第 7 章 7.1–7.5，5 条条目 / 23 条原因；手册覆盖 N3231/N3306/N3312/N3356/N3400 五个 N 液压型号，本 line 只收 N3312；与 C3312（C 系列通道叶轮泵）同名不同系列；§5.3 绝缘译句与 §6.4/§6.5 矛盾，条目按 §6.4/§6.5 并保留说明；无 N3312 独立材质表
- [x] 潜水排污泵补强（Xylem Flygt 3315）：西班牙文 IOM 899123_26.0 第 7 章 7.1 电气 + 7.2–7.6，5 条条目 / 23 条原因；§3.1 列 6 个 N 液压型号（3315.090/.095/.180/.185/.660/.670），.090/.095/.670 防爆；低压系列、叶轮三叶片、密封腔冷却液 55/9.5 L、暖液型 ≤70 °C 且必须带冷却套；与 C3315 区分；绝缘 >5 MΩ（1000 V DC）
- [x] 潜水排污泵补强（Xylem Flygt 3356）：与 3312 同一俄文共用 IOM 887315_5.0 第 7 章 7.1–7.5，本 line 只收 N3356，5 条条目 / 23 条原因；仅 ≤1 kV 驱动（605/615、665/675、705/715/735/745/765/775、706/716/736/746/766/776），无 8xx/9xx 与中压；安装型式按技术规格 884362_8.0 与产品页只列 P/T/Z；冷却/密封润滑按驱动分水+油或水乙二醇，水乙二醇有套 71/87/100 L、无套 5.2 L，油 5.5/5.2 L；CLS 仅标准驱动 605/665、705/735/765；§5.3 绝缘译句与 §6.4 矛盾，按 §6.4（≤1 kV >5 MΩ，500/1000 V DC）
- [x] 潜水排污泵补强（Xylem Flygt 3400）：同一俄文共用 IOM 887315_5.0 第 7 章 7.1–7.5，本 line 只收 N3400，5 条条目 / 23 条原因；驱动含 7xx/8xx 低压（≤1 kV 705/715、735/745、765/775、706/716、736/746、766/776、805/815、835/845、865/875、806/816、836/846、866/876）与 1.2–6.6 kV 中压（862/872、882/892、863/873、883/893）；安装型式按技术规格 884362_8.0 与产品页为 P/T/Z；冷却/密封润滑按驱动分水+油或水乙二醇，油有套 5.5/11 L、无套 11.5 L，水乙二醇有套 76/92/105 L 或 122/143/164/195 L、无套 11.5 L；CLS 仅标准驱动 705/735/765、805/835/865、862/882；温度监测含低压 140 °C 与中压 155 °C/145 °C 两套；§5.3 绝缘译句与 §6.4/§6.5 矛盾，按 §6.4（≤1 kV >5 MΩ，500/1000 V DC）与 §6.5（1.2–6.6 kV 25 °C 最低 5 MΩ/kV）
- [x] 潜水排污泵补强（Xylem Flygt 3531）：N3531 单型号俄文 IOM 885392_3.0（124 页，2016-01，xylrus.com 托管），第 7 章 7.1–7.5 共 5 个现象 / 23 条原因；安装型式仅 P/T/Z；驱动含 7xx/8xx/9xx 低压（≤1 kV 705/715、735/745、765/775、706/716、736/746、766/776、805/815、835/845、865/875、885/895、905/915、935/945、965/975）与 1.2–6.6 kV 中压（862/872、882/892、950/960、985/995、988/998），无 6xx（615/675 已排除）；7X6 水乙二醇有套 77/93/106 L、无套 8.4 L，7X5/8X5/9X5 密封用油、油量有套 5.5/11/9 L、无套 8.4/8.4/9 L，7X6 不做密封冲洗；CLS 仅标准驱动；与 C3531 同名不同系列，按 N 液压/500 mm 区分；TS 884318_6.0 的驱动/启动次数与 2016 IOM 有版本差，catalog note 已注明
- [x] 潜水排污泵补强（Xylem Flygt 3306）：俄文共用 IOM 887315_5.0 第 7 章 7.1–7.5，本 line 只收 N3306，5 条条目 / 23 条原因；仅 ≤1 kV 的 6xx/7xx 驱动（605/665、705/735/765、706/736/766；防爆 615/675、715/745/775、716/746/776，其中 716/746/776 仅 T3），无 8xx/9xx 与中压；安装型式 P/S/T/Z 四型；材质来自 TS（叶轮仅铸铁、Hard-Iron™，无双相不锈钢；Hard-Iron 为可选不是强制）；6X5/7X5 密封用油有套 5.5 L、无套 5.2 L，7X6 水乙二醇有套 71/87/100 L、无套 5.2 L；CLS 仅 605/665、705/735/765；仅 ≤1 kV 140 °C 温度监测，中压条款不适用；18 个普通潜污泵 active 系列已齐，Flygt N 系列已收 14 个型号
- [x] 潜水排污泵补强（Xylem Flygt 3231）：俄文共用 IOM 887315_5.0 第 7 章 7.1–7.5，本 line 只收 N3231，5 条条目 / 23 条原因；仅 ≤1 kV 的 6xx/7xx 驱动（605/665、705/735/765、706/736/766；防爆 615/675、715/745/775、716/746/776，其中 716/746/776 仅 T3），无 8xx/9xx 与中压；安装型式 P/S/T/Z 四型（TS 884362_8.0 四列全 X，IOM §4.5 S 型正文）；材质来自 TS（叶轮铸铁/双相不锈钢/Hard-Iron™，双相叶轮配铸铁插入环）；6X5/7X5 密封用油有套 5.5 L、无套 5.2 L，7X6 水乙二醇有套 71/87/100 L、无套 5.2 L；CLS 仅 605/665、705/735/765；仅 ≤1 kV 140 °C 温度监测，中压 155/145 °C 与 §6.5 不适用；与 C3231（C 系列）同名不同系列
- [ ] Flygt N 系列其他未单列型号：`flygt-n` 保留 planned 占位；3102 / 3127 / 3085 / 3069 / 3171 / 3202 / 3301 / 3231 / 3306 / 3312 / 3315 / 3356 / 3400 / 3531 均已收入，3153 在切割型下
- [x] 其他品牌潜污泵（南方泵业）：WQ / WQF / WQ(JY) / WQ-QG 已收（`cnp-wq`）；ABS XFP PE1–PE3、EBARA DKEU / DKEXU 已收
- [x] 其他品牌潜污泵（上海连成 WQ(II)）：小型潜水排污泵（非切割型，32–150 mm、0.75–7.5 kW 26 型号）已收（`liancheng-wq2`）；与同品牌 WQX 切割型（`liancheng-wqx`）区分
- [ ] 其他品牌潜污泵（凯泉、蓝深）与更多切割型：凯泉官方 PDF 实为型谱/备件样本、蓝深官网只有产品简介页，暂无可溯源全文手册
- [x] 格兰富 SE / SL 9–30 kW 整套：Grundfos 官方中文《SE and SL, 9-30 kW 安装和操作说明书》98142266 / ECM 1463063 / 09.2026（PDF 44 页，第 9 章 p27–28 故障排除 6 组 31 条），6 条条目 / 31 条原因（无明显原因无法启动或自行停机 1 / 无法启动或停机且保护断路器跳闸 8 / 达不到额定流量 10 / 启动即停 3 / 振动噪音过大 8 / 电机液体液位过低 1）；50/60 Hz、DIN、Generation A，SE 带冷却套管、SL 不带，S-tube / SuperVortex 非切割叶轮；仅立式潜水自动耦合 + 立式/卧式干式（必须带冷却套管）；pH 6–14（波动 4–14）、密度 1000 kg/m³ 与粘度 1 cSt 为基准、液体 0–40 ℃、20 次/h、20 m、IP68、H 级 180 ℃；标准 3 只双金属热敏开关 150 ℃，PTC 选配；电机液体 SML3，SE 12.5/13.8 L、SL 4.1/5.1 L；Ex 与非 Ex 均有，证书 FM14ATEX0002X / IECEx FMG 14.0003X / SGS26UKEX0014X，证书只覆盖 II 2G Ex db IIB T4/T3 Gb、不含概念 h（h 为制造商声明，未获 FM 认可）；与旧 SL1 / SLV 1.1–11 kW 不同手册不同功率段，别名不带裸 SL1/SLV；C 区零案例（31 个 cause_key 均无可溯源案例，无案例文件）；active 系列 32 个、174 条条目、811 条原因，案例 74 篇、被引用 52 篇、引用 198 次，109/174 条目、163/811 原因有案例旁证、65 条零案例；`eval.py` 1449 项全过
- [x] 新增 KSB Amarex KRT 潜污泵 5 条条目 / 40 条原因（KSB 原版俄文 IOM 材料号 01228612，26.06.2013，88 页，InterPumps 托管；第 8 章表 30 单一矩阵表 A–E 五现象列 × 23 行原因 8-r1–8-r23，按列拆分 A 泵不输送液体 10 / B 流量过低 9 / C 电流/功率消耗过大 7 / D 扬程过低 6 / E 运行不平稳有噪声 8）；DN 40–300、2/4/6/8 极、50 Hz；叶轮 F/E/K/D/S，S 型切割叶轮仅 40-250/G 可选，非全系切割型，归普通潜水排污泵，暂不单列切割条目；仅 K/S 固定湿式 + P 移动湿式（K 可长期电机露出液面，P/S 须浸没、短时可露出），无干装与冷却夹套；pH/含固率/颗粒直径/粘度/60 Hz/材质牌号与电机热保护动作温度手册未给，不推算；仅可选轴承 Pt100 110 °C 报警/130 °C 停机；普通电压 ±10%、防爆 ±5%，启动次数 ≤7.5 kW 30 次/h、>7.5 kW 10 次/h，绝缘 ≥1 MΩ，未浸没 ≤60 s；新增 1 篇 KSB 官网厂商案例 `ksb-pukekohe-krt-2025`（Amarex KRT K 200-400/1554UNG-D 长纤维堵塞，挂 overcurrent/noise 的 8-r7 作型号级旁证），其余 cause_key 零结果；同时修复 Wilo S04 models 中 `/功率` 被拆成通用检索词的隐患；active 系列 33 个、179 条条目、851 条原因，案例 75 篇、被引用 53 篇、引用 200 次，111/179 条目、165/851 原因有案例旁证、68 条零案例；`eval.py` 1515 项全过
- [x] 切割型潜水排污泵补强（EBARA DL W/C）：EBARA Pumps Europe 官方 IOM《DL-DLW-C-DML-DMLV-DS-DVS instruction manual》Cod. 442170135 Rev. D - 02.2018（PDF 144 页多语言，英文官方译文；第 12 章故障表 PDF 第 12 页英文 / 第 6 页意文 6 组 43 条，cause_key 12-r1–12-r43，全家族共用表、43 行均适用 DL W/C，其中 12-r1/12-r10 仅限带浮球开关型号；无切刀/切割头专属行，不借行）；65DLW/C、80DLW/C、100DLW/C、100DLB W/C 等，1.5–45 kW，具体型号/功率/电压/频率按铭牌；切割结构来自官方产品页/样本（开式单流道 cutter 叶轮 + 半开式防堵叶轮），IOM 无材质/阻抗表；pH 5–9、液体 0–40 ℃（without float）、游离氯 ≤10 mg/l、氯离子 ≤200 mg/l、最大浸没 7 m；禁止变频器驱动；启动次数 ≤7.5 kW 10 次/h、>7.5 kW 6 次/h；过热保护 ≤7.5 kW Motor protection、>7.5 kW Heat probe（第 11 章 overload protection 术语不一致，无 PTC/双金属型式与动作温度），热保护型号冷却后可能无预告自动重启；预检 <20 MΩ 应检查、运行 ≤1 MΩ 立即断电（测试电压未写）；无泄漏/油中含水传感器；油品 ISO VG32 或 CAS 8042-47-5（不得混用），油量 1.5 kW 920 ml、2.2–3.7 kW 1380 ml、5.5–7.5 kW 2500 ml、11 kW 3500 ml、15–22 kW 6200 ml（30/37–45 kW 行带 150/200DL 等括号，不作 W/C 专属）；仅立式安装（无干装/卧式步骤），手动型无内置浮球；IOM 无 ATEX/IECEx/Ex 标识；绝缘等级/IP/极数/额定电压均 See Nameplate（产品页 F 级、IP68、4 极、3~380–415 V ±10% 另注来源）；材质仅产品页/样本给泵体/叶轮铸铁、轴 AISI 403（EN 1.4006）、叶轮侧 SiC/SiC/NBR、电机侧 碳/陶瓷/NBR，切割副材质未给；与 ebara-dkeu-dkexu、ebara-drs（未收录）及同手册 DL/DML/DMLV/DS/DVS 不互套；C 区零案例（43 个 cause_key 均无可溯源案例，无案例文件）；active 系列 35 个、191 条条目、932 条原因，案例 75 篇、被引用 53 篇、引用 200 次，111/191 条目、165/932 原因有案例旁证、80 条零案例；`eval.py` 1654 项全过（248 + 203 + 1203）
- [x] 切割型潜水排污泵补强（Wilo-Rexa MINI3-S）：WILO SE 官方中文《Wilo-Rexa MINI3-S 安装及操作说明》6092615 Ed.03/2025-06（PDF 16 页，第 11 章 p10–11 故障表 3 组 13 条；官方 URL 路径 wilo680011，实际下载为 6092615 Ed.03/2025-06，预读旧版 680011 Ed.02/2024-04 未取得全文、不逐版对照），3 条条目 / 13 条原因（水泵不启动或者短时间后关闭 4 / 水泵运转但不输水 5 / 水泵运转输出量降低 4）；完全潜水式切碎机潜水泵，1.4 进水口切碎机（旋转和固定叶片）、2.1“具有双重剪切效应的径向切刀”、2.3“S 切刀”，手册未写“双级”；只收 DN 32、DN 40、PN 10 的 Rexa MINI3-S，三种结构 1~ 带电容箱和插头 ...M...P、1~ 带电容箱和浮子开关和插头 ...M...A、3~ 带裸露电缆端部 ...T...O，具体型号/功率/电压/频率/流量/扬程按铭牌（电压代码 23 未给数值）；5.2.1 图 2/附件清单 DN 40/50 为悬挂装置/附件规格，泵体仍 DN 32/40 PN 10；介质 3–40 ℃、短时 3 分钟栏“−”、最大潜水 7 m、60 次/h、IP68、F 级；浸水 S1、未浸入 S3 10%（1 min/9 min），2.1 另写适用于间歇运行模式；未给 pH/密度/含固率/颗粒与纤维尺寸/重量/电缆长度/电压功率段/电容值/绝缘电阻值；仅垂直固定湿式、垂直移动湿式，无干装/卧式；3.1 允许含有粪便的污水（EN 12050-1），3.2 禁止“原污水”、海水、易燃易爆等，禁止干转；30 mA RCD、最大 16 A 保险丝；1~ 插头 CEE 7/7（不防水）+ 自切换式过热保护（冷却后自动重启），3~/不带插头型需外部热敏继电器/电机保护开关（温度补偿、差分触发、重启锁定）且 3~ 为双金属 1 回路温度限制（阈值由传感器给定、无动作温度值，3~ 是否自动重启手册未明确）；禁止变频器/软启动控制器；无 PTC、无湿度/泄漏电极、无密封室监控；密封室油 220 ml、换油 720 h 或每年 1 次、1500 h 客服检查；材质为灰口铸铁水力壳体/叶轮、硬化刀片钢切刀、不锈钢电机外壳，无牌号/硬度；非防爆（不得用于潜在爆炸环境），无 ATEX/IECEx/Ex；11-r4 仅 -A 带浮子型号，11-r2/11-r7 排除方法涉及浮子开关；C 区零案例（13 个 cause_key 均无可溯源案例，无案例文件）；active 系列 36 个、194 条条目、945 条原因，案例 75 篇、被引用 53 篇、引用 200 次，111/194 条目、165/945 原因有案例旁证、83 条零案例；`eval.py` 1692 项全过（260 + 213 + 1219）
- [x] 切割型潜水排污泵补强（Wilo-Rexa PRO-S03）：WILO SE 官方中文 IOM 6092606 Ed.02/2026-05（PDF 36 页，第 10 章 p26–27 故障表 6 组 38 条），6 条条目 / 38 条原因（水泵不启动 3 / 启动后很快触发电机保护 7 / 运行无流量 5 / 启动但达不到工况点 11 / 运行不安静噪声大 8 / 密封室监控设备报告故障或关闭水泵 4）；DN 32/40 径向切刀完全潜水式切碎机潜水泵，手册未写“双级”，按原文只写切碎机/双重剪切径向切刀；仅立式固定湿式与立式便携湿式，无干装/卧式；介质 3–40 ℃（短时 60 ℃/3 min）、IP68、F 级可选 H（与 S04 的 H 不同，以铭牌为准）、最大潜水 20 m、最大开关频率 60 次/h；绝缘/监测与 S04 不同：1~ 与 3~ 标配双金属 1 回路温度限制、2 回路温度调节为选配，动作温度未给；另有电机舱泄漏电极与密封室外部铅芯湿度电极（均 30 kOhm）；油量按 P2 900/1500 ml（非 S04 的 1800 ml）；IECEx/ATEX II 类 2 类 1/2 区、FM Class I Div 1、CSA-Ex 否；无 pH/密度/含固率/颗粒直径/逐型号性能表与完整 Ex 字符串；C 区零案例（38 个 cause_key 均无可溯源案例，无案例文件）；active 系列 34 个、185 条条目、889 条原因，案例 75 篇、被引用 53 篇、引用 200 次，111/185 条目、165/889 原因有案例旁证、74 条零案例；`eval.py` 1581 项全过（236 + 191 + 1154）
- [x] 切割型潜水排污泵补强（Wilo-Rexa PRO-S04）：WILO SE 官方中文 IOM 6094311 Ed.02/2026-05（PDF 32 页，第 10 章 p24–25 故障表 6 组 38 条），6 条条目 / 38 条原因（水泵不启动 3 / 启动后很快触发电机保护 7 / 运行无流量 5 / 启动但达不到工况点 11 / 运行不安静噪声大 8 / 密封室监控设备报告故障或关闭水泵 4）；DN 40/50 径向切刀双级切碎机潜水泵，按结构归切割型子类；仅立式固定/便携湿式，无干装/卧装；介质 3–40 ℃（短时 60 ℃/3 min）、IP68、H 级（旧版/产品页写 F 级，以铭牌为准）、最大潜水 20 m、最大启动 15 次/h；油室 1800 ml（Marcol 52/82、Finavestan A 80 B）；双金属双温度回路（低温自动/高温手动）+ 选配 PTC，动作温度未给；外部铅芯湿度电极 30 kOhm；IECEx/ATEX II 类 2 类 1/2 区、FM Class I Div 1、CSA-Ex 否；无 pH/密度/含固率与逐型号性能表；C 区零案例（38 个 cause_key 均无可溯源案例，无案例文件）；active 系列 31 个、168 条条目、780 条原因，案例 74 篇、被引用 52 篇、引用 198 次，109/168 条目、163/780 原因有案例旁证、59 条零案例；`eval.py` 1390 项全过
- [x] 新增上海连成 WQ(II) 小型潜水排污泵 4 条条目 / 18 条原因（上海连成（集团）有限公司《WQ(II)系列小型潜水排污泵》产品样本/使用说明书，2018 年第一版第一次印刷，样本 p12 故障原因及排除方法 4 组 18 条：流量不足或不出水 5 / 不能起动 5 / 定子烧坏 5 / 电流过大 3；32–150 mm、0.75–7.5 kW 共 26 个型号；非切割型，与 WQX 不同系列不得互套；380 V/50 Hz、介质 ≤40 ℃、≤1200 kg/m³、pH 5–9、F 级 155 ℃、IPX8、介质直接冷却、两道单端面机械密封、油室 N10 机械油、仅湿井自动耦合/硬管/软管、无防爆认证、无材质表；热控开关 2018 主源中文写常闭 125 ℃、2023 重印版写 115 ℃且两版英文误写 N.O.，条目不写动作值；500 V 兆欧表绝缘 ≥2 MΩ）；C 区零案例（18 个 cause_key 均无可溯源案例，未创建案例文件，2023 重印版/第三方转载/同品牌非 WQ(II) 样本仅边界）；active 系列 30 个、162 条条目、742 条原因，案例 74 篇、被引用 52 篇、引用 198 次，109/162 条目、163/742 原因有案例旁证；`eval.py` 1326 项全过
- [x] 新增南方泵业 WQ / WQF / WQ(JY) / WQ-QG 潜污泵 5 条条目 / 25 条原因（杭州南泵流体机械有限公司产品综合样本/使用说明书，编号 20250810，样本 p44 常见故障及解决方法 5 组 25 条：泵不出水或流量不足 8 / 不能启动 6 / 吐出压力波动大 3 / 电流过大 5 / 轴承发热 3；覆盖 WQ 50–500 mm、0.75–315 kW 123 行 + 40 口径补充 4 型号、WQF 不锈钢型 50–150 mm 33 行、WQ(JY) 搅匀型可选配置、WQ-QG 切割型 50–100 mm 21 行（带刀盘，暂留本 line）；380 V/50 Hz、介质 ≤40 ℃、≤1050 kg/m³、pH 4–10、IP68、F 级、油室 5# 白油、PTC 105 ℃ / 漏水探头 / 浮子开关均选配，仅湿井 Z/Y/R；样本未见防爆认证、无绝缘电阻阈值与启动次数；2026 版 cnppump 样本仅交叉核对；WQ-QG 材质 2025 主源叶轮 3Cr13 与 2026 版 HT200/刀片硬质合金不一致，已注明版本）；C 区零案例（25 个 cause_key 均无可溯源案例，未创建 CNP 案例文件，仅产品页/中标公告/样本 FAQ 等边界记录）；active 系列 29 个、158 条条目、724 条原因，案例 74 篇、被引用 52 篇、引用 198 次，109/158 条目、163/724 原因有案例旁证；`eval.py` 1291 项全过
- [x] 罗茨鼓风机扩品牌（百事德 BKW 型）：使用说明书第七章故障表，5 条条目 / 26 条原因（第三方文档站托管 PDF 全文，来源性质已标注）
- [x] 罗茨鼓风机扩品牌（章丘锦工 JGR 系列）：厂家官网 16 页正式 PDF 第九章故障表，10 条条目 / 42 条原因（含鼓风机侧 + 电机侧全表与“*排气压力突然上升”脚注子表）
- [x] 罗茨鼓风机扩品牌（山东章丘丰源 FSR 系列）：28 页正式 PDF 第八章故障表，9 条条目 / 32 条原因（第三方环保公司网站托管，来源性质已标注）
- [x] 补罗茨鼓风机 L2 维修案例 2 篇（虞明 2012 叶轮损坏/齿轮断齿；陈林琼 2018 轴承损坏频谱分析），挂 `blower-jingong-noise` 的对应原因作旁证
- [x] 再补 L2 案例 6 篇：罗茨风机 4 篇（康宁 2016 出口管线堵塞→轴承温度高/电流高；梁多兰 2009 转子磨损/间隙增大/两转子撞击；唐建 2011 密封失效→齿轮箱漏气带油；徐家俭 2001 甩油盘松动→轴承缺油→断轴）+ 潜污泵 2 篇（黄冈 2025 叶轮堵塞+轴承破损→电流高/流量降；咸宁 2020 叶轮异物堵塞/卡死→流量减少/不转），分别挂到丰源、锦工、百事德、KSB、连成对应原因作跨品牌旁证
- [x] 补污水处理厂/污水站罗茨风机 L2 案例 5 篇（锦工 JGR-125 过载改造、汉川污水站、靠谱精工污水站、中天嘉源污水厂、太原城南污水厂预防性维保），均标注厂商/维修企业/官方维保来源性质，挂到锦工、丰源对应原因作旁证，不新增原因、不把案例数值当型号阈值
- [x] 再补 WWTP 罗茨风机案例 3 篇：`li-lin-wwtp-2026`（惠州沥林八厂 2#，轴承磨损+长期超负荷→转子偏移→叶轮摩擦，挂丰源 `bearing-gear` c2 与 `impact` c5）；`xi-feng-hang-2026`（喜丰航污水厂 BKW8016+S32 三叶/墙板磨损→性能下降，型号级采购记录，未挂原因）；`xauat-grb125-2024`（西安建大草堂污水厂 GRB-125 更换双齿轮/主动叶轮/轴承/220# 齿轮油，型号级采购记录，未挂原因）
- [x] 补百事德 BK5006 型号级 WWTP 记录 2 篇：`zxhn-bk5006-2026`（孝南项目 6 厂区 8 台百事德 BK5006 委外维修，无故障描述，未挂原因）；`bo-tuo-bang-bk5006-2020`（污托邦论坛帖，铭牌照片 BK5006，故障灯亮最终为接触器线松发热，属电气控制回路边界，未挂风机本体原因）
- [x] 再补 L2 案例 5 篇（Flygt 南京机封/电机腔进水；格兰富 SL1/SLV 提升泵站堵塞；江苏水利回转式清污机主链条脱槽；华东风机 125 口径污水厂过载；百事德风机轴承损坏），并把 6 篇既有跨品牌案例补挂到 Flygt、格兰富、兰江、DESMI、KSB、连成、锦工未覆盖条目；零案例条目由 64 条降至 46 条，案例引用由 38 次增至 60 次
- [x] 再补 L2 案例 13 篇（格栅链条脱轨/卸渣不净/轴承异响、Flygt 不启动/低流量、格兰富堵塞→跳闸/高功耗/噪音、罗茨风机抱死/反转等），并把一批既有跨品牌案例补挂到 Flygt、格兰富、DESMI、兰江、HDSR、BKW、JGR、FSR 的零案例原因；案例文件 43 篇、引用 115 次，零案例条目由 46 条降至 16 条，有案例原因由 53 条增至 99 条
- [x] 再补 L2 案例 7 篇（Bestech 油脂堵塞液位计、通辽泵站止回阀故障、宜宾清源止回阀回水、安庆污泥泵夹气、安全网定排泵高温过热、石家庄纤维缠绕叶轮、锦工安全阀设定过低），覆盖 Flygt 四系列快速循环/不停机 8 条、格兰富不出水/热跳闸 2 条、DESMI 跳停 1 条、丰源 FSR 安全阀 1 条；案例文件 50 篇、引用 131 次，零案例条目由 16 条降至 4 条，有案例原因由 99 条增至 115 条
- [x] 再补 L2 案例 2 篇（华东风机未开阀启动后电机烧坏、福世蓝水泥厂罗茨风机齿轮箱结合面渗漏），覆盖 HDSR `not-turn`、丰源 FSR `oil-leak`；案例文件 52 篇、引用 133 次，零案例条目由 4 条降至 3 条，有案例原因由 115 条增至 117 条
- [x] 新增 KSB Amarex N S 32-160 切割型 5 条条目 / 33 条原因（手册 2563.86/06-ZH-CHS 表 22，19 行；与 Amarex N 2563.81 分开，无泄漏监控行）；active 系列 15 个、89 条条目、405 条原因，案例引用 138 次；修 `resolve.py` / `lookup.py` 同品牌长短型号包含关系优先更具体系列，`eval.py` 671 项全过
- [x] 新增 Xylem Flygt 3069 潜污泵 5 条条目 / 23 条原因（英文 IOM 885842_25.0 第 7 章 7.2–7.6，覆盖 3069.060/.0701/.0901/.160/.170/.180/.1901/.760/.7701/.8901，D/F/M/N 液压）；active 系列 16 个、94 条条目、428 条原因，案例引用 146 次；`eval.py` 709 项全过
- [x] 新增 Xylem Flygt 3171 潜污泵 5 条条目 / 23 条原因（西班牙文手册 90049305_1.0 第 7 章 7.2–7.6，覆盖 3171.091/.095/.181/.185/.350/.360/.390/.660/.670/.800/.810/.820/.830/.840/.860 共 15 个型号，N / F Abono / F Desmenuzador 液压）；新增 2 篇 L2 记录（`xylem-swan-river-3171-2015`、`cqswjt-wulong-np3171-2025`）并把 8 条既有跨品牌案例补挂 3171；active 系列 17 个、99 条条目、451 条原因，案例 54 篇、被引用 49 篇、引用 155 次；`eval.py` 755 项全过
- [x] 新增 Xylem Flygt 3202 潜污泵 5 条条目 / 23 条原因（英文 IOM 894445_22.0 第 7 章 7.1–7.5，覆盖 3202.090/.095/.180/.185/.350/.390/.660/.670/.800/.810/.820/.830/.840/.850/.860/.870 共 16 个型号，N/F 共用故障表；3202.350/.390 为 Hard-Iron™ Chopper 切割型，当前未单列切割条目）；新增 1 篇 L2 边界记录（`xylem-northumbrian-n3202`，Xylem 官方案例、无故障描述、未挂原因）并把 20 条既有跨品牌案例补挂 3202；active 系列 18 个、104 条条目、474 条原因，案例 55 篇、被引用 49 篇、引用 175 次，101/104 条目、149/474 原因有案例旁证；`eval.py` 801 项全过
- [x] 新增 Xylem Flygt 3301 潜污泵 5 条条目 / 23 条原因（西班牙文 IOM 90049605_1.0 第 7 章 7.2–7.6，覆盖 3301.090/.095/.180/.185/.660/.670/.800/.810/.820/.830 共 10 个型号，均为 N 液压；技术规格 883456_6.0 另列 .860/.870，未在本 IOM 型号表内）；新增 2 篇 L2 边界记录（`xylem-bromstensstaden-3301`、`santacruz-puerto-deseado-3301-2025`，均无故障描述、未挂原因）并把 20 条既有跨品牌案例补挂 3301；active 系列 19 个、109 条条目、497 条原因，案例 57 篇、被引用 49 篇、引用 195 次，106/109 条目、160/497 原因有案例旁证；`eval.py` 847 项全过
- [x] 新增 Xylem Flygt 3312 潜污泵 5 条条目 / 23 条原因（俄文共用 IOM 887315_5.0 第 7 章 7.1–7.5，覆盖 N3231/N3306/N3312/N3356/N3400 五个 N 液压型号，本 line 仅收 N3312；与 C3312 区分）；新增 2 篇型号级边界记录（`xylem-onondaga-n3312-2018`、`xylem-columbia-n3312-2021`，均无 N3312 故障描述、未挂原因），23 个原因均零案例、沿用 L1 手册；active 系列 20 个、114 条条目、520 条原因，案例 59 篇、被引用 49 篇、引用 195 次，106/114 条目、160/520 原因有案例旁证；`eval.py` 893 项全过
- [x] 新增 Xylem Flygt 3315 潜污泵 5 条条目 / 23 条原因（西班牙文 IOM 899123_26.0 第 7 章 7.1 电气 + 7.2–7.6，覆盖 3315.090/.095/.180/.185/.660/.670 共 6 个 N 液压型号，.090/.095/.670 防爆）；新增 2 篇案例记录（`santacruz-caleta-olivia-3315-2025` 挂 trip c5 作供水工况型号级旁证；`xylem-rome-vatican-3315-2024` 无故障、不挂原因）；active 系列 21 个、119 条条目、543 条原因，案例 61 篇、被引用 50 篇、引用 196 次，107/119 条目、161/543 原因有案例旁证；`eval.py` 939 项全过
- [x] 新增 Xylem Flygt 3356 潜污泵 5 条条目 / 23 条原因（俄文共用 IOM 887315_5.0 第 7 章 7.1–7.5，本 line 只收 N3356；仅 ≤1 kV 驱动，安装型式 P/T/Z）；新增 1 篇案例 `bluesprings-wwtp-3356-2024`（污水处理厂拆检发现蜗壳耐磨板/叶轮磨损，挂 low-flow c6 作磨损事实型号级旁证；下密封失效不新增原因），其余 22 个 cause_key 零结果；active 系列 22 个、124 条条目、566 条原因，案例 62 篇、被引用 51 篇、引用 197 次，108/124 条目、162/566 原因有案例旁证；`eval.py` 985 项全过
- [x] 新增 Xylem Flygt 3400 潜污泵 5 条条目 / 23 条原因（俄文共用 IOM 887315_5.0 第 7 章 7.1–7.5，本 line 只收 N3400；驱动含 7xx/8xx 低压与 1.2–6.6 kV 中压，安装型式 P/T/Z）；新增 5 篇案例：`rde-korolev-3400-805-2021`（3400/805 性能降至 60–70%，空化+磨粒磨损，挂 low-flow c6 作型号级磨损旁证）、`rde-3400-835-2024`、`rde-mineralnye-vody-3400-2023`、`rde-stavropol-3400-monitoring`、`xylem-scottish-water-3400-2025`（均为无故障现象或仅监控问题的边界记录，未挂原因），其余 22 个 cause_key 零结果；active 系列 23 个、129 条条目、589 条原因，案例 67 篇、被引用 52 篇、引用 198 次，109/129 条目、163/589 原因有案例旁证；`eval.py` 1031 项全过
- [x] 新增 Xylem Flygt 3531 潜污泵 5 条条目 / 23 条原因（N3531 单型号俄文 IOM 885392_3.0 第 7 章 7.1–7.5；仅 P/T/Z，驱动含 7xx/8xx/9xx 低压与 1.2–6.6 kV 中压，无 6xx）；新增 4 篇边界记录（`rde-gatchina-3531-865-overhaul-2024`、`rde-3531-835-overhaul-2024`、`rde-veshnyaki-vladychino-nz3531-project`、`xylem-los-angeles-3531-bypass-2020`，均为大修/部署/控制边界，未挂原因），23 个 cause_key 均零结果；active 系列 24 个、134 条条目、612 条原因，案例 71 篇、被引用 52 篇、引用 198 次，109/134 条目、163/612 原因有案例旁证；`eval.py` 1077 项全过
- [x] 新增 EBARA DKEU / DKEXU 潜污泵 5 条条目 / 29 条原因（EBARA Pumps Americas 英文 IOM rev. A0106-02，28 页，§7 Troubleshooting 5 个故障组：Pump fails to start 5 / Pump fails to function despite motor operation 6 / Insufficient capacity 9 / Excessive current 3 / Vibration and/or noise 6；覆盖 50–250 口径、1.5–45 kW（2–60 hp）47 个型号行（含 DKEB(X)U 变体），DKEU 非 FM/FMc、DKEXU 为 FM/FMc（据官方 QDC Data）；IOM 无 ATEX 证书号、无材质表、无性能曲线；仅湿井池底直立或 QDC 导杆安装；冷却液 50/50 丙二醇/水 9.5–40 L，1.5–3.7 kW 标准油冷 1.1–1.4 L；北美 208/230/460/575 V 且未明写 50/60 Hz，不套 380 V/50 Hz；热探测器 9700K 06-215（P1–P2、NC），漏水探测器 LS11R-1A / OLV-5（P3–P4、NC）；绝缘 DC 500 V 最低 1 MΩ）；C 区零案例（29 个 cause_key 均无公开可溯源案例，仅官方 Brochure、MSW Mag 2023 新品简讯等边界记录，无案例文件）；active 系列 28 个、153 条条目、699 条原因，案例 74 篇、被引用 52 篇、引用 198 次，109/153 条目、163/699 原因有案例旁证；`eval.py` 1247 项全过
- [x] 新增 Sulzer ABS XFP PE1–PE3 潜污泵 4 条条目 / 12 条原因（Sulzer 官网英文 Original Instructions 6005675en 07 01.2026 第 15 章 Table 16，4 个故障组：Pump does not run 5 / Pump switching on/off intermittently 1 / Low head or flow 3 / Excessive noise or vibration 3；只收 PE1–PE3，含 Chopper 型号 100E-CP、150G-CP；安装型式湿井立式/移动式/干装卧式/干装立式，XFP-CP 仅湿井；ATEX 标配 Ex II 2G Ex h db IIB T4 Gb；温度监测未给双金属动作温度，不套 Flygt 140 °C）；新增 2 篇厂商零堵塞部署边界记录（`sulzer-kaimai-xfp100e-2013`、`sulzer-winslow-xfp100g-xfp150e-2014`，均不挂原因），12 个 cause_key 均零结果；active 系列 27 个、148 条条目、670 条原因，案例 74 篇、被引用 52 篇、引用 198 次，109/148 条目、163/670 原因有案例旁证；`eval.py` 1199 项全过
- [x] 新增 Xylem Flygt 3306 潜污泵 5 条条目 / 23 条原因（俄文共用 IOM 887315_5.0 第 7 章 7.1–7.5，本 line 只收 N3306；仅 ≤1 kV 的 6xx/7xx 驱动，安装型式 P/S/T/Z，叶轮仅铸铁/Hard-Iron™）；新增 1 篇边界记录（`xylem-columbus-oars-np3306-715-2017`，OARS 深隧砂泵部署，不挂原因），23 个 cause_key 均零结果；active 系列 26 个、144 条条目、658 条原因，案例 72 篇、被引用 52 篇、引用 198 次，109/144 条目、163/658 原因有案例旁证；`eval.py` 1169 项全过
- [x] 新增 Xylem Flygt 3231 潜污泵 5 条条目 / 23 条原因（俄文共用 IOM 887315_5.0 第 7 章 7.1–7.5，本 line 只收 N3231；仅 ≤1 kV 的 6xx/7xx 驱动，安装型式 P/S/T/Z，双相叶轮配铸铁插入环）；C 岗报告的 3 篇边界记录（Ashland 招标、Xylem 北卡租赁、Hydrounit 多莫杰多沃项目）未落盘到 `references/cases/`，未计入；23 个 cause_key 均零结果；active 系列 25 个、139 条条目、635 条原因，案例 71 篇、被引用 52 篇、引用 198 次，109/139 条目、163/635 原因有案例旁证；`eval.py` 1123 项全过
- [x] 补 L2 案例 1 篇（益阳紫龙郡泵站潜水泵电流异常：格栅杂物堵塞 + 叶轮缠绕塑料袋/油污结块）并把 13 篇既有跨品牌/跨型号案例按机理补挂到 74 条零案例条目（Flygt 3231/3306/3312/3315/3356/3400/3531、ABS XFP PE1–PE3、EBARA DKEU/DKEXU、EBARA DL W/C、南方泵业 WQ、上海连成 WQ(II)、Wilo-Rexa MINI3-S、Wilo-Rexa PRO-S03/S04、KSB Amarex KRT、格兰富 SE/SL 9–30 kW）；案例文件 76 篇、被引用 54 篇、引用 444 次，185/194 条目、287/945 原因有案例旁证，零案例条目 83→9 条
- [x] 补 R2 同品牌/同系列案例检索批次：新增 5 篇未挂载案例文件（Xylem Flygt 3231、3306/3312、3312/775 边界记录 3 篇；KSB Amarex KRT 本钢会议论文故障案例 1 篇，建议挂 low-flow c4、low-head c2；KSB Amarex KRT 葡语官方问答断轴边界记录 1 篇），案例文件 81 篇、被引用 54 篇、引用 444 次不变，待主审统一挂载
- [x] 补 R3 案例检索批次（R3-A Flygt/KSB/格兰富 41 条待补、R3-B Wilo/EBARA/ABS XFP/南方泵业/上海连成/罗茨风机 42 条待补）：新增 1 篇边界记录 `sulzer-xfp-downtime-contrablock-2025`（Sulzer 官方 XFP 堵塞/ContraBlock Evo 改造，未写 PE 机座，不挂载）；两批均未找到同品牌同系列/型号合格故障案例，维持零结果结项；案例文件 82 篇、被引用 54 篇、引用 444 次、185/194 条目与 287/945 原因有案例旁证、9 条纯零案例不变
- [x] 补 R4 案例检索批次（R4-A 9 条纯零案例 + Flygt N 32 条；R4-B KSB/格兰富/Wilo/EBARA/ABS/南方泵业/上海连成 42 条）：新增 1 篇边界记录 `jingong-jgr-oil-leak-2021`（锦工官网机械密封技术文章自述，未写具体型号/项目/拆检，不挂载）；两批均未找到同品牌同系列/型号合格故障案例，83 条待补维持零结果；案例文件 83 篇（水泵 52 篇、罗茨风机 25 篇、格栅 6 篇）、被引用 54 篇、引用 444 次、185/194 条目与 287/945 原因有案例旁证、9 条纯零案例不变
- [x] 主审挂载既有 KSB 本钢会议论文 `ksb-bengang-krtk150-2005` 至 KSB Amarex KRT `low-flow` c4 与 `low-head` c2（仅旁证内部零件腐蚀/磨损，不给流量/扬程阈值，不确认现象列）；案例文件 83 篇、被引用 55 篇、引用 446 次、289/945 原因与 185/194 条目有案例旁证、未挂载 28 篇、9 条纯零案例不变；83 条同品牌同系列待补口径不变（该 2 条原本按待挂载合格线索排除在 R3/R4 待补清单外）
- [x] 新增计量泵/加药泵首条 active 系列 **ProMinent Sigma/2 Basic S2Ba**（2019 英文 BA SI 088 01/19 EN，96 页，第 13 章 Troubleshooting p61–63）：6 条条目 / 10 条原因（不上量 2、达不到高压力 3、背板漏液 2、溢流阀大量泄漏 1、隔膜破裂传感器触发 1、驱动电机很热 1；13-r11“All other faults / Call ProMinent Service”不单独建条目，由各条目 other 兜底）；C 区零案例（10 条原因均无公开可溯源案例，无案例文件；产品页、备件页、应用宣传等仅边界记录）；active 系列 36→37、条目 194→200、原因 945→955、零案例条目 9→15；`validate.py` 200/200、`eval.py` 1854/1854 全过
- [x] 新增叠螺脱水机首条 active 系列 **浙江立丰环保 MDS410 系列**（《叠螺式脱水机 MDS410 系列使用说明书》，33 页中文；第三方 B2B 谷瀑托管、无文档号/版本号；p25 故障表 10 个异常部位组 40 条原因 trouble-r1–trouble-r40，拆为 24 条条目 / 40 条原因；p25 原表原因栏为“-”的 r37–r40 照录为未列具体原因，不补造；p5/p20 转向冲突、p20 示例 30 vs 120 kg-DS/h、r9“叶轮”、r29“液位调节关”均照录并注明；背压板间隙只规定不得低于 4mm、未给上限；材质牌号/电机功率电流/绝缘防爆/含水率目标/进料加药限值/滤液阈值/轴承润滑/急停与故障代码表未给，不推算；C 区零案例，无案例文件）；active 类型 5→6（screw-press 转 active）、active 系列 37→38、条目 200→224、原因 955→995、零案例条目 15→39；`validate.py` 224/224、`eval.py` 1985/1985 全过
- [x] 新增潜水搅拌器/推流器首条 active 系列 **Sulzer ABS RW 400 / RW 650 [NG]**（官方英文 Original Instructions 6006546-03 (07.2023)，42 页；只收 RW 400/650，排除共用手册的 RCP 400/500；§7.2.1 为 7 条可能原因 + 统一处置，取 RW 相关 6 条 r1/r2/r3/r4/r5（仅装 flow ring 时）/r7 建 1 条条目，r6 RCP 排除；无故障代码/齿轮箱，段末过载/DI/温度触发不另编原因；同型号 Crispijana 案例不属 7.2.1 原因、不挂载）；submersible-mixer 转 active，active 类型 6→7、active 系列 38→39；`validate.py`、`eval.py` 全过
- [x] 新增螺杆泵首条 active 系列 **NETZSCH NEMO NM BY**（英文 Operating and Maintenance Instructions，60 页，第三方 E.W. Process 托管；泵规格 NM 015–125，不含 NS/BP/SA/BT/MY；第8章 11 现象列 × 30 行原因矩阵，90 个 X 逐格还原，拆 11 条条目 / 90 条原因记录，30 行全覆盖；8-r11 未在 P11 勾选照录、8-r26 page 7.4 疑点照录；30 行原因暂无合格案例，Leesburg 品牌级边界不挂载）；screw-pump 转 active，active 类型 7→8、active 系列 39→40；条目 224→236、原因 995→1091、零案例条目 39→51；`validate.py` 236/236、`eval.py` 2148/2148 全过
- [x] 立丰 MDS410 第 1 批案例补给：新增 3 篇跨品牌 L2 案例文件（`luzhou-luth-screw-press-2024`、`miao-ping-2023`、`shanghai-waterworks-screw-wear-2025`）；主审仅采纳 `miao-ping-2023` 挂 `trouble-r23`（备注注明现象为含水率持续偏高而非波动幅度、多因素不套数值），其余两篇不挂载、留 C3 边界；立丰 40 个 cause_key 中 5 个有跨品牌 L2 旁证（r2/r4/r23/r25/r28），20 条条目 / 35 条原因仍零案例。案例文件 90 篇、已引用 58 篇、未挂载 32 篇，案例覆盖 190/236 条目、295/1091 原因、452 次引用，全库零案例条目 46 条；`validate.py` 236/236、`eval.py` 2148/2148 全过。
- [x] 收尾复核 4 个新系列（ProMinent Sigma/2 Basic S2Ba、立丰 MDS410、Sulzer ABS RW 400/650 [NG]、NETZSCH NEMO NM BY）：Prominent 维持 2019 英文主源、13-r11 不单独建条目（2022 英文全文未取得；2022 中文 16130 同时写 163 l/h 与 41.0 gph 冲突，待厂家确认）；立丰补 2017 样本只核对型号覆盖（样本非完整说明书）并新增跨品牌叠螺机案例 `meishan-sc303-screw-press-2016`（后挂 r2/r4/r25/r28 L2 旁证）；ABS RW 补官方 2025 TDS/2024 样本核对材质与限值并新增同品牌旧型号案例 `sulzer-jiangxinzhou-rw6553-propeller-break-2006`（后挂 r4 L2 旁证）；NETZSCH 取得第三方 VNPUMPS360 托管的 NM045–NM125 B.1 并逐行对照，主源仍为 60 页 E.W. Process 版、B.1 只作差异提示（8-r20 新增 P11 等不采纳），NM038BY B.1 未取得；随后挂载 2 篇收尾案例（立丰 r2/r4/r25/r28、ABS RW r4，均按 L2 旁证并注明不套数值），案例文件 87 篇、已引用 55→57 篇、未挂载 32→30 篇，案例覆盖 185→189 条条目、289→294 条原因，引用 446→451 次，零案例 51→47 条
- [x] 立丰 MDS410 第 3 批（机械/本体类 10 条 / 14 原因）换渠道检索：水协/期刊/水务政府/厂商/会议专业书/GitHub 均无新增合格案例；复用既有 `meishan-sc303-screw-press-2016` 补挂 `motor-overheat` 的 `trouble-r5`（过载→电机烧毁 L2 旁证，不套电流数值），其余 13 条维持零结果；立丰 40 个 cause_key 中 6 个有旁证（r2/r4/r5/r23/r25/r28），19 条条目 / 34 条原因仍零案例；案例文件 90 篇、已引用 58 篇、覆盖 191/236 条目、296/1091 原因、453 次引用，全库零案例条目 45 条；`validate.py` 236/236、`eval.py` 2148/2148 全过。
- [x] 全库零案例增补第 1–2 次（2026-12-26）：C 岗分两批新增 12 篇案例文件（第 1 次非 NETZSCH 4 篇；第 2 次 NETZSCH NEMO NM BY 范围 8 篇）；主审逐篇核实来源与四要素后采纳 9 篇挂载（`jinyang-wwtp-diaphragm-2026`→ProMinent 13-r9、`yangzi-petrochemical-830-bearing-2017`→南方泵业 WQ 44-r25、`shanghai-xinghuo-sludge-valve`→ABS XFP 15-r9、`tongxiang-shenhe-screw-pump-wear-2021`/`anqing-erchang-screw-pump-wear-2025`→NETZSCH 8-r16/r18、`fotang-wwtp-sludge-pump-dry-run-2020`/`wusong-wwtp-screw-pump-1998`→8-r15、`terneuzen-wwtp-pcp-backpressure`/`qiantang-wwtp-screw-pump-pressure-2011`→8-r3，且 `anqing` 同时挂 low-flow 8-r16/r18），3 篇（`tangshan-runtao-blower-bearing-2025`、`weicun-waterworks-screw-pump-seal-2024`、`shenyang-beibu-pcm-screw-pump-2008`）因缺电机手盘/动环配对环/明确堵转或异物入泵证据只作边界不挂载；复用既有案例补挂 `huadong-motor-burn-2019`→HDSR motor-not-turn c4、`shanghai-waterworks-screw-wear-2025`→立丰 r24、`meishan-sc303-screw-press-2016`→立丰 r3；`luzhou` r22、`meishan` r6 仅弱旁证不挂。全库：案例文件 102 篇（已引用 68、未挂载 34）、覆盖 200/236 条目、310/1091 原因、472 次引用、零案例条目 36 条；立丰 8/40 个原因有旁证（18 条目/32 原因零案例）、NETZSCH 8/90 个原因记录有旁证（覆盖 4 行原因、82 条零原因记录）；`validate.py` 236/236、`eval.py` 2148/2148 全过。
- [x] 全库零案例增补第 3–4 次（2026-12-26）：第 3 次（非 NETZSCH 剩余）与第 4 次（NETZSCH 剩余）新增 5 篇案例；主审核验原文后采纳 4 篇挂载：`lanzhou-petrochemical-carbonate-pump-2020`→ProMinent 13-r1/r2（13-r3 因 2009 年事故明确排除阀故障不挂）、`puyang-wwtp-flygt-cycling-2014`→ABS XFP `cycling` c1（飞力 CP3306-610 跨品牌弱旁证）、`xiangyang-mawangmiao-pump-screw-2024`→立丰 `fastener-looseness` c1（trouble-r38，水厂排污泵跨设备弱旁证）、`scotts-valley-wwtp-screw-pump-ragging-2025`→NETZSCH `stuck` c1（8-r4，未写品牌/型号的跨品牌弱旁证）；`anqing-no2-waterworks-dosing-2022` 未写电机发热，不挂 13-r10，仅作边界记录。全库：案例文件 107 篇（已引用 72、未挂载 35）、覆盖 204/236 条目、315/1091 原因、477 次引用、零案例条目 32 条；立丰 9/40 个原因有旁证（17 条目/31 原因零案例）、ProMinent 3/10 个原因有旁证（4 条目/7 原因零案例）、ABS XFP 6/12 个原因有旁证、NETZSCH 9/90 个原因记录有旁证（覆盖 5 行原因、81 条零原因记录）；`validate.py` 236/236、`eval.py` 2148/2148 全过；同步修正 README/SKILL/catalog 中此前批次遗留的过期零案例描述。
- [x] 全库零案例增补第 5 次（2026-12-26，EBARA DL W/C 4 个部分挂载条目 / 31 条零原因）：C 岗新增 4 篇案例；主审核验原文后采纳 3 篇挂载：`huang-gang-xinqiaojie-2026`→`pump-ebara-dlwc-no-start` c14（12-r14，设备内部轴承破损→无法启动，原文未明确“电机轴承”，作跨品牌弱旁证）、`taiyuan-fendong-impeller-2026`→`pump-ebara-dlwc-low-flow` c12（12-r32，内回流泵叶轮磨损→流量大幅下降，原文只写磨损未写断裂/损坏，作跨泵型、跨品牌弱旁证）、`taishan-crf-pump-overload-2023`→`pump-ebara-dlwc-overcurrent` c6（12-r38，核电站 CRF 潜水泵工作扬程低、实际流量 220 m³/h＞设计 100 m³/h→电流 68 A＞额定 55 A，不套数值）；`luzhou-erdaoxi-pump-2024` 仅写电控故障显示+叶轮损坏、未写流量不足/下降，不挂 `12-r32`，保留为未引用边界文件。全库：案例文件 111 篇（已引用 75、未挂载 36）、覆盖 204/236 条目、318/1091 原因、480 次引用、零案例条目 32 条；EBARA DL W/C 43 个 cause_key 中 10 个有跨品牌旁证（33 条暂无，`short-stop`/`vibration-noise` 整条零案例）；`validate.py` 236/236、`eval.py` 2148/2148 全过。
- [x] 全库零案例增补第 6 次（2026-12-26，KSB Amarex KRT 5 个部分挂载条目 / 31 条零原因）：C 岗 0 新增案例文件，主审采纳 5 条既有案例复用建议：`terneuzen-wwtp-pcp-backpressure`→`pump-ksb-amarex-krt-low-flow` c1（8-r1，螺杆泵高背压，跨泵型弱旁证）、`anqing-sludge-pump-2022`→`pump-ksb-amarex-krt-low-flow` c6/c9（8-r10 夹气；8-r18 仅“液位偏低”弱旁证）、`puyang-wwtp-flygt-cycling-2014`→`pump-ksb-amarex-krt-overcurrent` c1（8-r3，飞力 CP3306-610 过载）、`huang-gang-2025`→`pump-ksb-amarex-krt-overcurrent` c7（8-r16，原文未写滚动轴承）；不挂 8-r19、噪声 8-r16 或过电流 8-r15。KRT 40 个 cause_key 中 14 个有跨品牌/弱旁证、26 个暂无；全库：案例文件 111 篇（已引用 75、未挂载 36）、覆盖 204/236 条目、323/1091 原因、485 次引用、零案例条目 32 条；`validate.py` 236/236、`eval.py` 2148/2148 全过。
- [x] 全库零案例增补第 7 次（2026-12-26，KSB Amarex KRT 5 个部分挂载条目 / 26 条零原因）：C 岗复核保护类疑点后新增 1 篇 `process-paifang-pump-overheat-2024`（PROCESS《流程工业》2024 年第 03 期，石海燕《闭式循环冷却潜污泵和变频调速控制在排涝泵站的联合运用》，某城市污水处理公司排涝泵站普通隔套冷却潜污泵 185 kW、2300 m³/h、20 m，进水池容积过小/水位下降快/半干式运行/冷却不良且浮球频繁启停→持续运行后超温报警自动停机；温度信号线阻值逐渐恢复接近冷态，一段时间后可重新起动；全部原文摘录逐字核对）；主审采纳挂载到 `pump-ksb-amarex-krt-no-liquid` c6（8-r19，绕组温度过高→温度传感器动作→冷却后可重启），明确为跨品牌弱旁证：原文匿名未写泵品牌型号、非 KRT、非防爆 PTC（不挂 8-r20）、无电机泄漏电极/轴承 Pt100 动作（不挂 8-r21/8-r23）、同时含断流/半干式运行，不是满水工况、不套用 185 kW 等数值或改造方案；其余 25 条维持零原因；既有 `huang-gang-xinqiaojie-2026` 确认已挂 EBARA DL W/C 12-r14，KRT 仅作边界不重复挂。全库：案例文件 112 篇（已引用 76、未挂载 36）、覆盖 204/236 条目、324/1091 原因、486 次引用、零案例条目 32 条；KRT 40 个 cause_key 中 15 个有旁证、25 个暂无；`validate.py` 236/236、`eval.py` 2148/2148 全过。
- [x] 全库零案例增补第 8 次（2026-12-26，ProMinent Sigma/2 Basic S2Ba 剩余 4 条 / 7 原因）：C 岗新增 1 篇 `anqing-no3-waterworks-pac-2025`（安庆水务三水厂 4 号 PAC 加药泵设定 300 L/h、实际 100 L/h，原文称因 6 号泵泵膜破损渗漏；6 号泵更换内膜、4 号泵清沙并临时加风扇降温后恢复）；主审接受为 `13-r7`（隔膜泄漏）的跨品牌弱旁证，明确原文未写“背板漏液”或漏液部位、未写品牌型号、4 号/6 号编号及因果照录不推断、不套用流量数值；其余 13-r6/r3/r4/r5/r10/r8 仍零案例（ProMinent 10 个 cause_key 中 4 个有旁证、6 个暂无）。
- [x] 全库零案例增补第 9 次（2026-12-26，EBARA DL W/C 剩余 2 条 / 5 原因）：C 岗新增 1 篇 `greifswald-wwtp-pipeline-vibration-2025`（Water Online 2025-12-10，德国 Greifswald 污水公司主泵站 5 台底座式泵，排出管压力脉动激发管路振动，QuietHydro 主动阻尼后压力波降低 >90%）；主审接受为 `12-r43`（排出管共振）的跨设备弱旁证，明确非 EBARA DL W/C、未写品牌型号、原文未用 resonance/共振 词、采用主动阻尼而非 Adjust the pipe，不套用参数；12-r16/r17/r41/r42 仍零案例，DL W/C 43 个 cause_key 中 11 个有旁证、32 个暂无。
- [x] 第 8–9 次整理后全库：案例文件 114 篇（已引用 78、未挂载 36）、覆盖 206/236 条目、326/1091 原因、488 次引用、765 条原因暂无任何案例、整条零案例 30 条 / 82 条原因；`validate.py` 236/236、`eval.py` 2148/2148 全过。
- [x] 全库零案例增补第 10 次（2026-12-26，立丰 MDS410 剩余 20 个条目 / 31 条零原因）：C 岗 0 新增案例；`luzhou-luth-screw-press-2024` 仅作 `trouble-r22` 弱复用候选，主审不采纳（原文只写“背压板松动”2/12 次，未写固定螺丝松动、间隙不当或拧紧/调整间隙处置，且主症状为泥饼含水率偏高）；`trouble-r37/r39/r40` 原表原因栏为“-”，保持零/边界、不编造；31 条原因全部维持零，未改 YAML/案例/catalog/测试。立丰 MDS410 维持 9/40 个 cause_key 有旁证（r2/r3/r4/r5/r23/r24/r25/r28/r38），17 条条目 / 25 条原因整条零案例（全系列 31 条零原因，其中 6 条在部分挂载条目内）；全库数据口径不变：114 篇案例（已引用 78、未挂载 36）、206/236 条目、326/1091 原因、488 次引用、765 条原因暂无案例、整条零案例 30 条 / 82 条原因；`validate.py` 236/236、`eval.py` 2148/2148 全过。
- [x] 全库零案例增补第 11 次（2026-12-26，NETZSCH NEMO NM BY 剩余 11 条 / 81 原因）：C 岗 0 新增、81 条零/边界；主审复核 C3 两个未决候选后裁决：① 新建并采纳 `chemical-plant-nm063by-mech-seal-2020`（《设备管理与维修》2020 年第 19 期（上）58–59，某化工厂水汽车间污水预处理装置耐驰 NM063BY01L06V 污泥螺杆泵；厂名匿名、作者单位兰州石化维达公司不作事故厂名；同系列具体型号级 L2 案例），挂 `shaft-seal-leak` c6（8-r29 机械密封/静环失效）与 c7（8-r30 弹性体失弹/变硬/碳化）；② 既有 `weicun-waterworks-screw-pump-seal-2024` 按跨品牌低—中置信弱旁证挂 c6（8-r29，原文“机械密封拉松失去作用”，未写动环/配对环端面失效），不计型号级覆盖；不挂 8-r19 等其他原因行，不套用 20 次/20 d 等个案数值。`shaft-seal-leak` 余 5 条零（8-r8/r22/r26/r27/r28）；NETZSCH 11 个条目 / 90 条原因中 11 条有案例、覆盖 7 条原因行（8-r3/r4/r15/r16/r18/r29/r30），剩余 23 条原因行 / 79 条记录零；全库：案例文件 115 篇（已引用 80、未挂载 35）、覆盖 207/236 条目、328/1091 原因、491 次引用、763 条原因暂无任何案例、整条零案例 29 条 / 75 条原因；`validate.py` 236/236、`eval.py` 2148/2148 全过。
- [x] 新增罗茨鼓风机扩系列（百事德 BK 型三叶罗茨鼓风机）：《BK型罗茨风机使用说明书2011》（百事德机械（江苏）有限公司；第三方文档站人人文库 17 页全文副本、非官网直链），第七章 p9 故障表 5 个现象 / 26 条原因（7-r1–7-r26），建 `blower-bk-not-turn/noise/overheat/oil-leak/low-flow` 5 条；与同品牌 `baishide-bkw` 分 line、不互套；主源用“泄压阀”、220 号重负荷工业齿轮油，2016/2023 转载本改“安全阀”、ISO460，不拼版；C 区零案例（26 个 cause_key 均无公开可溯源案例，莒县 BK5003 采购公告与果园桥 BE150/BE200 论文仅作边界、不挂载）；`baishide-bk` 由 planned 转 active，active 系列 40→41、planned 系列 2→1，条目 236→241、原因 1091→1117，案例文件 115 篇（已引用 80、未挂载 35）不变，207/241 条目与 328/1117 原因有案例旁证、491 次引用、789 条原因暂无案例、整条零案例 34 条 / 101 原因；新增 tests cases c378–c383（6）、identify i260–i265（6）、triage_paths t1408–t1440（33）；`validate.py` 241/241、`eval.py` 2193/2193、`unknown_diagnose.py --check` 21/21 全过。
- [x] 新增带式压滤机首个系列（广州龙粤环保 渣（泥）带式（辊式）脱水机 / 带式压滤机，内容扩充 13）：第三方平台机电之家 img.jdzj.com 托管完整 16 页中文说明书（非官网直链），第 10 章 p8–9“十、常见故障及排除”10 个物理行、无印刷行号，按 10-r1–10-r10 每行建 1 条条目 / 1 个 cause（不拆格内并列项），建 `belt-filter-longyue-control-no-power/air-pressure-unadjustable/auto-stop/cloth-deviation/roller-stuck/cake-wet/side-mud-leak/filtrate-solids/cloth-not-clean/poor-flocculation` 10 条；封面型号空白、第 5 页仅示例 DYJ2000P1、带宽 500–3000 mm 分档，具体型号按铭牌/合同；PAM 浓度/使用期限/搅拌速度、压力单位小写 mpa 等内部冲突照录不合并，不推算材质/电机/含水率目标/噪声振动阈值；新增案例 `sandashuitang-belt-filter-2013`（三水大塘污水处理有限公司某厂三网带式压滤机，未写品牌/型号，非龙粤），主审按跨品牌弱旁证挂 10-r4（3 条 quote）、10-r7（2 条 quote）、10-r9（1 条 quote），不挂 10-r10，不套其张力/带速/透气量/絮凝剂数值，不计型号级覆盖；`belt-filter` 由 planned 转 active，新增 line `longyue-belt-filter`，active 系列 41→42、planned 系列维持 1，active 子类 8→9；条目 241→251、原因 1117→1127，案例文件 115→116 篇（已引用 80→81、未挂载 35），210/251 条目与 331/1127 原因有案例旁证、497 次引用、796 条原因暂无案例、整条零案例 41 条 / 108 原因（龙粤 7 条 / 7 原因零案例）；tests 新增 cases c384–c393（10）、identify i266–i272（7）、triage_paths t1441–t1460（20）；`validate.py` 251/251、`eval.py` 2230/2230、`unknown_diagnose.py --check` 21/21 全过。
- [x] 新增转鼓格栅首个系列（江苏如克环保 转鼓式格栅除污机，内容扩充 14）：江苏如克环保设备有限公司《转鼓式格栅操作维护说明》（环保在线技术文章网页，2023-08-10，非正式 PDF、无文档号/版本号；原文未列具体型号，同厂 RZGS 产品页只作背景，具体型号按铭牌/订货确认），第 5 节故障表 8 个故障情况组、22 条原因（5-1-r1–5-1-r22），建 `screen-ruke-motor-no-start/motor-reverse/fuse-trip/motor-overload/reducer-fault/spiral-blockage/bushing-loose/bushing-wear` 8 条；`drum-screen` 由 planned 转 active，新增 line `ruke-drum-screen`，active 系列 42→43、planned 系列维持 1，active 子类 9→10；条目 251→259、原因 1127→1149，案例文件 116 篇不变（已引用 81、未挂载 35），210/259 条目与 331/1149 原因有案例旁证、497 次引用、818 条原因暂无案例、整条零案例 41→49 条（江苏如克 8 条 / 22 原因零案例）；tests 新增 cases c394–c401（8）、identify i273–i280（8）、triage_paths t1461–t1539（79）；`validate.py` 259/259、`eval.py` 2325/2325、`unknown_diagnose.py --check` 21/21 全过。
- [x] 新增板框压滤机首个系列（佛山金凯地 厢式/板框式压滤机，内容扩充 15）：金凯地官网托管 PDF《压滤机使用说明书》（19 页 PDF/印刷页 1–38，无文档号/版本号；品牌采用封面“佛山市金凯地过滤设备有限公司”，保留官网“金凯地环保工程”别名；型号编码 X 厢式、B 板框，含隔膜压榨/程控/滤板材质尺寸，无完整型号表/性能表，具体按铭牌/合同/随机资料），印刷页 11 故障表 10 个物理行（11-r1–11-r10）建 10 条条目、拆 36 条原因记录：压力不足 6、保压不足 4、滤板之间漏料 4、滤板破裂 5、滤板向上抬起 2、滤液浑浊 4、液压系统有噪声 3、主梁弯曲 2、过滤效果差 3、拉板脱钩 3；3 篇跨品牌同结构弱旁证（宿迁二水厂 2015、宿迁一水厂 2016、水富云天化 2025）只挂 11-r1 油缸密封圈磨损、11-r2 活塞密封圈磨损两个 cause（共 5 次引用），不新增原因、不套数值、不计型号级覆盖；`plate-filter` 由 planned 转 active，新增 line `plate-filter-jinkaidi`，active 系列 43→44、planned 维持 1、active 子类 10→11；条目 259→269、原因 1149→1185，案例文件 116 篇不变（已引用 81→84、未挂载 35→32），212/269 条目与 333/1185 原因有案例旁证（502 次引用）、852 条原因暂无案例、整条零案例 49→57 条（金凯地 8 条 / 34 原因）；tests 新增 cases c402–c411（10）、identify i281–i288（8）、triage_paths t1540–t1641（102）；`validate.py` 269/269、`eval.py` 2445/2445、`unknown_diagnose.py --check` 21/21 全过。
- [x] 新增离心脱水机首个系列（成都智楷分离 卧螺离心机，内容扩充 17）：智楷分离官网在线《卧螺离心机操作指南》（网页资料、不是正式 PDF、无文档号/版本号/发布日期，仅以 op.html 为主源、不拼安装/维护页；未列具体型号/型号表/性能表，具体按铭牌/合同/随机资料；官网产品页 LW/LWS 仅背景），故障表 25 个物理行 F-r1–F-r25 覆盖 12 个故障现象，按 1 行 1 条目、原因格内 1)2)3) 并列项拆独立 cause，建 12 条 / 92 原因：无法起动 8、振动过大 10、有异常噪音 12、主轴承温度过高（超过70℃）4、差速器温度过高（超过75℃）7、差转速波动大 4、运行中停车 11、不排料 7、排料中含水量高 10、清液中含固量高 10、负荷大但不排料 3、主电机电流大过热 6；3 篇跨品牌弱旁证（卢沟桥 2006、绍兴 2014、绍兴二期 2020）只挂振动 4 个、异响 1 个、主轴承温度 2 个 cause（8 次引用），不新增原因、不套数值、不计型号级覆盖；`decanter` 由 planned 转 active，新增 line `decanter-zhikai`，active 系列 44→45、planned 维持 1、active 子类 11→12；条目 269→281、原因 1185→1277，案例文件 119→122 篇（已引用 87、未挂载 35），215/281 条目与 340/1277 原因有案例旁证（510 次引用）、937 条原因暂无案例、整条零案例 57→66 条（智楷 9 条 / 85 原因）；tests 新增 cases c412–c423（12）、identify i289–i295（7）、triage_paths t1642–t1800（159）；`validate.py` 281/281、`eval.py` 2623/2623、`unknown_diagnose.py --check` 21/21 全过。
- [x] 新增刮泥机首个系列（唐山天兴科技 CG7D-6000 中心传动刮泥机，内容扩充 18）：人人文库第三方文档站在线全文副本《使用说明书 CG7D-6000 中心传动刮泥机》（8 页 DOC、非厂家官网 PDF；网页预览第 1–5 页，第 6–8 页仅网页“文档描述”有连续文字且为附图/落款；无文档号/版本号/发布日期，网页上传时间 2020-12-02 不作版本；封面/落款“唐山天兴科技有限公司”可读；line id 采用 `tianxing-cg7d`，不用暂定 `scraper-main`）。只收中心传动悬挂式 CG7D-6000 单一型号（沉淀池直径 7 m、池边深度 6000 mm、电机功率 0.55 kW、周边线速度约 2 m/min、顺时针），不覆盖周边传动、其他池径/型号、吸泥机、浓缩机、链板式/行车式刮泥机。第 6 章“故障分析与排除”唯一三列表 3 个物理行、无印刷行号，按 6-r1–6-r3 每行建 1 条条目 / 1 个 cause（3 条条目 / 3 原因）：启动，电机不运转—线路故障—检修线路；电机启动，减速机声音过大—减速机缺少润滑—加润滑油；设备运行不稳，有松动—紧固件松，联接不紧—加固紧固件；原文无其他/联系厂家兜底行。手册无独立安全章节（未写过力矩、急停、挂牌上锁、护栏、有限空间、防坠），条目安全门只引 CJJ 60-2011 3.1.6 作项目通用提示；原文未给材质牌号、IP/绝缘/防爆、介质温度/pH/氯离子、振动/温度/电流/轴承间隙限值，不推算；`钢刮板与池底面距离为180` 原文无单位，不作 180 mm 阈值；FR2 写“油泵电机”但结构与参数未列油泵，不认定所有 CG7D-6000 均配油泵。C 区零案例：3 个 cause_key 均无符合口径公开可溯源案例，型号级 0 条。目录 `scraper` 转 active；tests 新增 cases c424–c427（4）、identify i296–i298（3）、triage_paths t1801–t1809（9）。全库：46 个 active 系列 + 1 个 planned（`flygt-n`）、13 个 active 子类；故障条目 284 条、原因 1280 条；案例文件 122 篇（已引用 87、未挂载 35），215/284 条目、340/1280 原因有至少 1 条案例旁证，510 次引用，940 条原因暂无案例，整条零案例 69 条（新增天兴 3 条 / 3 原因）。自检：`validate.py` 284/284、`eval.py` 2639/2639（427+298+1809+28+77）、`unknown_diagnose.py --check` 21/21、`--check-paths` 2259 条路径通过。
- [x] 补智楷卧螺离心机剩余零案例（第 19 次）：新增 `zhuyingchun-andritz-d5lx-2022`（《设备管理与维修》2022 年第 14 期 125–127 页，安德里茨 D5LX 进料端轴承过热变色、滚珠磨损，唯一型号但厂名未具名，挂主轴承温度 c3、运行中停车 c1）与 `ningxia-sinopec-centrifuge-liner-2023`（中国电石工业协会官网 2023-03-20 会员单位供稿，宁夏能化污水装置离心脱水机四氟衬板被螺旋推送器卷起变形、无法继续运行，仅弱挂运行中停车 c5）；复用卢沟桥 2006 挂运行中停车 c2、清液含固 c3，绍兴 2014 挂无法起动 c4，绍兴 2020 挂运行中停车 c4/c8、振动 c2；`wuyang-surface-waterworks-centrifuge-blockage-2025` 因未明确卧螺结构及转鼓排料口堵塞，仅列边界未挂。智楷全系列 5 篇有效案例共 17 次引用，覆盖 6/12 条目、16/92 原因，76 条原因仍零案例（6 条条目整条零案例）。全库：故障条目 284 条、原因 1280 条；案例文件 125→128 篇（已引用 90→92、未挂载 35→36），220/284 条目、359/1280 原因有至少 1 条案例旁证（529 次引用），921 条原因暂无案例，整条零案例 67→64 条 / 216→187 原因。自检：`validate.py --series decanter-zhikai` 12/12 + 目录通过；全量 `validate.py` 284/284、`eval.py` 2639/2639、`unknown_diagnose.py --check` 21/21、`--check-paths` 2259 条路径通过。
- [x] 补金凯地压滤机剩余零案例（第 20 次）：新增 `kelamayi-petrochemical-filter-press-2012`（《石油和化工设备》2012 年第 3 期 63–65 页，克拉玛依石化Ⅱ套白土装置板框压滤机，挂压力不足 11-r1 c1/c2/c3/c6、保压不足 11-r2 c3/c4）、`tianzhuang-coal-prep-filter-press-2013`（《选煤技术》2013 年第 41 卷第 4 期 38–42 页，田庄选煤厂 X10MZGFK300/1500-UB 快开式精煤压滤机，挂滤板破裂 11-r4 c1/c3/c4）、`matou-coal-prep-filtrate-2020`（《煤矿机电》2020 年第 41 卷第 5 期 107–110 页，马头洗选厂尾煤压滤机，挂滤液浑浊 11-r6 c1 低强度弱旁证）；3 篇均跨品牌/跨行业、不计型号级覆盖、不套数值。金凯地全系列 18 篇案例共 53 次引用，覆盖 10/10 条目、33/36 原因，3 条原因仍零案例（液压系统有噪声 c3、主梁弯曲 c1、拉板脱钩 c2；无整条零案例条目）。全库：故障条目 284 条、原因 1280 条；案例文件 122→125 篇（已引用 87→90、未挂载 35），217/284 条目、350/1280 原因有至少 1 条案例旁证（520 次引用），930 条原因暂无案例，整条零案例 69→67 条。自检：`validate.py` 284/284、`eval.py` 2639/2639、`unknown_diagnose.py --check` 21/21、`--check-paths` 2259 条路径通过。
- [x] 补如克转鼓格栅剩余零案例（第 21 次）：新增 3 篇跨品牌弱旁证：`lv-wei-shaftless-screw-idle-wear-2007`（吕伟，深圳市水务集团有限公司，《中国设备工程》2007 年第 3 期 44–45 页；某污水厂四台细格栅+单台无轴螺旋输送器联动空转→衬板及螺旋磨损，改 PLC 定时后正常；挂衬套磨损 5-1-r22）、`northumbrian-seaham-drum-screen-overload-2019`（Water Projects Online 2019，英国 Seaham 污水厂两台转鼓格栅，上游雨水格栅改造后栅渣负荷超原设计→磨损加快、频繁堵塞故障；挂衬套磨损 5-1-r21 低强度弱旁证，原文未写磨损部位为衬套）、`gumi-dogae-drum-screen-gear-wear-2026`（韩国 다경뉴스 2026-12-09，구미도시공사/도개하수처리장 污水用 drum screen，长期运行转鼓堵塞+进水夹杂物负荷→驱动部偏心、齿轮磨损；挂减速机故障 5-1-r13）。3 篇均跨品牌/跨结构、不计型号级、不套数值；如克全系列 3 篇案例共 3 次引用，覆盖 2/8 条目、3/22 原因，其余 6 条条目 / 19 原因零案例；同品牌/同型号案例 0 条；C3 记录 8 类渠道与边界（七格三期、洋里、崔永利、石家庄高新区、恒隆水务、索雷、Brent & Warburton 等）。全库：故障条目 284 条、原因 1280 条；案例文件 128→131 篇（已引用 92→95、未挂载 36），222/284 条目、362/1280 原因有至少 1 条案例旁证（532 次引用），918 条原因暂无案例，整条零案例 64→62 条。自检：`validate.py` 284/284、`eval.py` 2639/2639、`unknown_diagnose.py --check` 21/21、`--check-paths` 2259 条路径通过。
- [x] 补金凯地压滤机剩余零案例（第 23 次）：新增 12 篇跨品牌/跨行业弱旁证：`benxi-cold-rolling-filter-press-2013`、`baode-coal-prep-andritz-filter-press-2016`、`tongliao-jinmei-filter-cloth-2020`、`tianhong-coking-plate-leak-2008`、`jiulishan-coal-prep-plate-break-2006`、`chengzhuang-coal-prep-beam-bend-2003`、`daqing-acrylic-filter-press-hydraulic-2006`、`hebei-chengde-filter-press-cloth-2025`、`zhongtai-coking-quick-open-filter-press-2018`、`xinjiang-huatai-filter-press-2012`、`xinjiang-huatai-filter-press-fault-analysis`（题录年卷期未标明，仅作低置信弱旁证）、`hefei-zhuzhuanjing-wwtp-filter-press-2021`；全部为跨品牌/非型号级、不新增原因、不套案例数值。金凯地全系列 18 篇案例共 53 次引用，覆盖 10/10 条目、33/36 原因，剩余 3 条零原因（液压系统有噪声 11-r7 c3、主梁弯曲 11-r8 c1、拉板脱钩 11-r10 c2），无整条零案例条目。全库：故障条目 284 条、原因 1280 条；`references/cases/*.md` 143 篇（已引用 107、未挂载 36），228/284 条目、383/1280 原因有至少 1 条案例旁证，570 次引用，897 条原因暂无案例，整条零案例 56 条。自检：`validate.py --series plate-filter-jinkaidi` 10/10 + 目录通过；全量 `validate.py` 284/284、`eval.py` 2639/2639、`unknown_diagnose.py --check` 21/21、`--check-paths` 2259 条路径通过。
- [ ] 其他品牌/系列：罗茨鼓风机已收 HDSR、BK、BKW、JGR、FSR 五本，其他品牌罗茨鼓风机未收；带式压滤机已收龙粤 1 个 active 系列，板框压滤机已收金凯地 1 个 active 系列（厢式/板框系列），其他厂家带式压滤机、板框压滤机、离心脱水机未收；转鼓格栅已收江苏如克 1 个 active 系列，其他厂家转鼓格栅（含 GSM81830 微滤机）未收；离心鼓风机、搅拌机（立式/桨式）等仍 planned；叠螺脱水机、带式压滤机、螺杆泵、潜水搅拌器/推流器、计量泵/加药泵各有 1 个 active 系列（lifeng-mds410、longyue-belt-filter、netzsch-nemo-nm-by、abs-rw400-650-ng、prominent-sigma2-s2ba）
- [x] 未知型号模式升级（v3）：`references/unknown-trees/*.yaml` 21 张通用物理因果决策树 + `scripts/unknown_diagnose.py` 引擎/校验器；按目录全部 8 大类 / 21 类型全覆盖，支持现象分流 → 外部条件 → 本体 → 电气/保护/控制 → 待拆检，收敛到已确认/高度怀疑/待拆检/安全停机四类终点；`--check` 校验 21/21、可达性、无环、无品牌名；不改型号级 faults/cases/catalog/tests，不引用型号级 cause/阈值/案例
- [x] 未知型号模式行为测试与演示验收：新增 `tests/unknown_cases.jsonl`（28 条自然语言推断/泛称/未识别/安全红线）与 `tests/unknown_paths.jsonl`（77 条代表路径），接入 `eval.py`（1692→1797 项）；`unknown_diagnose.py --check-paths` 实跑 2259 条根→终点路径、覆盖 399 个终点；修复“转鼓细格栅”误判为格栅机、“表曝机”漏识别、泛称“阀门”不提示细分；漏电/冒烟等红线在推断类型前直接输出安全停机；新增 `docs/unknown-mode-demo.md`（9 个实际运行案例），CI 增加 `--check-paths`
- [ ] 覆盖设备扩到 9 类、30 题以上测试集后再写正式指标

## 免责声明

本项目为学习用途，非官方文件。摘录已尽量逐字核对，但不保证与原厂说明书、正式出版标准完全一致；现场作业请以现行有效的设备说明书、正式标准和本单位规程为准，电气作业必须由合格电工进行。任何操作须经值班长或工艺工程师确认。

## 许可

本仓库代码、知识条目与文档按 **MIT + NO CLAUDE License（MITNC-1.0）** 发布：除 Anthropic, PBC 及其关联方外，任何人可自由使用、修改、分发、商用；对 Anthropic 及其关联方（含 Claude、Claude Code、ClaudeBot 等）不授予任何权利。许可全文见 `LICENSE`，协议原文来自 [the-shop/mitnc](https://github.com/the-shop/mitnc)。

引用的厂家说明书与 CJJ 60-2011 条文，著作权属原权利人，本仓库仅作摘录引用与引用溯源。
