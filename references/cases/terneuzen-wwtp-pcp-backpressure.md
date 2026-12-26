# 案例：荷兰 Scheldestromen 水务局 Terneuzen 污水处理厂螺杆泵定子/转子平均寿命约 2.5 个月——砂粒 + 100 mm 压水管高背压，改用软管泵（跨品牌 L2 旁证）

- 作者：无个人署名；页面发布方 Watson-Marlow Fluid Technology Solutions（WMFTS）
- 标题：Long-life Bredel hose pumps for thickened sludge help to make waste less wasteful
- 收录方 / 来源：Watson-Marlow Fluid Technology Solutions 官网 · Case Study（水与废水行业案例）
- 年份：页面未标注发布日期（未注明；引用时不推断年份）
- 原文：https://www.watson-marlow.com/en-us/water-wastewater/case-studies/long-life-bredel-hose-pumps-thickened-sludge/
- 摘录日期：2026-12-26
- 来源性质：**流体设备厂商（Bredel 软管泵制造商 Watson-Marlow）自行发布的客户案例**，带宣传性质；不是独立第三方检测报告或期刊论文。文中有 Scheldestromen 水务局工作人员 Dimitry Loof（Work Planner）与 Gertjan Dijkers（Process Operator）的署名引语。
- 对象：荷兰 Scheldestromen 水务局（Waterschap Scheldestromen）Terneuzen（泽兰省）污水处理厂，向发酵罐输送 6%～8% 聚合物调质污泥的 **progressive cavity pump（螺杆泵）**；原文未写该螺杆泵品牌、型号、规格。后来改用 Bredel 65 软管泵。
- 故障现象：
  - 螺杆泵定子、转子平均寿命约两个半月（“lasting two and a half months on average for a stator and stator rotor”），一年需更换定子、转子 3～4 次，造成维护停机；
  - 约三个月内，螺杆泵输送能力持续下降，水务局不得不提高泵转速以维持同样流量；当泵运行到其调节范围末端时，无法再吸收工艺波动，导致故障及污泥处理积压。
  - 检查原因：定子、转子因砂粒而严重磨损，造成压力损失、输送能力下降；压水管管径仅 100 mm、输送距离长、有多个直角弯头，管路阻力较高，再叠加 6%～8% 干物质（污泥和砂），使泵承受较高背压，加速磨损。
- 处置与结果：改用 Bredel 65 软管泵（Watson-Marlow 产品）；水务局称软管泵可运行三个月以上才出现输送能力下降；年维护成本较原螺杆泵降低 42%（为该水务局测算，属厂商案例自述）；无需增大压水管管径。
- **挂载建议**：
  - `low-flow` 的 `8-r3`（压力过高）作跨品牌 L2 旁证；
  - `short-stator-life` 的 `8-r3` 作跨品牌 L2 旁证；
  - `short-rotor-life` 的 `8-r3` 作跨品牌 L2 旁证。
  - 理由：原文明确“压水管过小 + 长距离 + 弯头 + 高干物质 → 高背压 → 定子/转子快速磨损”；并明确“输送能力持续下降、需提速维持同样流量、最终故障”。手册 `8-r3` `The pressure is too high.` 在 P3（输送量过小）、P9（定子寿命过短）、P10（转子寿命过短）均有勾选；本案例同时覆盖这三列。需注意：这是高背压/排出压力过高，不是 `8-r14` 吸程过大或 `8-r15` 干转；原文没有写吸入侧问题。
- **不挂其他原因**：原文未写泵干转、吸程过大/汽蚀、含固率过高导致堵塞、介质沉积硬化、定子发脆、轴封泄漏、噪声、电机过载、轴承/万向节损坏等，不挂其他 `8-rN`；`8-r7` “含固率过高并导致堵塞”不挂，原文没有写堵塞，写的是高背压和磨损。
- **跨品牌边界**：对象是荷兰 Terneuzen 污水处理厂的未写品牌/型号螺杆泵，**不是 NETZSCH NEMO NM BY**；只作“高背压（排出压力过高）→ 定子/转子磨损 + 输送能力下降”的跨品牌 L2 旁证；不套用其 2.5 个月寿命、3～4 次/年、100 mm 管径、6%～8% 干物质、42% 维护节省等数值，不折算 NM BY 型号级覆盖。
- **来源偏向**：Watson-Marlow 是 Bredel 软管泵供应商，案例目的是推广软管泵替代螺杆泵；原文对螺杆泵故障原因的描述来自水务局人员署名引语，具体可信，但“42% 节省”等为厂商/客户测算，非独立审计；只作机理旁证，不把“改用软管泵”写成 NM BY 的处置措施。
- **案例边界**：无螺杆泵品牌/型号、无压力实测值、无背压 bar 数、无定子/转子磨损量、无转速/流量记录；只作 L2 旁证。

## 原文摘录（英文原文，照录）

### 背景与故障

> A Bredel 65 hose pump is transferring polymer-thickened sludge of 6 to 8% to tanks for fermentation at Scheldestromen water board’s treatment plant in Terneuzen, Zeeland.

> A progressive cavity pump was proving too costly with a short lifetime for transferring sludge, lasting two and a half months on average for a stator and stator rotor, which resulted in maintenance downtime.

> Dimitry Loof, Work Planner at Scheldestromen water board, said: “It was a consideration between costs and benefits to change pumps, and also a short service life of the progressive cavity pump. We wanted to extend the service life of the pump for this application.”

> Over the course of the three months, the progressive cavity pump’s capacity continued to decline. This meant Scheldestromen water board had to speed up the progressive cavity pump to be able to use the same flow rate. When the pump was running at the end of its range, Scheldestromen water board could no longer absorb fluctuations in the process, resulting in a failure and a backlog in its total sludge processing. flow.

> The progressive cavity pump suffered a lot of wear in the stator and rotor due to sand, which caused pressure loss and the capacity to decrease. To replace a stator and stator rotor cost Scheldestromen water board a total of 3,000 euros (excl. VAT), as well as the time it took staff to do the pump maintenance.

> Scheldestromen water board had to replace the stator and rotor with the progressive cavity pump three or four times per year.

### 原因（水务局人员署名引语）

> Gertjan Dijkers, Process Operator at Scheldestromen water board, said: “The progressive cavity pump’s problems were largely caused by sand and the pressure pipe that was too small. The pressure pipe had a relatively high resistance. This was partly due to the long distance, a number of right-angle bends in the pipe and a relatively small cross-section of the pressure pipe (100 mm). This, in combination with a dry matter content between 6% and 8% (sludge and sand), ensured that the pump had a high back pressure. This caused the pump to wear out quickly.”

### 处置与结果

> Looking for a better performing pump with a longer service life, Scheldestromen water board met with Watson-Marlow Fluid Technology Solutions (WMFTS) to explore how Bredel hose pumps could be a solution. They also contacted another peristaltic pump supplier, a lobe pump manufacturer and a progressive cavity pump manufacturer.

> Dimitry Loof, Work Planner at Scheldestromen water board, said: “We just wanted to be able to run for at least three months with the flow rate that we have to run. We have found that a Bredel hose pump can run for over three months before its capacity starts to decrease. The biggest advantage is that the hose pump simply does what it is supposed to do for over three months.”

> Maintenance costs and labor costs of the progressive cavity pump per year (average taken over six years) were 9,420 euros, according to Scheldestromen water board. Scheldestromen water board calculated it will make 42% savings in annual maintenance costs with the Bredel hose pump, compared to the previous progressive cavity pump.

## 使用边界（非原文）

- **cross-brand**：Terneuzen 污水处理厂的螺杆泵未写品牌/型号；不是 NETZSCH NEMO NM BY。只作跨品牌“高背压（压力过高）→ 定子/转子磨损、输送能力下降”的 L2 旁证，不挂其他 NETZSCH 型号条目。
- **cause_key 对应**：`low-flow` 的 `8-r3`、`short-stator-life` 的 `8-r3`、`short-rotor-life` 的 `8-r3`。`8-r3` 原文 `The pressure is too high.`，在手册 P3/P8/P9/P10 勾选；本案例直接支持 P3（capacity decline）、P9/P10（stator/rotor 平均寿命约 2.5 个月、快速磨损）。不挂 `8-r14`（原文未写吸程过大/汽蚀，写的是压水管/背压）、`8-r15`（未写干转）、`8-r7`（未写含固率过高导致堵塞）。
- **不作为阈值**：2.5 个月、3～4 次/年、100 mm、6%～8%、3,000 欧元、9,420 欧元、42%、可运行 3 个月以上等均为该厂/厂商案例数据，不是 NM BY 的寿命、管径、含固率、维护成本或改造阈值；不得据此推算 NM BY 寿命或选型。
- **不作为处置推荐**：本案例改用软管泵是跨泵型替代，不是 NM BY 的维修措施；手册 `8-r3` Remedy 是“测压对照订货资料，降低压力或更换驱动装置”，不得把“改成 Bredel 软管泵”写成 NM BY 的处置步骤。
- **来源偏向**：Watson-Marlow 为 Bredel 供应商，案例有推广目的；只采用其署名引语所述故障机理，不把“42% 节省”等宣传数据当独立结论。