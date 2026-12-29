# 案例：美国 Watts Bar 核电站控制棒驱动机构风扇电机——轴承过度润滑致轴承护盖压入保持架、轴承损坏并污染绕组

- 案例 id：`watts-bar-crd-fan-overgrease-2005`
- 作者：Jerry Honeycutt（Tennessee Valley Authority，TVA）
- 标题：Reducing Motor Bearing Failures – Modified Lubrication Procedures Improve Reliability at TVA
- 来源：Pulsarlube GmbH 网站公开 PDF（Issue Number: 200503，2005 年 3 月；TVA 技术文章转载/发布）
- 年份：2005
- 原文 URL：https://pulsarlube.de/html/_skin/seil/files/Reducing%20Motor%20Bearing%20failure.pdf
- 抓取日期：2026-12-29
- 来源性质：电力企业技术人员技术文章（Pulsarlube 网站公开 PDF，Issue 200503；非期刊、非同行评议；作者署名 TVA）
- 来源级别：L2 公开案例，**跨设备、跨行业（核电站控制棒驱动机构风扇电机）弱旁证；不计 Marley NC 型号级覆盖**
- 对象边界：美国 TVA 核电站（示例为 Watts Bar Nuclear Plant）控制棒驱动机构（CRD）风扇电机轴承；不是冷却塔风机电机，原文未写电机品牌/型号、轴承型号或润滑脂型号。

## 1. 设备与场景
- TVA 核电站多台电机采用润滑脂润滑滚动轴承；过去按旧再润滑规程加脂，曾导致多台电机轴承腔过填充（overfilling several motors）。
- 示例：Watts Bar Nuclear Plant 一台控制棒驱动机构（CRD）fan motor。

## 2. 故障现象
- 多个电机轴承因过度加脂出现提前失效；部分轴承护盖（bearing shield）被过压润滑脂压入滚珠保持架，造成护盖和轴承失效。
- 无护盖轴承的电机，过量润滑脂穿过滚动体、经内轴承盖与轴之间气隙进入绕组，使绕组和绝缘被润滑脂覆盖，造成电机失效或运行性能下降。
- Watts Bar CRD 风扇电机即发生“轴承滚珠保持架失效（ball cage failure）”。

## 3. 检查/原因
- 文章明确“Overgreasing rolling element bearings in motors has been an industry problem for several years. More motors have bearing failures due to overgreasing than from undergreasing.”
- 旧规程使多台电机轴承腔过填充；即使按 EPRI NP-7502 指导，已运行电机轴承腔内原有脂量未知，仍可能过润滑。
- 轴承腔过压后：有护盖者护盖被压入保持架/滚道，无护盖者润滑脂被压入绕组。

## 4. 处置与结果
- TVA 修改再润滑程序：加脂后保留排脂口/放油塞开启，在正常轴承温度下运行至少 1 小时，让润滑脂热膨胀并从排脂口排出，释放轴承腔多余压力；后续按改进程序执行。
- 原文称新方法降低过润滑导致的轴承/电机失效；未给整改后量化故障率。

## 5. 与 Marley NC 手册的对应与不套用
- 可旁证 `cooling-tower-marley-nc-motor-overheating` c4 / `30-r17`（轴承过度润滑）：原文明确过度加脂→轴承腔过压→轴承护盖压入保持架/滚道→轴承失效，或润滑脂进入绕组→电机失效/性能下降；手册该行修理“冲掉多余的润滑油。打开放油口，加快马达转速。”；机理同属轴承过度润滑造成轴承/电机故障。仅作跨设备机理弱旁证。
- 不挂 `30-r18`（错用轴承润滑油）：原文讨论的是加脂量过多（overgreasing/overfilling），未写选错润滑脂类型；错用润滑脂另由 Vogtle 案例旁证。
- 不挂 `30-r23`（润滑油不足）：原文明确是过润滑，不是不足。
- 不挂 `30-r25`（润滑油变质或带有杂质）：原文提到已有润滑脂可能硬化（hardens in place），但重点不是变质或杂质导致，未做油质检测，不挂。
- 不挂 `30-r26`（轴承损坏）单独？原文确有轴承损坏，但 30-r26 已有 `westfalia-ucc450-motor-failure-2021` 覆盖；本案例只挂 30-r17，不重复覆盖轴承损坏结果。
- 不套用：不得把 1 小时、EPRI NP-7502、Issue 200503 等写成 Marley NC 的加脂量/排脂时间/维护周期。

## 6. 原文关键句
- “Overgreasing rolling element bearings in motors has been an industry problem for several years. More motors have bearing failures due to overgreasing than from undergreasing.”
- “Practices used prior to the adoption of the new guideline resulted in overfilling several motors.”
- “This was a control rod drive (CRD) fan motor at Watts Bar Nuclear Plant. The bearing experienced a ball cage failure due to the bearing shield (Figure 2) being pushed down on the ball cage due to overpressurization of the grease cavity.”
- “In cases where the bearing did not include the use of a shield, sufficient grease pressurization of the cavities occurred, causing grease to pass through the rolling elements and between the air gap between the inner bearing cap and the shaft into the windings. This led to windings and insulation becoming covered with grease, which led to motor failure or degraded operation.”