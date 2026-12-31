# 案例：美国 Waterford 3 干式冷却塔 4B 风机——部分螺纹螺栓安装不当致松动、叶片断裂

- 案例 id：`waterford3-dry-cooling-tower-fan-bolt-1988`
- 作者：R. F. Burski（Louisiana Power and Light Company，Nuclear Safety & Regulatory Affairs，Acting Manager）
- 标题：LP&L Response to Violation No. 8725-01（NRC Inspection Report 87-25，Waterford 3 SES，Docket No. 50-382）
- 来源：U.S. Nuclear Regulatory Commission 公开检查报告附件，1988-01-29（NRC ADAMS ML20148R237）
- 年份：1988
- 原文 URL：https://www.nrc.gov/docs/ML2014/ML20148R237.pdf
- 抓取日期：2026-12-29
- 来源性质：核监管机构公开检查报告/持证者回复（官方文件；具体电厂、风机编号、螺栓缺陷与纠正措施）
- 来源级别：L2 公开案例，**跨品牌、跨结构（干式冷却塔 Hudson Products 风机）弱旁证；不计 Marley NC 型号级覆盖**
- 对象边界：美国路易斯安那州 Waterford 3 SES 干式冷却塔（Dry Cooling Tower）Fan 4B，风机厂为 Hudson Products Corp.；非 Marley NC 钢结构开式蒸发冷却塔，原文未写风机型号。

## 1. 设备与场景
- Waterford 3 SES 干式冷却塔 Fan 4B；风机叶片通过轮毂（hub）固定，螺栓穿过锁紧螺母、穿过轮毂并锚入另一侧叶片。
- 1983 年维修时在轮毂中安装了部分螺纹螺栓（partially threaded bolts），1987 年 11 月发生一片叶片失效；更换叶片时又安装了同类错误螺栓。

## 2. 故障现象
- 1987 年 11 月 Dry Cooling Tower Fan 4B 一片风机叶片失效（failure of one blade）。
- NRC 检查报告认定违反设计控制要求（Violation No. 8725-01）。

## 3. 检查/原因
- 部分螺纹螺栓在维护中安装不当：螺栓螺纹部分穿过锁紧螺母并顶在锁紧螺母上，同时锚入另一侧风机叶片；技术手册未规定螺纹啮合长度。
- 风机厂 Hudson Products Corp. 被联系；原文明确涉及“the loosening of the bolts and subsequent fan failure”，即螺栓松动并随后导致风机叶片失效。
- 检查 Fan 4B 发现 6 根部分螺纹螺栓；其余风机未发现部分螺纹螺栓。

## 4. 处置与结果
- 工作授权 WA #01006572 将 Fan 4B 全部 24 根螺栓更换为全螺纹螺栓。
- 按风机厂建议在螺栓与锁紧螺母组件中增加锁紧垫圈（lock washer），确保锁紧螺母保持紧固；同时修订技术手册，要求今后只用全螺纹螺栓并加锁紧垫圈。
- 1988 年 1 月 29 日回复称已完成合规检查，并计划 1988 年 4 月 1 日前完成 A 列塔改造。

## 5. 与 Marley NC 手册的对应与不套用
- 可旁证 `cooling-tower-marley-nc-fan-noise` c2 / `31-r10`（叶片的夹紧螺栓松动）：原文明确“partially threaded bolts were inappropriately installed in the hub... resulting in the failure of one blade”“the loosening of the bolts and subsequent fan failure”，即叶片固定螺栓松动/失效→叶片失效；手册该行“检查并拧紧各螺栓”，同属叶片固定螺栓失效机理。**限制**：原文是叶片固定螺栓松动导致叶片断裂/失效，并未记录“风扇噪音”，且为干式冷却塔空冷风机、非 Marley NC 开式塔，仅作极低置信机理旁证。
- 不挂 `31-r9`（风扇叶片碰擦风筒内壁）：原文未写叶片碰擦风筒。
- 不挂 `31-r3`（螺栓和帽螺栓松动）：原文螺栓为风机叶片轮毂固定螺栓，不是减速器/电机/支撑的地脚或帽螺栓松动，且无振动测量，不挂。
- 不挂 `31-r4`（传动轴失衡或轴联器磨损）、`31-r8`（减速器轴弯曲）：原文未写传动轴/联轴器/减速器轴。
- 不挂 `30-r13`（风扇碰擦到风扇网）：原文未写风扇网或碰擦。
- 不套用：不得把 24 根、6 根、1983/1987/1988 等写成 Marley NC 螺栓数量、更换周期或检查年限。

## 6. 原文关键句
- “Contrary to the above, partially threaded bolts were inappropriately installed in the hub of Dry Cooling Tower Fan 4B in 1983, resulting in the failure of one blade in November 1987.”
- “On Fan 4B six partially threaded bolts were found. Work Authorization (WA #01006572) replaced all twenty-four bolts on Fan 4B with fully threaded bolts.”
- “Hudson Products Corp., the fan manufacturer, was contacted regarding the loosening of the bolts and subsequent fan failure.”
- “At their suggestion, the bolt and lock nut assembly was modified by the inclusion of a lock washer to insure that the lock nut remains tight, decreasing the probability of fan failure in the future.”