# 案例：德国 Gelsenkirchen Picksmühlenbach 污水厂 SEEPEX BN 52-6LS 定子/转子磨蚀、流量持续下降——改用 SCT AutoAdjust BN 35-6LAS（同品牌 BN 不同规格/技术升级 L2 旁证）

- 作者 / 发布方：SEEPEX（官方案例研究 `MUNICIPAL WASTE WATER MANAGEMENT GOES DIGITAL`，未署个人作者）
- 标题：`MUNICIPAL WASTE WATER MANAGEMENT GOES DIGITAL`
- 收录方 / 来源：SEEPEX 官网 SCT AutoAdjust 产品页的 Case Study（官方案例）；本轮可读全文为 `zakany.com` 服务器托管的 SEEPEX 英文案例 PDF 镜像
- 年份：案例 PDF 未标注发布日期；文中称新泵于 **2019 年 9 月** 投运（`In September 2019 ... commissioned`）
- 原文 PDF（镜像）：https://www.zakany.com/SEEPEX/assets/pdf/digitalizalodik-a-varosi-szennyvizkezeles-csee-sctaa-picksmu-73.pdf
- 官方案例入口：https://www.seepex.com/en-nam/products/pump-systems/sct-autoadjust/ （页面 `Downloads — Case Study — Municipal Waste Water Management Goes Digital`）
- 摘录日期：2026-12-28
- 来源性质：**SEEPEX 原厂技术升级案例（营销性案例研究）**，由经销商/区域网站镜像；不是独立第三方检测报告，也不是完整故障维修记录。
- 对象：德国盖尔森基兴（Gelsenkirchen）Picksmühlenbach 污水处理厂，运营方 Lippeverband（LV）；处理污泥含固率约 3–4% DS，流量 5–7 m³/h，背压 2–6 bar。原泵为 SEEPEX **BN 52-6LS**（非连续运行）；2019-09 更换为 SCT AutoAdjust **BN 35-6LAS**。
- 故障现象：污泥含磨蚀性成分，输送工况苛刻；原泵定子、转子受磨蚀磨损；恒转速下流量呈持续加速下降。原文：`The stator and rotor, in particular, are subject to abrasive wear. At a constant speed, this becomes noticeable in a steadily accelerating decline in flow rate.`；`Progressive wear of the rotor and stator increasingly reduces the normalized flow, drastically diminishing the pump's efficiency.`
- 检查/原因：原厂案例把原因归为**定子/转子磨蚀磨损**，未给出拆检测量、定子厚度、转子直径、磨损速率或运行小时数；未写介质颗粒尺寸超限，也未写压力异常、电机过热、轴封泄漏、干转或异物。
- 处置与结果：改用带自动定子夹紧的 SCT AutoAdjust BN 35-6LAS；在案例图表中两次自动重新夹紧，每次将规范化流量提高约 20%；改为更小规格泵，无计划停机。原文：`SEEPEX replaced the previous solution with the world's first automated progressive cavity pump – SCT AutoAdjust.`；`Both stator adjustments immediately achieve a boost of 20%.`；`unplanned downtimes did not occur at the plant`。

## 对应 BN 手册原因（建议挂载）

- **8-r15 `Stator/rotor worn.`**（P1、P3、P4、P6）：案例明确“定子与转子磨蚀磨损”，恒转速下流量持续下降（P3 输送能力达不到）；与 r15 的“定/转子磨损 → 输送能力下降”机理直接对应。
- 不挂 8-r20：案例只写污泥含磨蚀性成分（abrasive content），未给含固率/颗粒尺寸超过手册允许值的证据，也未写“含固率/粒径过大”；3–4% DS 只是工况背景，不能当 r20 的证据。
- 不挂 8-r8：案例背压 2–6 bar 只是工况，未写压力头过大或超压。
- 不挂 8-r16/8-r13/8-r24/8-r25：未写万向节、轴承、轴封故障。
- 不挂 8-r9：未写干转。

## 使用边界

- **同品牌 BN 系列、不同规格且为技术升级案例**：旧泵 **BN 52-6LS**、新泵 **BN 35-6LAS** 均不在本 line 的 BN 2-12S–17-12S 覆盖范围；对本 line **不是型号级覆盖**，只作同品牌、同单螺杆结构的跨规格 L2 旁证。
- **厂商营销案例**：来源为 SEEPEX 官方案例，不是独立第三方故障调查；没有拆检数据、磨损量、运行小时数、故障停机记录，也没有 r15 所勾选的 P1/P4/P6 现象；仅作“定/转子磨损 → 流量下降”的机理旁证，不计型号级。
- **不套数值**：3–4% DS、5–7 m³/h、2–6 bar、20% 流量提升、2019-09 等均为该案例/BN 52/35-6L 系列信息，不得写入 BN 2-12S–17-12S 阈值或 confirm 判据。
- **不新增原因**：案例未提出手册之外的新原因，只旁证 r15；不把“SCT AutoAdjust 自动再夹紧”写成普通 BN 2-12S–17-12S 的标配功能。

## 原文摘录

> The Gelsenkirchen Picksmühlenbach wastewater treatment plant of the Lippeverband (LV) is located in the north of the city of Gelsenkirchen and, as part of the municipal water management system, is responsible for treating wastewater for a local population of more than 57,000.

> Within the wastewater treatment plant, sewage sludge with a dry solids content of about 3-4% is conveyed at 5-7 m³/h and with a 2-6 bar back pressure. Due to its abrasive content, conveying the sludge is demanding and wear-intensive for the pumps. So far, a SEEPEX BN 52-6LS pump has been used in non-continuous operation. The stator and rotor, in particular, are subject to abrasive wear. At a constant speed, this becomes noticeable in a steadily accelerating decline in flow rate.

> In order to further increase efficiency and reliability, SEEPEX replaced the previous solution with the world's first automated progressive cavity pump – SCT AutoAdjust. In September 2019, SEEPEX specialists and the operator commissioned the new pump at the Gelsenkirchen Picksmühlenbach wastewater treatment plant.

> Progressive wear of the rotor and stator increasingly reduces the normalized flow, drastically diminishing the pump's efficiency.

> Both stator adjustments immediately achieve a boost of 20%. In the restored optimal operating range, the wear rate drops to a minimum and service life increases.

> Based on the recorded operating data and its analysis with modern algorithms in the SEEPEX Cloud, the operator precisely knows the wear condition of the stator and can easily plan its replacement in advance. As a result, unplanned downtimes did not occur at the plant and service technicians proactively carried out maintenance work with maximum efficiency.

> Installation of BN 35-6LAS including SEEPEX Pump Monitor at the plant.