# HUBER（原 HYDROPRESS Wallander & Co AB）Step Screen L（SSL 600/SSL 1000）阶梯格栅使用维护手册摘录

- 文档：Brisbane City Council / Brisbane Water《Nudgee Beach Wastewater Treatment Plant — Inlet Screen Upgrade — Step Screen Operation & Maintenance Manual》（Q-Pulse Id TMS635，Contract No. BW.20064-01/02，Supplier Tema Engineers Pty Ltd，2002-12-18 Rev C，总 190 页）；其中第 118–163 页为 HYDROPRESS Wallander & Co AB《Step Screen L — Installation, service and maintenance manual》（文档日期 971028，44 页，英文）全文。
- 原厂/品牌：HYDROPRESS Wallander & Co AB, Box 125, SE-437 22 LINDOME, SWEDEN；HYDROPRESS 于 1998 年被 HUBER 收购，STEP SCREEN® SSL 为 HUBER Step Screen 前身/同系列。
- 主源 PDF URL：https://device.report/m/040db66fb5773c65ecd26b5aa20baaf0a7b8ccfa8e7bb1e84317de4318bc6f5c.pdf
- 同文档页面（仅交叉核对）：https://manuals.plus/m/040db66fb5773c65ecd26b5aa20baaf0a7b8ccfa8e7bb1e84317de4318bc6f5c
- 下载/摘录日期：2026-12-30
- 来源性质：第三方 PDF 副本（third_party_copy）。原文档为公用事业公开技术手册（Q-Pulse Id TMS635），device.report / manuals.plus 为第三方镜像；内含原厂完整《Installation, service and maintenance manual》971028，不是产品样本、报价单或摘要，但不是 HUBER 官网直接挂出的 PDF。
- 说明：本文件只摘录项目引用的条文和故障排查章节，非全文。quote 一律取英文原文；中文为项目翻译，不是官方中文版。validate.py 校验的 quote 以本文件英文原文为准。
- 覆盖边界：只收 Step Screen L（SSL 600 / SSL 1000）阶梯格栅；型号写法为屏梯长度 × 有效宽度 × 栅隙，例如 Nudgee 项目 SSL 600×165×3。手册标题只覆盖 SSL 600 / SSL 1000；不覆盖 HUBER StepScreen SSF / SSV，不并入南京兰江回转式格栅、如克/WASTEX 转鼓格栅、网板式细格栅、螺旋格栅或皮带/螺旋输送机。
- 手册关键阈值/边界：安装工作角 45°；格栅前后最佳水位差 200–300 mm，绝不超过 400 mm；停放位置可接受偏差 3–5 mm；减速机连续运行或磨合期温度可到约 70°C 属正常；其余如振动烈度、轴承温度动作值、绝缘电阻值手册未给，不推算。

## 1. 产品识别、结构与关键参数

- 第 1 页（原厂手册第 1 页）标题：Step Screen L / Installation, service and maintenance manual / SSL 600 / SSL 1000；页脚文档日期 971028；制造厂 HYDROPRESS Wallander & Co AB。
- 第 1 章引言：The Step Screen principle was created by Hydropress Wallander & Co AB in 1985 and the Step Screen Link (SSL) is the latest model on the market.（STEP SCREEN 原理由 HYDROPRESS Wallander & Co AB 于 1985 年提出，SSL 为当时最新型号）。
- 第 2.3 节原理：进水中的栅渣在栅面上形成栅渣毯，栅渣毯作为滤床；控制液位传感器发出启动信号，格栅做一次提升动作后回到停放位置等待下一次启动信号，栅渣逐步向上输送并在顶端排出。
- 第 2.4 节过滤/提升部分：由固定阶梯栅条和可动阶梯栅条两组组成；可动栅条每次工作循环把栅渣提升一级并放到固定栅条上，再回到停放位置；两侧偏心块通过拉杆/钢丝把提升运动传到下部连杆系统。
- 第 2.7 节处理能力：The best effect for separation/flow capacity is normally achieved with a differential of 200-300 mm level (however it should never exceed 400 mm.)（分离/过流效果通常在水位差 200–300 mm 时最好，但绝不应超过 400 mm）。
- 第 2.7 节高流量：With high flows, the SSL receives a start signal more often and is thus forced to work more frequently. This normally means that the mat cannot be maintained during high flows.（高流量时 SSL 更频繁收到启动信号、被迫更频繁动作，通常无法维持栅渣毯）。
- 第 4.3 节安装：that the SSL is resting at the correct angle (working angle = 45°).（SSL 安装工作角 45°）。
- 第 4.9 节投运：Check the parked position. In the parked position the bar sets should form an "even stair" over the whole screen surface.（停放位置时固定/可动栅条组应在整个栅面形成“均匀台阶”）。
- 第 5.1 节检修周期（表）：A 栅渣积聚/压实（每周）；B 盖板锁紧（每周）；C 渠道前后底部积砂/沉积（每周）；D 栅条组、提升运动与停放位置（每周）；E 轴承/减速机异常噪声（每两周）；F 键连接与锁紧螺钉（每两周）；G 过载监视器功能（投运 1 个月后，之后每年两次）；H 密封条状态（每两周）；I 接线盒/控制柜凝露（每两周）；J 传动钢丝/拉杆固定点与控制件（每两周）；K 连杆处及框架内压实（每年两次）；L 栅条段与隔套（每年两次）。
- 第 9.1/9.2 节（仅作背景，不写入 quote）：手册技术数据列出 SSL 600、1000、1500、2000、2500、3000、3500、4900 八种屏梯长度；SSL 600/SSL 1000 有效宽度 165–565 mm、栅隙 1/3/6 mm；电机功率 0.25–3.0 kW，蜗轮减速机型号 MVF 49–MVF 150。

## 2. 第 6 章 Trouble shooting 原文（原厂手册 p37–38；PDF 第 156–157 页）

### 2.1 章节说明

All trouble shooting is to be done in a professional way by experienced and competent service technicians.（所有排故应由有经验、有能力的服务技术人员按专业方式执行）。

### 2.2 现象 1：The SSL will not start

Does the SSL have the correct voltage? Check that the electrical installation is complete and correctly executed.

Has the overload monitor been triggered? Note. Investigate the cause of the triggered overload monitor carefully.

Was the basic setting done for putting into service in accordance with 4.9? See also 2.8, 2.9 and 5.2.G.

Has the motor protection been triggered? Check in the control panel.

### 2.3 现象 2：The SSL stops during operation

Has the overload monitor been triggered? Note. Investigate the cause of the triggered overload monitor carefully.

Was the basic setting done for putting into service in accordance with 4.9? See also 2.8, 2.9 and 5.2.G.

### 2.4 现象 3：The overload monitor triggers

Was the basic setting done for putting into service in accordance with 4.9? See also 2.8, 2.9 and 5.2.G.

Has the SSL come to a standstill? Check to see whether sand has accumulated at the bottom of the channel. Check to see whether stones or similar have wedged between the bars. See 5.2.C.

### 2.5 现象 4：The SSL does not stop in the correct parked position

The parked position sensor may need to be adjusted. See 5.2.D

### 2.6 现象 5：The SSL works continuously

Is there a high flow? Continuous operation is normal with high flows.

Have screenings accumulated on the start level sensor? Clean the sensor. See 5.2.A.

Does the parked position sensor receive a stop impulse from the parked position trigger? See 5.2.D.

### 2.7 现象 6：Poor upward transport of the mat of screenings

Is the SSL making a full lifting movement? Check the lifting movement. See 5.2.D.

Have deposits accumulated on the bars? See 5.2.D.

### 2.8 现象 7：The mat screenings does not form/is sparse

Is the difference in level across the SSL too large? See 2.7 and 4.9.

Does the SSL receive a start signal too often? See 4.9 and 2.7.

Is the flow high? When there are high supply flows a mat screenings is not normally formed. See 2.7 and 4.9.

Have deposits accumulated on the bars? See 5.2.D.

### 2.9 现象 8：Adverse sound or heat development from the drive unit (worm gear)

Adverse sound from the gearbox? In normal operation there will be noise from the gearbox due to changes in the load during the lifting movement. See 5.2.E.

Is the, gearbox hot? It is quite normal for high temperatures to occur, particularly during continuous operation or during the running-in period. See 5.2.E.

## 3. 支持章节原文

### 3.1 第 2.9 节 Overload protection

The overload monitor is sensitive and extensive damage can be caused to the machine as a result of faulty handling. Therefore, always investigate the cause of a triggered overload monitor carefully.

The SSL is fitted with an electronic overload monitor (overcurrent relay). This will protect the SSL against machine damage as a result of overloading, by grit for example.

If the SSL has been bought without an overload monitor or control panel, then it is necessary for the control system to be fitted with equivalent overload protection, as well as a holding circuit in the control system, so that the operating position is only able to be reset manually after the overload monitor has been triggered.

### 3.2 第 4.9 节 Putting into service（基本设定与整定）

First study 2.8, 2.9 and 5.2 G.

Set up the setting screw "Threshold" to the maximum value, set up T1 to 0.5 seconds.

While the SSL is working - slowly turn the setting screw !Threshold" down until the overload monitor is triggered.

Turn up the setting "Threshold" 5%.

If the SSL now works continuously without the overload monitor being triggered then the overload monitor is set for operation of the SSL in the unloaded position. In conjunction with putting into operation, the same procedure must be carried out under the loading of the flow of water etc.

The recommended difference in level = 200-300 mm. (Should never exceed 400 mm.)

Neither should the difference in level be too small otherwise the SSL would then receive a start signal too often. This could result in a mat not being able to be formed.

### 3.3 第 5.2 节 Service instructions（与第 6 章对应的处置）

5.2.A：Check that screenings have not collected on the start level sensor.

5.2.C：If the SSL comes to standstill in sand, drain the channel and clean out the sand which has got wedged in the bar assemblies and on the bottom of the channel both behind and in front of the SSL.

5.2.C：The SSL must never be forcibly operated if it has come to a standstill. If in doubt, contact Hydropress or your retailer.

5.2.D：Bent bars, insufficient lifting movement or a faulty parked position on the SSL can for example cause poor upward movement of the mat of screenings, an inferior separating effect or abnormal wear due to uneven loads.

5.2.D：Stop the SSL in its parked position and flush the screen surface clean of any deposits.

5.2.D：After a working cycle has been carried out (one lifting movement) the SSL should stop in a position where the bars in the movable bar sets lie parallel with the bars in the fixed bar sets - "even stair".

5.2.D：(A displacement (A) of 3-5 mm can be accepted.) If the parked position is faulty, the parked position trigger may need to be bent some what so that the SSL stops in the correct position.

5.2.D：If the lifting movement is insufficient at the bottom part of the screen surface (down against the bottom of the SSL) and relatively even at the top part of the screen's surface, this may be due to wear in the linkage bearings. Contact Hydropress or your retailer.

5.2.D：Sand wedged at the bottom step can also affect the lifting movement. Check/ clean the bottom step.

5.2.D：A faulty lifting movement or parked position must not be compensated for by the transmission wire/rod being stretched. This could result in damage to the SSL.

5.2.E：Note. The gears normally emit varying sounds as a result of load changes during the lifting movement.

5.2.E：Check the oil level in the gearbox. Also check that the oil is not cloudy, water may have seeped into the gear box and the oil must then be changed as soon as possible.

5.2.E：Does the gearbox feel hot? When the SSL is operated continuously and particularly during the running-in period a "substantial" heat development may occur (up to 70°C). This is not dangerous for the gears and normally decreases somewhat after a period of operation.

5.2.G：The overload monitor must never be by-passed and operation of the SSL after an overload alarm must only be restored manually after a thorough inspection of the screen.

5.2.G：The setting of the overload monitor may only be done under normal conditions/normal loading. Faulty setting of the overload monitor can cause extensive damage to the machine.

5.2.G（PDF 第 152–153 页，原厂手册 p33–34）：Time delay (T1, T2) may be set for a delay of up to 1 second. (However, T1 and T2 should stand in the minimum position if possible.) 3. Time delay (T1): Prevents the alarm going off during connection. The scale on the setting knob is equal to a delay of 0.1-10.0 seconds before the relay begins to respond to the motor's current consumption after a start signal to the SSL. 4. Time delay (T2): Prevents a false alarm when there are temporary peaks in the current. The scale on the setting knob is equal to a time interval of 0.1-3.0 seconds, which the alarm level set must exceed during operation for the relay to be triggered. 5. Relay functions (N or I): The setting switch for normal or inverted relay functions. On the SSL, the relay should stand in the N position.

### 3.4 第 2.7 节 / 4.9 节补充（PDF 第 146 页，原厂手册 p27）

- The quantity of screenings in the waste water. At high flows the waste water contains a smaller proportion of screenings. At the same time the SSL is forced to work more often when there is a high flow and therefore the mat is not normally maintained on the SSL when there is a high flow.
- The water level behind the SSL (H2), If the water level (H2) behind the SSL is changed substantially during variations in flow, this can give too large a difference in level across the SSL during a normal flow. Therefore, the H2 level should be stabilized as much as possible (e.g. by damming the flow). Alternatively, the SSL should be controlled via the difference in level (see 2.8).
- Adjustment of the start level: As large an effective screen area as possible should be utilized, even during a normal flow. Therefore the start level should be set as high as possible (but not so high that the difference in level across the SSL exceeds 300 mm).

### 3.5 第 5.2.D / 5.2.E 节补充（PDF 第 150–151 页，原厂手册 p31–32）

- 5.2.D：Check the bar sets to ensure that no bars are bent or have broken off. Damaged or missing bars must be replaced (see 7.1). Let the SSL work continuously and place a square object (a piece of board or similar) on the lowest step of the SSL. Let the object work its way up along the whole screen, stair and check that the SSL makes a sufficient lifting movement over the whole width/length of the screen surface.
- 5.2.E：Open the front inspection covers and unscrew/demount the side inspection covers on the SSL. Also unscrew/demount the cover plate over the drive assembly. (On SSL 600 and SSL 1000 - demount the top cover part.) Let the SSL work continuously. Listen for any adverse noise from the bearings at the top wire/rod mounting, and from the side member bearings. Check on both sides of the SSL. Listen for any adverse noise from the drive axle bearings. Listen for any adverse noise from the worm gears. Note. The gears normally emit varying sounds as a result of load changes during the lifting movement. Check the oil level in the gearbox. Also check that the oil is not cloudy, water may have seeped into the gear box and the oil must then be changed as soon as possible. Check/feel for oil leakage around the gearbox. Does the gearbox feel hot? When the SSL is operated continuously and particularly during the running-in period a "substantial" heat development may occur (up to 70°C). This is not dangerous for the gears and normally decreases somewhat after a period of operation.