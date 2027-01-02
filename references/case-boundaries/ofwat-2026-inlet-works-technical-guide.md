# C3 边界，不挂载、不计覆盖：Ofwat《Wastewater Inlet Works – A Technical Guide》（2026-03，英国水监管机构进水泵站技术指南，无具名 SPIRAC 故障事件）

- 作者/主体：Ofwat（英国水服务经济监管部门，Water Services Regulation Authority）
- 标题：Wastewater Inlet Works – A Technical Guide（March 2026）
- 来源：Ofwat 官网公开 PDF
- 日期：2026-03（PDF 文件名 WwTW-Inlet-Works-Technical-Note_Final.pdf，2026-05 上传）
- 链接：https://www.ofwat.gov.uk/wp-content/uploads/2026/05/WwTW-Inlet-Works-Technical-Note_Final.pdf
- 摘录日期：2027-01-02
- 来源性质：`official_public`（英国政府监管机构公开技术指南）
- 对象：污水处理厂进水泵站（inlet works）通用技术指南，含粗格栅、沉砂、提升泵、液位/流量监测、失效模式、日常维护与翻新改造；未写厂家或型号，未提 SPIRAC / SPIROSEP / Grit Vortex / VGXX。

## 原文摘录

> Grit removal generally follows the screens in preliminary treatment.
> Grit removal is used to remove grit particles (e.g. sand and gravel) that cannot be handled by downstream biological and chemical treatment processes.

> Grit removal can be performed by constant velocity channels, cross-flow detritors or vortex grit traps depending on the hydraulics of the site.

> Vortex-type grit chambers
> • Heavier grit particles spiral downwards toward the centre of the chamber and settle at the bottom, where they drop through a cone into a grit collection hopper.
> • The remaining wastewater exits at the top of the chamber, allowing grit to be separated without interrupting flow.

> Monitoring pumping flow rates, pressure and energy consumption provides insight into pump performance and helps infer asset condition.
> Vibration monitoring can indicate signs of mechanical wear and assess the effectiveness of motors and rotating components.

> Typical BAU activities include:
> • Clearing choked or blinded screens.
> • Cleaning tanks, channels and conveyors to remove debris and grit.
> • Renewing oil and greasing bearings.
> • Repairing or replacing worn minor components (e.g. snapped chains, worn scraper blades).
> • Patch repairs to railings or localised corrosion on scraper bridges.

> Refurbishment restores condition and extends asset life, involving larger interventions than BAU. Typical activities include:
> • Repairing civil structures (e.g. cracks, spalling, concrete degradation).
> • Replacing key MEICA components at end-of-life (e.g. motors, impellers, screen panels, rakes).
> • Overhauling mechanical assemblies (e.g. bearings, gearboxes, screw-pump drives).
> • Cleaning, coating or re-lining surfaces to protect against corrosion and abrasion.

## 四要素核对

- 具体厂/站/机：无。全文是监管机构对污水厂进水泵站的通用技术指南，没有具名厂站、设备位号或任何厂家/型号；不能确认对象为 SPIRAC SPIROSEP VGXX。
- 故障现象：无。只泛述进水泵站失效模式（进水提升泵与格栅堵塞、水力超负荷、溢流等）与常见维护/翻新活动，没有记录某台 Grit Vortex 的振动、过热、跳闸、反转、卡阻、出砂低等故障。
- 检查原因：无。未记录现场检查过程或原因判定，只列通用资产管理建议（状态监测、振动监测、更换老化电机/叶轮、检修轴承/齿轮箱等）。
- 处置结果：无。BAU/Refurbishment 活动是计划性维护类别，不是针对某次故障的处置经过与修后验证。

## 为何不能硬挂

- 监管机构通用技术指南，不是现场故障案例，无四要素；无厂家/型号，不能作为同品牌同型号或同机理弱旁证。
- 原文只泛泛提到叶轮、电机、轴承、齿轮箱等通用部件更换/检修，不能映射到本线 22 条具体原因（如熔断器熔断、电机保护整定错误、齿轮箱缺油卡死、桨叶对中不良、电缆接线错误等）；不得把通用振动监测/更换老化部件建议写成 SPIRAC 的原因、阈值或处置步骤。
- 文中维护/翻新类别不构成故障记录；不进入 faults/unknown-trees，不计案例覆盖。
- 仅留作 C3 审计链，不计案例覆盖，不进入 faults/unknown-trees。