# 案例：BJWSA Point South 污水厂以 Grundfos SMART Digital DDA-FCM 解决次氯酸钠析气/气锁（同品牌同系列正面应用，非故障）

- 作者：Grundfos（格兰富）官方案例
- 标题：Solving vapour lock issues at US wastewater treatment plant
- 期刊 / 收录方：Grundfos 官网 “Cases”
- 年份：2022（页面发布日期 2022-05-23）
- 原文：https://www.grundfos.com/us/about-us/cases/solving-vapour-lock-issues-at-us-wastewater-treatment-plant
- 摘录日期：2026-12-28
- 备注：对象为**美国南卡罗来纳州 Beaufort-Jasper Water & Sewer Authority（BJWSA）Point South 污水处理厂**（泻湖式，0.35 MGD；月均流量约 50,000 gal/d，夜间低至 12 gpm）；原系统为两台 0.5 HP 电机驱动机械隔膜泵（带自动脱气液力端，内变频器 + 冲程调节，最大 26.7 gph @150 psi），投加 12.5% 次氯酸钠；因低流量时反复析气/气锁，运行员每天排气、约每 7 天把次氯酸钠从 12.5% 稀释到 6%；改用 Grundfos SMART Digital DDA-FCM（文中提到 Auto Deaeration、Flow Control、AutoFlowAdapt，4-20 mA 信号），先用 6% 试运行一周多，再切回 12.5% 全浓度，经历 37 ℃ 以上夏季，运行数周/秋季/冬季未再发生气锁；化学药剂用量从 6% 时 11 gpd 降至 12.5% 时 2 gpd；UPS 供电从原 15 分钟延长到 45 分钟。原文是**同品牌同系列正面应用案例，不是 DDA 故障/维修案例**：没有 DDA 报警、没有 DDA 部件损坏、没有检查/更换 DDA 失效部件；原文未写 DDA 具体小型号（7.5-16/12-10/17-7/30-4 未写）、未写自动脱气设定、未写 SlowMode。只作 `dosing-pump-grundfos-dda` 同品牌同系列运行背景，**不挂任何 cause_key**，不把“旧机械隔膜泵气锁”写成 DDA 的 `9.2.5` 气泡警告或 `9.2.6` 汽蚀警告，不套用 12.5%、37 ℃、11→2 gpd、15→45 分钟等数值，不折算型号级覆盖。

## 原文摘录

The situation

The BJWSA operates a lagoon style wastewater treatment plant (WWTP) at Point South, South Carolina. The .35 MGD plant was upgraded in 2009 to collect and treat wastewater from the small community of Point South as well as a new planned community designed for 2,500 homes. Due to the recession of 2009, the planned community was put on hold, and to date no homes have been built. As a result, monthly flow to the new plant averages only 50,000 gallons per day, with night-time flows falling to as little as 12 gpm.

The Point South WWTP discharges effluent by pumping to a spray field. The BJWSA's goal is to maintain a 1.5 ppm chlorine residual in the final effluent. During the upgrade of the plant, the contractor installed two ½ HP motor-driven mechanical diaphragm pumps, equipped with an auto-degassing liquid end to dose 12.5 percent sodium hypochlorite. The mechanical diaphragm pumps, equipped with an internal variable frequency drive (VFD) and stroke length adjustment, were sized for up to 26.7 gph at 150 psi. The amount of 12.5 percent hypochlorite required to treat the effluent ranged from a high of 2.5 gph on summer weekends and major rain events to a low of .1 gph during the winter months.

The original pumps worked satisfactorily at higher chemical flow rates but repeatedly vapour locked at lower flows. To manage the problem of off-gassing and the resultant vapour lock, plant personnel were maintaining higher rates of chemical injection than required, and constantly bleeding off the vapours from the pump head during their morning inspection. The degassing device on the pumps failed to evacuate the gas from the pump head. Eventually, plant personnel were forced to cut the sodium hypochlorite concentration from 12.5 percent to 6 percent in order to increase the reliability of the chemical metering pumps. This manual dilution operation had to be done by the plant operator about every 7 days, resulting in increased operational and chemical costs for the BJWSA.

The Grundfos solution

The BJWSA was already familiar with the Grundfos DME dosing pump and digital dosing technology and understood the advantages of digital dosing. Their interest was to go back to using full strength 12.5 percent hypochlorite and avoid the process of diluting the chemical to accommodate the existing pumps. It was agreed to test a Grundfos SMART Digital DDA pump at the WWTP. The pump would be required to follow a 4-20 mA signal from an open channel flow meter installed in the chlorine contact chamber. This was the right opportunity to test the pump's ability to handle off-gassing liquids while operating at low flows.

The DDA pump was powered up and primed using the diluted 6 percent hypochlorite. Dozens of hypochlorite bubbles the size of a dime were seen moving up the clear plastic tubing through the pump head and out the discharge, an assurance that the pump was performing as desired. The Auto Deaeration, Flow Control and AutoFlowAdapt features of the DDA allowed the pump to automatically adjust the speed to remove air bubbles while matching the capacity set point, even with pressure fluctuations in the line. The 4-20 mA input was scaled to match the minimum and maximum flow desired.

The outcome

The BJWSA watched the pump closely for a little over a week and noted that it performed perfectly without experiencing a single incidence of vapour lock. It was then decided to try the DDA on the full strength 12.5 percent solution. After the switch to the full strength chemical, the pump continued to perform without a problem. In the following weeks, coastal South Carolina experienced a very hot summer with temperatures often exceeding 37° C and not often below 32° C. Throughout the hot summer, the autumn and winter, the SMART Digital DDA never experienced a vapour lock problem.

[End of file.]