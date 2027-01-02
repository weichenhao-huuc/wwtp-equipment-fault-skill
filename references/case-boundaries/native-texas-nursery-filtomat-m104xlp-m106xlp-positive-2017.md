# C3 边界，不挂载、不计覆盖：Amiad Filtomat M104XLP/M106XLP 苗圃灌溉正向应用（同型号同系列、无故障四要素）

- 作者：Amiad Water Systems（厂商客户案例，未署名个人作者）
- 标题：Weed Elimination for Large Nursery, USA
- 发布日期：原页未标注发布日期（案例记载 2017-02 安装，数据跨 2016–2017 年）
- 原文 URL：https://au.amiad.com/case-studies/weed-elimination-for-large-nursery-usa/
- 摘录日期：2027-01-02
- 来源性质：Amiad 官网公开厂商客户案例（`manufacturer_article`）
- 对象：美国 Native Texas Nursery（40 英亩苗圃，自备井补水塘作为灌溉水源）；安装 2 台电子控制 Filtomat：M106XLP（较大灌溉线）和 M104XLP（较小灌溉线），过滤精度 130 micron，2017-02 安装。场景为苗圃灌溉，不是市政污水厂/再生水厂，也不是 Amiad Filtomat M100 电子控制版在污水/水处理工艺中的故障事件。

## 原文摘录

> Native Texas Nursery is a 40 acre nursery that provides native plants to Texas garden centers, landscapers, architects, municipalities and other organizations. The water source for their plants is a pond on their property filled by wells.

> The Amiad staff recommended 130 micron filtration in order to remove the weed seeds and to protect the irrigation system from other contaminants from the pond which could clog irrigation sprayers or heads. A Filtomat M106XLP was supplied for the larger system and a M104XLP for the smaller system. Both were supplied with an electronic control system. Each Filtomat filter allows for flow fluctuations and changes in water quality over the seasons. The filters were installed in February of 2017.

> Since the installation of the two filter systems, Native Texas Nursery has had zero incidences of weeds growing along with their native plants. A single staff member is still tasked with checking for weeds for a few hours each week and to control the weed growth around the pond. The reduction in staff alone from the 2016 to 2017 growing season has saved the nursery close to $36,000. This resulted in an ROI in less than one year.

> “We were fighting a losing battle against weed seeds and plugged sprinkler heads for years. We purchased and installed two Filtomat filters last fall and they have paid for themselves – and then some – in labor savings in just one spring. We freed up manpower for other tasks and have seen our weed issues go from plague status to almost non-existent. This is one of the best investments we have made in our facility.”

## 对象判断

- 案例记录的是美国 Native Texas Nursery 在苗圃灌溉系统中安装 2 台 Amiad Filtomat（M106XLP + M104XLP，电子控制版）后的正向应用效果：过滤 130 micron，安装后杂草显著减少、节省人工接近 $36,000、ROI <1 年。
- 原文提到的困难是“weed seeds and plugged sprinkler heads”长期存在，属于灌溉系统未经过滤时的杂草种子和喷头堵塞问题；**不是** Filtomat 过滤器本体发生故障、报警或维修。
- 安装后的描述是正向运行结果（zero incidences of weeds growing），没有过滤器不冲洗、转子腔压力过高、进口压力不足、压差高/粗滤网堵塞、断流或控制器故障等任何故障现象、检查原因、处置过程和维修结果。
- 与手册的 8 条原因行无对应关系：原文无阀门关闭、压差不对、排水管不畅、进口阀未全开、粗滤网堵塞、进口管路堵塞、隔离阀关闭、控制器故障的描述或确认。

## 为何不能硬挂 / 借用边界

- **同型号但无故障四要素**：对象确实是 M106XLP + M104XLP 电子控制版，同线覆盖型号；但原文是厂商正向应用文，不满足“具体厂/站/机 + 故障现象 + 检查原因 + 处置结果”四要素，不能因同型号就硬挂到任何一条 cause。
- **不是故障处理结果**：安装后杂草减少、节省人工和 ROI 是过滤应用收益，不是对某条故障原因的诊断和维修验证；不能挂 `16-r1`–`16-r8` 中任何一条。
- **不套数值/场景**：130 micron、70 PSI、300–400 GPM、200–300 GPM、2 台、40 英亩、$36,000、2017-02 等均为该苗圃项目参数，不写入 Amiad M100 条目阈值或市政污水场景；不把“苗圃灌溉”改写成污水厂应用。
- **仅作 C3 边界保留**：用于证明同型号在公开渠道已有正向应用记录但无故障案例；不进入任何 fault YAML，不计型号级覆盖。

## 四要素核对

- 具体厂/站/机：有（Native Texas Nursery，M106XLP + M104XLP 电子控制版，2 台，2017-02 安装；但为非污水厂苗圃灌溉场景）。
- 故障现象：无（过滤器无故障；原文的“plugged sprinkler heads”是过滤前灌溉喷头问题，不是 Filtomat 本体故障）。
- 检查原因：无（无过滤器故障检查与原因）。
- 处置结果：有正向应用结果（杂草减少、节省人工、ROI <1 年），但不是故障处置结果。
- 结论：同型号正向应用、无故障四要素，只能作 C3 边界，不挂载。
