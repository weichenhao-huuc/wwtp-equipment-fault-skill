# C3 边界，不挂载、不计覆盖：美国 Erie 水厂 Amiad 自动自清洗过滤器长期运行与少量维修（异系列/无具体型号/无故障四要素）

- 作者：Water & Wastes Digest（WWD）案例报道，未署个人作者；文中引述 Town of Erie Water 首席水厂操作员 Joe Kleffner
- 标题：Efficient Filtration
- 发布日期：2009-10-23
- 原文 URL：https://www.wwdmag.com/case-studies/article/10977241/efficient-filtration
- 摘录日期：2027-01-02
- 来源性质：水行业媒体 Water & Wastes Digest 公开案例报道（`industry_media`）
- 对象：美国科罗拉多州 Town of Erie 的 Lynn R. Morgan Water Treatment Plant（饮用水厂，4 mgd 起建、扩至 6 mgd，另 Carter Lake 管线使总处理能力 9.9 mgd、峰值 >12 mgd）；使用 Amiad 自动自清洗筛网过滤器（300 micron，原文未给型号）及 Amiad EBS screen filter（500 micron，链接指向 EBS 系列）。原文未写 Filtomat M100，也未写 M104XLP/M106XLP/M108LP/M110P；跨系列、无具体型号，且为饮用水厂而非市政污水处理厂。

## 原文摘录

> The original 2000 system utilizes the system’s three raw water pumps to deliver the clarified water to its own Amiad automatic self-cleaning screen filter, which captures suspended solids down to 300 microns in size, though Kleffner pointed out they have proven versatile enough to handle even the raw incoming water when the clarifier is down.

> Water from high-elevation Carter Lake, which contains less algae, is gravity fed, pressure regulated and directed to another Amiad EBS screen filter with a 500-micron screen before it undergoes microfiltration.

> Periodic maintenance has been simple, Kleffner said. “The service of Inman Interwest’s crew has been awesome,” he noted. The need for service calls on the Amiad filters has been minimal over the past nine years, he added. In fact, a team from Inman Interwest in Denver and Amiad’s U.S. office in California traveled to Erie to produce a training video on filter maintenance, which has allowed Kleffner and his team to handle their own repairs with ease.

> “We’ve only had to replace a few solenoid valves and a couple of O rings on top,” Kleffner said. “We put packing in instead of O rings a couple of years ago, and it’s been fine ever since.”

## 对象判断

- 案例主体是 Town of Erie 的饮用水处理厂多级过滤系统：Amiad 自动自清洗筛网过滤器（300 micron）与 Amiad EBS 筛网过滤器（500 micron），以及后段 Memcor/Siemens 浸没式 MF 膜系统；报道重点是过滤配置、节水和运行维护体会，不是 Amiad 过滤器的故障检修。
- 原文唯一涉及维修的句子是“9 年里只需更换几个电磁阀和顶部几个 O 型圈；几年前把 O 型圈换成填料后一直正常”。原文没有写故障发生时间、故障现象（如不冲洗、转子腔压力过高、压差高、断流、控制器报警等）、检查过程、原因诊断或更换后的验证结果。
- 电磁阀/O 型圈只是部件名称，不能据此推断属于 `Controller malfunction`（16-r8）、`The filter does not flush`（16-r1/r2）或任何其他原因；手册 16-r8 仅指向 AMC 控制器操作手册 910101-000499，本报道连控制器型号都未给出。

## 为何不能硬挂 / 借用边界

- **异系列、无具体型号**：原文只写 Amiad automatic self-cleaning screen filter 和 Amiad EBS screen filter，未写 Filtomat M100 或 M104XLP/M106XLP/M108LP/M110P；不能计作同系列/同型号覆盖。
- **无故障四要素**：没有故障现象、没有检查/诊断原因、没有维修处置结果；仅“更换几个电磁阀和几个 O 型圈”的概括性维护叙述，不满足四要素，不能硬挂 `16-r1`–`16-r8` 中任何一条。
- **场景/数值不套用**：Town of Erie 为饮用水厂（不是市政污水厂）；300/500 micron、4/6/9.9/12 mgd、9 年、7 psi、20 秒、50 ft/s、<1% 水量等均为该报道数值，不写入 Amiad M100 条目阈值，也不证明污水场景。
- **仅作 C3 边界保留**：用于证明公开渠道存在 Amiad 自动自清洗过滤器的长期运行/少量部件更换报道，但无 M100 型号与故障四要素；不进入任何 fault YAML，不计覆盖。

## 四要素核对

- 具体厂/站/机：部分（Town of Erie Lynn R. Morgan Water Treatment Plant 具名；Amiad 自动自清洗筛网过滤器 + Amiad EBS 筛网过滤器，但无具体型号，且非 M100、非污水厂）。
- 故障现象：无（原文无过滤器故障描述；仅称 9 年服务需求很少、更换过几个电磁阀和 O 型圈）。
- 检查原因：无（无故障检查与原因诊断）。
- 处置结果：无故障处置验证结果（只有概括性部件更换和“一直正常”的运行评价）。
- 结论：异系列/无型号且无故障四要素，只能作 C3 边界，不挂载。
