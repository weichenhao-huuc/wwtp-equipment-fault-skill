# 案例：美国 Plant City 污水厂氧化沟旧潜水搅拌器机械密封反复失效→水进电机腔→电机烧毁，后改 Wilo TR 226（厂商案例，无原故障品牌型号跨品牌弱旁证）

- 来源：Wilo USA 官方案例页 `The City of Plant City Water Reclamation Facility — Oxidation Ditch Mixer Replacement & Installation`
- 原文链接：https://wilo.com/us/en_us/About-Wilo/Case-Studies/The-City-of-Plant-City-Water-Reclamation-Facility/
- 发布方/性质：Wilo 官网客户案例（厂商宣传性案例，非同行评议论文、非采购公告）；页面未显示发布日期，原文提到项目为 `2025 Design-Build equipment upgrade initiative`
- 摘录日期：2026-12-29
- 对象：美国佛罗里达州 Plant City Water Reclamation Facility（10 MGD，峰值流量系数 27 MGD）racetrack 型氧化沟；原用 `legacy competitor submersible mixers`（竞争对手旧潜水搅拌器，**原文未写品牌/型号**）；改造后采用 Wilo-TR 226 低速潜水搅拌器（近 18 台）。
- 故障现象/历史：旧搅拌器虽例行维护，但机械密封系统设计局限导致可靠性问题；因 `recurring mechanical seal failures` 多次返修，多数造成严重电机损坏（`catastrophic motor damage`）；传统设计中机械密封失效常导致水直接进入电机腔，进而烧毁电机。
- 处置：分期改造，标准化替换为 Wilo-TR 226 低速潜水搅拌器（多腔密封系统、行星齿轮驱动、导杆利旧；排空氧化沟后 3 天安装近 18 台）。
- 关键原文：`Plant City’s original competitor mixers were rebuilt multiple times due to recurring mechanical seal failures, in most cases, resulting in catastrophic motor damage.`；`In traditional mixer designs, mechanical seal failure often results in water intrusion directly into the motor chamber.`；`Once the seal failed, it could lead to the motor burning up.`
- 来源 URL：https://wilo.com/us/en_us/About-Wilo/Case-Studies/The-City-of-Plant-City-Water-Reclamation-Facility/

## 对应 KSB Amamix 手册原因（建议挂载）

- **8-r15 `Leakage relay has tripped` / `Moisture in the motor`**（A `Submersible mixer does not generate flow`）：原文明确机械密封失效→水进入电机腔→电机烧毁；可作 8-r15“电机内进水→停运/ overhaul”的跨品牌弱旁证。
- 注意限定：原文只说机械密封失效导致水进电机腔、电机烧毁，**没有写泄漏继电器动作/报警**，也没有写“绕组温度保护动作”；挂载时只能表述为“电机腔进水（Moisture in the motor）”这一半，不得把 8-r15 写成“泄漏继电器跳闸”的现场记录。
- 不挂 8-r5（原文虽为机械密封失效，但未说内部件磨损细节，也没有 B/C/D 现象记录；失败后果是 A 不出流/电机烧毁，8-r5 现象列不含 A）、8-r4（未写叶轮损坏）、8-r11（未写径向轴承）、8-r3（未写叶轮被固体覆盖/密度过高）、8-r2（未写安装位置/流道障碍）、8-r1/8-r6（未写转向）、8-r13（未写液位）。

## 使用边界

- **厂商宣传案例**：Wilo 官方案例用于说明自身产品改造效果，原故障机品牌未写、型号未写、投运年限未写；只能作“机械密封失效→水进电机腔→电机烧毁”的跨品牌弱旁证，**不计型号级覆盖**。
- **跨结构**：原故障机是旧式 competitor submersible mixers，改造机是 Wilo-TR 226 低速潜水搅拌器（行星齿轮驱动、多腔密封）；与 KSB Amamix 直联高速小叶轮、串联双道机械密封结构不同，不套转速、密封级数、功率、尺寸等数值。
- **无日期**：页面未显示发布日期；只写“Wilo USA 官方案例页，项目为 2025 Design-Build equipment upgrade initiative”，不编造发表年份。
- **不写报警动作**：原文未提泄漏传感器/泄漏继电器/热敏电阻，不能写成“泄漏继电器动作”或“定子超温保护动作”。

## 原文摘录

> For years, the facility depended on legacy competitor submersible mixers. Although the units were routinely maintained, design limitations in mechanical sealing systems, used specifically for motor protection functions, and serviceability, continued to create reliability challenges for the Operations & Maintenance Teams.

> Plant City’s original competitor mixers were rebuilt multiple times due to recurring mechanical seal failures, in most cases, resulting in catastrophic motor damage.

> In traditional mixer designs, mechanical seal failure often results in water intrusion directly into the motor chamber. These failures frequently lead to extensive motor damage, increased repair costs, and unplanned equipment downtime, often resulting in major disruptions within the wastewater treatment process. “The seal failures were a big issue,” Bauer said. “Once the seal failed, it could lead to the motor burning up.”

> To overcome these challenges, the City of Plant City specified Wilo-TR 226 low-speed submersible mixers, engineered specifically for wastewater treatment applications, as the basin of design for their 2025 Design-Build equipment upgrade initiative.

> Once the oxidation ditch(es) was drained, the contracting construction crews installed nearly 18 Wilo mixers over a three day period.