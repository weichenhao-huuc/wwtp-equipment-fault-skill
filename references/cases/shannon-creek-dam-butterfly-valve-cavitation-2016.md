# 案例：澳大利亚 Shannon Creek Dam 进水蝶阀长期小开度超设计工况汽蚀、两次密封失效，改用抗汽蚀控制阀（厂商案例，低置信弱旁证）

- 案例 id：`shannon-creek-dam-butterfly-valve-cavitation-2016`
- 作者：Singer Valve Inc.（厂商博客署名）
- 标题：Shannon Creek Dam Switches to Custom Anti-Cav Control Valve Solution
- 来源：Singer Valve 官网博客（项目案例）
- 原文 URL：https://www.singervalve.com/blog/custom-anti-cav-control-valve-solution.html
- 发布日期：2016-05-04
- 来源性质：阀门厂商官网项目案例（厂商自述，非独立第三方；L2 公开案例但带厂商推广性质；跨行业、跨品牌、无型号，低置信弱旁证）
- 摘录日期：2026-12-30
- 适用边界：对象为澳大利亚新南威尔士州 Shannon Creek Dam and pump station（Regional Water Supply scheme，Coffs Harbour City Council 与 Clarence Valley Council 联合项目）进水控制蝶阀：DN750 PN35 双法兰蝶阀 + DN250 PN35 低流量旁通蝶阀，原文未写品牌/型号；属原水水库/泵站进水，不是污水处理厂、不是 AVK Serie 756；仅作 AVK 手册 `8-r9`/`8-r10` 汽蚀/超设计工况的低置信弱旁证；不套用 DN750/PN35、DN250、8–9% 开度、250 l/s、33 m/95 m/105 m、DN600 Singer 控制阀、0–400 l/s、30 万澳元预算等数值，不计型号级覆盖。

## 1. 设备与场景

Shannon Creek Dam and pump station 是 Regional Water Supply scheme 的核心设施，由 Coffs Harbour City Council 与 Clarence Valley Council 合资；水库淹没面积约 37 km²，向 Clarence Valley 和 Coffs Harbour 约 22 万人提供补充水源。原水由 Nymboida River 经取水堰进入，取水堰高出阀室约 128 m，坝区输送水头 33 m，阀门正常水头损失 95 m，Nymboida River 最高水位时可达 105 m。Clarence Valley Council (CVC) 运行许可取水 54 ML/d（624 l/s），紧急情况可达 94 ML/d（1087 l/s）。

## 2. 故障现象、检查与处置

- 故障现象：自调试投运以来，CVC 一直遭遇主进水控制阀的汽蚀问题和密封失效。原安装包括 DN750 PN35 双法兰蝶阀作为入口阀，以及 DN250 PN35 低流量旁通蝶阀；旁通蝶阀运行时产生严重噪声和振动，导致 DN750 主阀承担大部分流量，为达到正常 250 l/s 入库流量，主阀仅开约 8–9%。
- 原因分析：文章指出这不是蝶阀的理想工况，蝶阀原设计用于全开或全关；在主阀第二次密封失效导致关闭时严重泄漏后，CVC 联系 TOTAL Flow Control；确定在阀上水头损失大且流量变化范围宽的情况下，现装 DN750 蝶阀口径过大、阀型不适合该应用，造成阀座、蝶板和密封严重汽蚀损伤；汽蚀后果包括巨大噪声、强烈振动、流量阻塞、控制阀及部件和连接管道冲蚀，最终导致主进水阀失效。
- 处置：将 DN750 主进水阀和 DN250 旁通阀更换为一台 DN600 电子双电磁控制阀，配定制抗汽蚀内件（Anti-Cavitation Trim）；原阀拆除时发现橡胶阀座已被汽蚀严重损坏，阀体、蝶板、相邻管道混凝土内衬、下游伸缩节和管件有明显冲蚀，密封压紧螺钉有疲劳破坏迹象。
- 结果：调试当天在 0–400 l/s 范围内可控制流量和处理水头损失压力，噪声最小、无振动；操作人员可本地和远程控制入库流量，不再担心汽蚀导致阀门失效或泄漏；项目略超 30 万澳元预算的 1/3。

## 3. 与 AVK 756 手册的对应与不套用

- 可旁证 `8-r9`“Válvula operando más allá de sus límites de diseño（阀门运行超出设计限值）→ 蝶阀不适合作为控制阀，应更换为更合适的阀门类型”：原文明确 DN750 蝶阀口径过大、阀型不适合该应用，长期约 8–9% 小开度运行，造成阀座/蝶板/密封严重汽蚀损伤和密封失效，符合“超出蝶阀设计工况/不适合当控制阀”。
- 可旁证 `8-r10`“Cambio de los datos de funcionamiento（运行数据改变）”：原文显示旁通阀噪声振动、主阀承担大部分流量、实际运行工况（8–9% 开度、250 l/s）与蝶阀全开/全关设计用途不符，属于运行工况偏离设计。
- 不挂 `8-r8`“阀座劣化/损坏”：原文确有“汽蚀损伤阀座”（cavitation damage to the valve seats）及橡胶阀座严重损坏，但根因是 `8-r9`/`8-r10` 的选型/工况超限导致汽蚀；为避免把结果当独立原因重复挂载，本案例只挂汽蚀原因行 `8-r9`/`8-r10`。
- 不挂 `8-r1`/`8-r2`“噪声”：原文噪声为汽蚀引起，已归汽蚀组；不是安装位置不利的通用噪声。
- 不挂 `8-r3`–`8-r6`“无法操作”：原文未说阀门无法操作，只提密封失效、泄漏和汽蚀损伤。
- 不挂 `8-r7`“阀门未完全关闭”：原文“seal failure on the main valve that resulted in severe leakage when closed”是密封失效导致关闭时严重泄漏，不是未关到位。
- 不套用：不得把 DN750/PN35、DN250、8–9% 开度、250 l/s、33 m/95 m/105 m、DN600 电子双电磁控制阀、抗汽蚀内件、0–400 l/s、30 万澳元等写成 AVK 756 的参数、选型或处置；跨行业/跨品牌/无型号，不计型号级覆盖。
- 来源降级：本文为阀门厂商 Singer Valve 官网项目博客（厂商自述，非独立第三方），只能作为低置信旁证，不能作为型号级/独立验证结论。

## 4. 原文关键句

- “Since commissioning and start up, CVC has experienced ongoing cavitation problems and seal failures of the main inlet control valve.”
- “The problem was the DN250 bypass valve would cause severe noise and vibration when operated, which lead to the DN750 valve doing the majority of the work. It was operating at approximately 8 to 9% open to achieve the normal required flow rate of 250 l/sec into the dam.”
- “This is really not an ideal situation for a butterfly valve, as the butterfly valve’s original design is for fully open or fully closed.”
- “After the second valve seal failure on the main valve that resulted in severe leakage when closed, CVC contacted TOTAL Flow Control to provide a solution that would deliver to CVC long term operating reliability and control.”
- “It was determined that with the significant head loss across these valves and the variable flow range required, the installed DN750 butterfly valve was oversized, and was an inappropriate valve type for this application, resulting in severe cavitation damage to the valve seats, leaf and seal.”
- “The DN750 main inlet valve and DN250 bypass valve were replaced with a single DN600 electronic dual solenoid control valve, with custom engineered - Anti Cavitation Trim.”
- “It was able to control flow and deal with the head loss pressure easily with minimum noise and no vibration from 0 to 400 l/sec on the day of commissioning.”