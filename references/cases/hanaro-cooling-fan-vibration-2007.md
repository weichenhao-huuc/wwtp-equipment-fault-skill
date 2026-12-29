# 案例：韩国 HANARO 研究堆二次冷却塔 2/3 号风扇高振动跳闸——减速器固定螺栓紧固不足、轴联器不对中与缓冲套损坏

- 案例 id：`hanaro-cooling-fan-vibration-2007`
- 作者：Yong-Chul Park、Yang-Gon Kim、Yong-Sub Lee、Hawn-Seong Jung、In-Cheol Lim（HANARO Center, Korea Atomic Energy Research Institute）
- 标题：The Results of a Site Repair after a High Vibration Trip of a Secondary Cooling Fan in HANARO
- 会议：Transactions of the Korean Nuclear Society Spring Meeting, Jeju, Korea, May 10-11, 2007
- 年份：2007
- 原文 URL：https://www.kns.org/files/pre_paper/14/616%EB%B0%95%EC%9A%A9%EC%B2%A0.pdf
- 抓取日期：2026-12-29
- 来源性质：学术会议论文（韩国核学会春季会议，2 页会议论文；公开 PDF）
- 来源级别：L2 公开案例，**跨品牌、无型号、跨行业（研究堆二次冷却塔）弱旁证；不计 Marley NC 型号级覆盖**
- 对象边界：韩国原子能研究院 30 MWth 池式研究堆 HANARO 二次冷却塔，4 格（four cells），每格含电机、传动轴、减速器、冷却风扇、配水系统、填料和除水器；原文未写冷却塔、电机、减速器、联轴器品牌/型号，非 Marley NC 钢结构开式冷却塔。

## 1. 设备与场景
- HANARO 二次冷却塔为 4 格机械通风冷却塔，每格配置电机、传动轴、减速器（gear reducer）、冷却风扇、配水器、填料、除水器与集水池。
- 风扇设高振动跳闸；巡检期间 No.2、No.3 风扇先后因高振动跳闸，检查减速器固定与轴联器状态后现场修复。

## 2. 故障现象
- 冷却塔检修后，No.2 冷却风扇在高振动跳闸下停机；随后 No.3 风扇也发生高振动跳闸（原文记录两次跳闸，振动值曾达 14.25 mm/s，注意该数值仅为原文事件记录，不套用于 Marley NC）。
- 低转速运行时 No.3 风扇振动波动范围曾达初始值约 2 倍；No.1、No.4 高转速时振动未超限，现场未发现异常。

## 3. 检查/原因
- 检查各减速器安装状态，发现每台减速器沿风扇旋转方向歪斜约 5°，No.3 比 No.2 更明显。
- 每个轴联器均不对中（misaligned），轴联器橡胶缓冲套损坏；No.3 轴联器连接螺栓孔壁磨损。
- 多次高速启动（低速运行不足）使风扇旋转力反复作用在减速器固定螺栓上；No.3 比 No.2 歪斜更重，判断 No.3 轴联器在 5 次高速启动中损坏。

## 4. 处置与结果
- 将减速器固定不锈钢螺栓更换为高强螺栓，并重新找正电机—减速器传动轴。
- 修复后振动趋于稳定并低于高振动跳闸值（原文 No.2 <4.2 mm/s、No.3 <3.3 mm/s 仅作事件记录，不套用）。
- 结论：高振动跳闸由减速器固定螺栓紧固力不足、减速器歪斜和轴对中不良共同造成；高强螺栓更换并找正后，振动稳定在限值以下。

## 5. 与 Marley NC 手册的对应与不套用
- 可旁证 `cooling-tower-marley-nc-fan-drive-vibration` c1 / `31-r3`（螺栓和帽螺栓松动）：原文明确“the bolt tightening forces for fixing the gear reducer are not as strong as the rotating force of the cooling fan for many high speed starts”，减速器固定螺栓紧固力不足导致减速器歪斜和高振动；处置为更换高强螺栓并复紧。仅作跨品牌、无型号弱旁证。
- 可旁证 `cooling-tower-marley-nc-fan-drive-vibration` c2 / `31-r4`（传动轴失衡或者轴联器磨损）：原文明确“Each shaft coupling was misaligned and the rubber bushings for the shaft coupling were damaged. The wall of the No. 3 coupling connection bolt holes was worn.”；处置含重新找正电机与减速器轴。仅作轴联器不对中/缓冲套损坏/螺栓孔磨损机理旁证，不将原文归为“传动轴失衡”或“联轴器磨损”的数值结论。
- 不挂 `31-r6`（减速器轴承磨损）、`31-r7`（马达失衡）、`31-r8`（减速器轴弯曲）：原文未拆检轴承、未单独做电机空转平衡、未报告减速器轴弯曲测量。
- 不挂 `31-r9`/`31-r10`（风扇碰擦风筒、叶片夹紧螺栓）：原文未写叶片碰擦风筒或叶片夹紧螺栓松动。
- 不套用：不得把 14.25 mm/s、4.2 mm/s、3.3 mm/s、约 5°、5 次高速启动等数值写成 Marley NC 的振动限值、安装角度或启动次数；原文未写 Marley NC，亦非型号级案例。

## 6. 原文关键句
- “The secondary cooling tower is composed of four cells including a motor, a driving shaft, a gear reducer, a cooling fan, a cooling water distributor, a fill and an eliminator respectively...”
- “When we checked the installation status of each gear reducer, we found that each gear reducer was distorted by an angle of about five degree in the same direction as the fan rotation...”
- “Each shaft coupling was misaligned and the rubber bushings for the shaft coupling were damaged. The wall of the No. 3 coupling connection bolt holes was worn.”
- “The major reason for the high vibration trip of the cooling fan is that the bolt tightening forces for fixing the gear reducer are not as strong as the rotating force of the cooling fan for many high speed starts.”
- “After replacing the stainless steel bolts with high tension steel bolts for fixing the gear reduce, the vibration values were stabilized and maintained below the limit of a high vibration trip.”