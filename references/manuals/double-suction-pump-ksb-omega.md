# KSB Omega / Omega V 双吸中开离心泵 安装/操作手册摘录（英文原厂手册；第三方经销商公开副本）

> 本文件为 A 岗手册摘录，供 `double-suction-pump-ksb-omega` 系列 13 条故障条目引用。原文为 KSB Aktiengesellschaft《Axially Split Volute Casing Pump — Omega / Omega V — Horizontal Installation Type 3E, Vertical Installation Types DB, DK, DP, DJ — Installation/Operating Manual》，Mat. No. 01059616，版权页 Frankenthal 20.06.2016，PDF 94 页，英文。PDF 由第三方经销商 Goodluck Marketing Pvt Ltd 网站公开托管，页面与版权页均为 KSB 原手册，不是 KSB 官网直链，来源性质记 `third_party_copy`；未找到可用的 KSB 官网 2016 原版 PDF，未与 2023 新版拼版。2023-04-25 版 106 页（同 Mat. No. 01059616，KSB SE & Co. KGaA，dieselko.ir 托管）仅作检索线索，本地下载非有效 PDF，不引用。

- **文档名**：KSB Axially Split Volute Casing Pump Omega / Omega V Installation/Operating Manual（Horizontal Installation Type 3E, Vertical Installation Types DB, DK, DP, DJ）
- **文档号/版本/日期/页数/语言**：Mat. No. 01059616；Frankenthal 20.06.2016；PDF 94 页；英文
- **URL**：http://goodluckmkt.com/pdf/industrial_pump/OMEGA/OMEGA_INSTALLATION_OPERATING_MANUAL.pdf
- **来源性质**：`third_party_copy`（第三方经销商 Goodluck Marketing Pvt Ltd 托管原厂完整 PDF；版权页为 KSB Aktiengesellschaft；非 KSB 官网直链）
- **覆盖设备**：Omega（卧式，3E）与 Omega V（立式，DB/DK/DP/DJ 安装型）轴向剖分蜗壳泵；单级、双吸径向叶轮；2016 版排出口公称直径 DN80–350；具体尺寸、材质、轴封、轴承、润滑、电机和 ATEX 配置按铭牌/订单。本线只收手册 Table 20 覆盖的 Omega / Omega V，不并入端吸泵、立式多级泵、自吸泵、潜污泵、轴流泵/混流泵、消防泵、API 流程泵或其他 KSB 系列。
- **结构与设计**：单级轴向剖分蜗壳泵（沿轴中心线水平剖分），双吸径向叶轮，双吸结构用于降低轴向推力；卧式两侧为终身预润滑脂润滑深沟球轴承（p48/p50），立式底部为介质润滑滑动轴承、顶部为脂润滑滚动轴承；轴向剖分泵壳、填料或机械密封轴封按型号代码 P/G；电机/联轴器等按订单。
- **铭牌示例（仅示例，不是本线统一参数）**：Omega 250-600 A，P-No. 9971423078/000100，Q 1050 m³/h，H 120 m，n 1475 1/min，重量 1090 kg，2016。型号串示例 `Omega V 150-460 A GB P M`：Omega=系列，V=立式，150=排出口 DN，460=叶轮名义直径，A=叶轮型式，GB/GC/SB/SC/DD35=材质，P=填料密封、G=机械密封，F=脂润滑、M=介质润滑等；具体以泵铭牌/订单为准。
- **关键运行/安全阈值（仅本手册条件）**：轴承温度不得超过 90 °C（轴承支架外侧测量）；可选振动传感器警告/停机值：功率 <200 kW 为 6.3/9.5 mm/s rms，>200 kW 为 7.6/11.9 mm/s rms；轴承外圈温度传感器警告 85 °C/停机 90 °C；流体默认温度限值 0 °C 至 +80 °C（数据表未注明时）；最大工作压力取决于规格/材质/法兰等级，不得超过数据表或法兰公称压力；严禁无液干转、进出口关死运行，严禁在吸入口节流；联轴器对中径向和轴向偏差均不得超过 0.05 mm（p31）。以上不是行业通用值，不套用到其他系列/型号。
- **轴封与维护（p48–52）**：机械密封运行时只轻微或无可见泄漏；填料密封必须轻微滴漏，Table 12 泄漏率最小 10 滴/min（约 0.5 ml）、最大 120 滴/min（约 6 ml），过漏需重紧填料压盖，无泄漏立即停机。每周检查运行（入口压力、扬程、轴承温度、噪声、振动）；运行 20,000 h 更换滚动轴承；每 4 年或扬程下降时全面检查大修；密封件/轴承/口环/轴套按需更换。
- **章节**：封面/版权/目录/术语 PDF p1–7；描述、铭牌、设计、噪声表 p17–21；安装 p23–39；调试/运行限值 p40–46；维护 p48–68；第 8 章 Trouble-shooting p69–74（Table 20 矩阵 p69–72，8.1 说明 p73–74）；部件图/备件 p75 起。
- **故障表**：第 8 章 Table 20（PDF p69–72）为矩阵表，列 A–M 共 13 个故障现象，原因行 32 条（行 1–32），每个原因行右侧为检查/处置措施；共 99 次“原因×现象”勾选。按现象列拆为 13 条 entry，每条覆盖该列全部原因行；同一条原因跨多列时分别进入对应条目，`cause_key` 全局采用 `8-r1`–`8-r32`，同一 `cause_key` 在不同现象条目中表示同一原因行（条目 id 区分），不得把泵体/轴承/电机/基础原因跨部位混挂。Table 20 无环境/介质/报警整定值，所有阈值另见正文并按具体规格/订单核对。

## A2 故障表逐行清单（第 8 章 Table 20，PDF p69–72）

> 下表逐行照录 Table 20 原文原因与处置（仅按原表行整理；处置列用 `<br>` 分隔原表 `▪` 项）。`原因原文` 即各条目 YAML `quote` 的核对源，与 PDF 原文逐字一致（去换行/多空格）。列字母：A 排出压力过低；B 排出压力过高；C 流量过大；D 流量不足；E 功耗过大；F 运行但不输送；G 运行中停机；H 振动和噪声；I 泵体温度异常升高；J 轴承温度过高；K 轴封泄漏过大；L 电机过载；M 泵体泄漏。

| cause_key | 行/PDF页 | 适用列 | 原因原文（quote） | 处置原文（remedy） |
|---|---|---|---|---|
| 8-r1 | 第 1 行 / p69 | A,B,C,D,E,F,H,I,L | `Operating point B does not match the Q and H performance data calculated in advance.` | ▪Re-adjust to duty point. |
| 8-r2 | 第 2 行 / p69 | F | `Pump and/or piping are not completely vented or primed.` | ▪Vent. |
| 8-r3 | 第 3 行 / p69 | A,D,F,G,H,I | `Supply line or impeller clogged` | ▪Clean the impeller. ▪Check system for impurities. ▪Remove deposits in pump and/or piping. ▪Check any strainers installed/ suction opening. |
| 8-r4 | 第 4 行 / p69 | F,G,H | `Formation of air pockets in the piping` | ▪Correct suction conditions. ▪Alter piping layout. |
| 8-r5 | 第 5 行 / p69 | A,D,F,G,H | `Suction head too high (NPSH available too low) / water level too low` | ▪Check operating mode. ▪Correct suction conditions. ▪Increase suction head. ▪Increase back pressure by throttling. ▪Install pump at a lower level. ▪Alter suction/inlet line, if piping losses are too high. |
| 8-r6 | 第 6 行 / p70 | A,D,F,G | `Air intake at the shaft seal` | ▪Clean barrier fluid line, supply external barrier fluid, if necessary, or increase barrier fluid pressure. ▪Check liquid supply system. ▪Fit new shaft seal. ▪Replace shaft protecting sleeve. |
| 8-r7 | 第 7 行 / p70 | A,D,E,H,L | `Wrong direction of rotation` | ▪Interchange two of the phases of the power cable. ▪Check electrical connections. ▪Check impeller position; correct if necessary. |
| 8-r8 | 第 8 行 / p70 | A,D,H | `Speed is too low.` | ▪Increase speed. ▪Check switchgear. ▪Fit larger impeller. |
| 8-r9 | 第 9 行 / p70 | A,D,F,G | `Wear of internal components` | ▪Check duty point/pump selection. ▪Increase back pressure by throttling. ▪Check fluid handled for contamination by chemicals; check solids content. ▪Replace worn components by new ones. |
| 8-r10 | 第 10 行 / p70 | E,L | `Pump pressure lower than specified in the purchase order` | ▪Re-adjust to duty point. ▪Increase back pressure by throttling. |
| 8-r11 | 第 11 行 / p70 | E,L | `Density or viscosity of fluid handled higher than stated in purchase order` | ▪Reduce speed. ▪In the case of persistent overloading, turn down impeller, if possible. |
| 8-r12 | 第 12 行 / p70 | B,C,E,H,L | `Speed is too high.` | ▪Reduce speed. ▪In the case of persistent overloading, turn down impeller, if possible. |
| 8-r13 | 第 13 行 / p70 | M | `Assembly bolts/sealing elements` | ▪Check. ▪Re-tighten the bolts. ▪Fit new sealing elements. ▪Check pipeline connections and secure fixing of pump; improve fixing of pipelines, if necessary. |
| 8-r14 | 第 14 行 / p71 | K | `Worn shaft seal` | ▪Check flushing liquid/barrier fluid pressure. ▪Clean barrier fluid line, supply external barrier fluid, if necessary, or increase barrier fluid pressure. ▪Fit new shaft seal. ▪Replace worn components by new ones. ▪Replace shaft protecting sleeve. |
| 8-r15 | 第 15 行 / p71 | A,D,H,J | `Unfavourable flow to pump suction nozzle` | ▪Alter piping layout. ▪Alter suction/inlet line, if piping losses are too high. ▪Check whether pipe routing results in swirling or irregular flow (e.g. downstream of elbow) and correct, if necessary. |
| 8-r16 | 第 16 行 / p71 | I,K | `Gland follower or seal cover tightened incorrectly; wrong packing material.` | ▪Adjust. ▪Replace. ▪Correct. ▪Replace gland packing. ▪Replace worn components by new ones. |
| 8-r17 | 第 17 行 / p71 | I,K | `Lack of cooling liquid or dirty cooling chamber` | ▪Check flushing liquid/barrier fluid pressure. ▪Clean barrier fluid line, supply external barrier fluid, if necessary, or increase barrier fluid pressure. ▪Increase cooling liquid quantity. ▪Purify/clean cooling liquid. |
| 8-r18 | 第 18 行 / p71 | H,J | `Pump is warped or sympathetic vibrations in the piping.` | ▪Re-align pump/drive. ▪Check pipeline connections and secure fixing of pump; improve fixing of pipelines, if necessary. ▪Fix pipelines using anti- vibration material. |
| 8-r19 | 第 19 行 / p71 | J | `Increased axial thrust` | ▪Check duty point/pump selection. ▪Check operating mode. ▪Check suction-side flow conditions. |
| 8-r20 | 第 20 行 / p71 | J | `Insufficient or excessive quantity of lubricant or unsuitable lubricant` | ▪Clean the bearings. ▪Top up, reduce or change lubricant. ▪Check oil lubrication system23). ▪Check oil supply23). |
| 8-r21 | 第 21 行 / p72 | A,D,E,L | `Motor is running on 2 phases only.` | ▪Replace defective fuses. ▪Check electrical connections. ▪Check switchgear. |
| 8-r22 | 第 22 行 / p72 | H,J,K | `Rotor out of balance` | ▪Clean the rotor. ▪Check run-out; re-align, if necessary. ▪Re-balance the rotor. |
| 8-r23 | 第 23 行 / p72 | H,J,K | `Defective bearing(s)` | ▪Replace. |
| 8-r24 | 第 24 行 / p72 | H,I | `Flow rate is too low.` | ▪Re-adjust to duty point. ▪Fully open shut-off element in suction/inlet line. ▪Fully open shut-off element in discharge line. ▪Re-calculate or measure hydraulic losses HV. |
| 8-r25 | 第 25 行 / p72 | A,D | `In star-delta operation, motor stuck at star stage` | ▪Check electrical connections. ▪Check switchgear. |
| 8-r26 | 第 26 行 / p72 | A,D,H | `Impermissible air or gas content in fluid handled` | ▪Vent. ▪Check suction line for leakage, seal if necessary. |
| 8-r27 | 第 27 行 / p72 | A,D,F,G,H | `Air intake at pump inlet` | ▪Correct suction conditions. ▪Reduce flow velocity at suction line inlet. ▪Increase suction head. ▪Check suction line for leakage, seal if necessary. ▪Replace defective pipes. |
| 8-r28 | 第 28 行 / p72 | H | `Cavitation (rattling noise)` | ▪Correct suction conditions. ▪Check operating mode. ▪Increase suction head. ▪Install pump at a lower level. |
| 8-r29 | 第 29 行 / p72 | H,J | `Foundation not rigid enough` | ▪Check. ▪Adjust. |
| 8-r30 | 第 30 行 / p72 | A,D,F,G,H | `Impermissible parallel operation` | ▪Re-adjust to duty point. ▪Adjust pump characteristic H. |
| 8-r31 | 第 31 行 / p72 | H,K | `Shaft is out of true.` | ▪Replace. |
| 8-r32 | 第 32 行 / p72 | E,H,I,J | `Impeller rubs against casing components.` | ▪Check rotor. ▪Check impeller position. ▪Verify that piping has been connected without transmitting any stresses or strains. |

## A2 现象列与原因行映射（13 列）

- **列 A（排出压力过低）**：共 13 行：8-r1、8-r3、8-r5、8-r6、8-r7、8-r8、8-r9、8-r15、8-r21、8-r25、8-r26、8-r27、8-r30。对应条目 `pump-ksb-omega-double-suction-low-discharge-pressure`。
- **列 B（排出压力过高）**：共 2 行：8-r1、8-r12。对应条目 `pump-ksb-omega-double-suction-excessive-discharge-pressure`。
- **列 C（流量过大）**：共 2 行：8-r1、8-r12。对应条目 `pump-ksb-omega-double-suction-excessive-flow-rate`。
- **列 D（流量不足）**：共 13 行：8-r1、8-r3、8-r5、8-r6、8-r7、8-r8、8-r9、8-r15、8-r21、8-r25、8-r26、8-r27、8-r30。对应条目 `pump-ksb-omega-double-suction-insufficient-flow-rate`。
- **列 E（功率消耗过大）**：共 7 行：8-r1、8-r7、8-r10、8-r11、8-r12、8-r21、8-r32。对应条目 `pump-ksb-omega-double-suction-excessive-power-consumption`。
- **列 F（运行但不输送液体）**：共 9 行：8-r1、8-r2、8-r3、8-r4、8-r5、8-r6、8-r9、8-r27、8-r30。对应条目 `pump-ksb-omega-double-suction-running-no-delivery`。
- **列 G（运行中停机）**：共 7 行：8-r3、8-r4、8-r5、8-r6、8-r9、8-r27、8-r30。对应条目 `pump-ksb-omega-double-suction-stops-during-operation`。
- **列 H（振动和噪声大）**：共 19 行：8-r1、8-r3、8-r4、8-r5、8-r7、8-r8、8-r12、8-r15、8-r18、8-r22、8-r23、8-r24、8-r26、8-r27、8-r28、8-r29、8-r30、8-r31、8-r32。对应条目 `pump-ksb-omega-double-suction-vibration-noise`。
- **列 I（泵体温度异常升高）**：共 6 行：8-r1、8-r3、8-r16、8-r17、8-r24、8-r32。对应条目 `pump-ksb-omega-double-suction-pump-high-temperature`。
- **列 J（轴承温度过高）**：共 8 行：8-r15、8-r18、8-r19、8-r20、8-r22、8-r23、8-r29、8-r32。对应条目 `pump-ksb-omega-double-suction-bearing-high-temperature`。
- **列 K（轴封泄漏过大）**：共 6 行：8-r14、8-r16、8-r17、8-r22、8-r23、8-r31。对应条目 `pump-ksb-omega-double-suction-shaft-seal-leak`。
- **列 L（电机过载）**：共 6 行：8-r1、8-r7、8-r10、8-r11、8-r12、8-r21。对应条目 `pump-ksb-omega-double-suction-motor-overload`。
- **列 M（泵体泄漏）**：共 1 行：8-r13。对应条目 `pump-ksb-omega-double-suction-pump-leakage`。

## A3 与现有条目的差异、阈值、传感器、疑点

- **类型边界**：本线是干式安装、轴向剖分（水平中开）蜗壳、单级双吸径向叶轮离心泵（Omega 卧式 / Omega V 立式）。与现有 `end-suction-pump`（端吸、悬臂单吸蜗壳，KSB Etanorm）结构不同：本线泵壳水平中开、两侧吸水、双吸叶轮、卧式两端轴承支撑/立式带介质润滑下轴承；不并入端吸泵、立式多级泵、自吸泵、潜污泵、轴流/混流泵、消防泵、API 流程泵、计量泵/螺杆泵，也不并入其他 KSB 系列（Etanorm、Amarex、Multitec、Movitec、Etaline 等）。
- **部位区分（避免同词跨条目混挂）**：Table 20 中“轴承温度高”（J 列）的 8 行仅引用该表勾选 J 的原因：15、18、19、20、22、23、29、32；其中 23 `Defective bearing(s)` 指泵轴承损坏，不得与 `L` 电机过载、`E` 功耗过大或 `I` 泵体升温混挂；本手册未单列电机轴承/减速机故障表，不能把泵轴承行写成电机轴承行。`I` 泵体温度异常仅 6 行（1、3、16、17、24、32），不含 20/23/29；`K` 轴封泄漏仅 6 行（14、16、17、22、23、31），不把基础/对中/润滑原因挂到轴封。`M` 泵体泄漏仅 13 行（连接螺栓/密封元件），不把轴封泄漏并入。Table 20 无减速机（本线为电机-联轴器直联泵，无减速机），不虚构减速机条目。
- **阈值口径**：轴承报警/停机温度 90 °C（外侧测量）、轴承外圈传感器 85/90 °C、振动传感器 6.3/9.5 或 7.6/11.9 mm/s rms（按功率 <200 kW / >200 kW）、介质默认 0~+80 °C、轴对中 0.05 mm、填料泄漏 10~120 滴/min（约 0.5~6 ml）、滚动轴承 20,000 h、4 年大修来自正文 p31/p40–46/p48–52；不是 Table 20 自带阈值，也不套用到 Etanorm/其他品牌。CJJ 60-2011 的轴承温升 35 °C 仅作安全巡检条款引用，不替代 KSB 90 °C 限值。
- **传感器/控制**：可选振动传感器（<200 kW：警告 6.3、停机 9.5 mm/s rms；>200 kW：7.6/11.9 mm/s rms）、轴承外圈温度传感器（警告 85 °C、停机 90 °C）；压力表/流量计/电流表按系统配置；手册未给 PLC 故障码、绝缘电阻阈值、变频器参数或电机轴承温度表，不补造。
- **安全/操作**：严禁无液干转、进口/出口关死运行、在吸入口节流；启动前灌泵排气；运行中机械密封只轻微/无可见泄漏，填料密封应轻微滴漏，无泄漏立即停机；检修前停机、断电挂牌、关阀隔离泄压，涉及高温/腐蚀/带压介质按现场许可；轴承温度超过 90 °C 或异常振动/噪声/大量泄漏按 CJJ 60-2011 3.2.4/3.2.5 停机检查。
- **案例边界**：仓库内已收录 2 篇 KSB Omega 同品牌同系列公开案例：`chinaqking-ksb-omega-double-suction-vibration-foundation-2020`（数据中心 20 台 KSB Omega 卧式单级双吸泵基础减振器倾斜/基座偏移/联轴器不对中导致振动大、轴承端温度高；未写具体规格，系列级，仅挂 H/J 的 8-r29）与 `meizhouxin-waterworks-ksb-omega-seal-modification-2022`（某水司水厂 11 台 KSB OMEGA 型单级双吸卧式清水泵填料密封漏水大/压盖调整困难/轴套磨损，改机械密封；未写具体规格，系列级，仅挂 K 的 8-r14/8-r16）。两篇均不是具体型号级，不套其 0.35–0.78 mm/s、55–60 ℃、0.2 MPa、0.5%、1.8 万元、5.14 年等数值。其他 KSB 官网 WAG Nordeifel（Omega 350-360 B 反洗泵仅写 2004 年以来轴承更换一次，无故障因果）、PUMPSENSE/Credo Pump 跨品牌剖分泵案例、采购/备件公告均列 C3 边界不挂载。
