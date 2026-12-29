# 案例：俄罗斯新沃罗涅日二期核电 1 号机组冷却塔填料碳酸盐沉积——水化学指标偏差致换热与透风性下降

- 案例 id：`novovoronezh-npp-cooling-tower-deposits-2020`
- 作者：Vladimir P. Povarov、Dmitry B. Statsura、Dmitry Ye. Usachev
- 标题：Operating of the service water supply system at the Novovoronezh NPP II
- 期刊：Nuclear Energy and Technology, 2020, 6(4): 253–260
- DOI：10.3897/nucet.6.60461
- 发表时间：2020-11-20
- 原文 URL：https://zenodo.org/records/4294451/files/NUCET_article_60461.pdf?download=1
- 抓取日期：2026-12-29
- 来源性质：公开同行评议期刊论文（Nuclear Energy and Technology，开放获取；Zenodo 存缴 PDF）
- 来源级别：L2 公开案例，**跨品牌、跨结构（核电厂自然通风冷却塔）弱旁证；不计 Marley NC 型号级覆盖**
- 对象边界：俄罗斯新沃罗涅日二期核电厂 1 号机组（Novovoronezh NPP II-1）厂用水系统自然通风蒸发冷却塔（natural draft evaporative cooling tower，逆流式）；不是机械通风 Marley NC 钢结构塔，原文未写冷却塔品牌/型号。

## 1. 设备与场景
- Novovoronezh NPP II-1 厂用水冷却系统为闭式循环，冷却塔为自然通风蒸发冷却塔，热水经配水系统喷淋至填料，与空气逆流换热。
- 夏季冷却水温度超过设计值，影响厂用水系统性能。

## 2. 故障现象/问题
- 冷却水温度超过设计值，原文指出这反映厂用水系统性能不足。
- 检查发现冷却塔配水系统与填料存在碳酸盐沉积（carbonate deposits），部分区域沉积不均，主要以冷却塔外围扇区为重；同时发现部分喷嘴被防腐涂层脱落的碎片堵塞、部分喷嘴缺失或损坏。

## 3. 检查/原因
- 原文列出导致冷却水温度高于设计值的最重要因素：冷却塔配水系统因水化学指标偏差形成碳酸盐沉积；配水系统出现缺陷；工艺管道和冷却塔配水渠道的设计特点。
- 水化学方面：循环冷却水浓缩（含硬度盐）并脱除 CO2，使水对碳酸钙过饱和，导致换热设备与填料表面沉积；补水—排污方式变化（例如周期性杀菌处理或补水量减少时的偏差）会急剧改变水化学指标。
- 沉积对填料的影响：增加气动阻力、损害空气通透性（impairing its air permeability）；沉积显著时气水接触面积减小、填料膜滴运行方式被破坏，传热效率下降。
- 现场还发现冷却水来流夹带的外来物（防腐涂层脱落片）在 peripheral sectors 沉积并堵塞喷嘴，与设计特点共同加剧沉积。

## 4. 处置与结果
- 对 Novovoronezh NPP II-1 冷却塔配水系统采用振动+气水联合冲击方法清除碳酸盐沉积；原文指出该方法需部分拆装填料，不能视为最优。
- 提出首先应按 RB-002-16 等要求维持冷却塔补水的水化学条件，并继续研究控制碳酸盐沉积速率的策略；原文未给连续运行恢复数据。

## 5. 与 Marley NC 手册的对应与不套用
- 可旁证 `cooling-tower-marley-nc-water-system-scale-debris` c2 / `31-r12`（水处理存在缺陷）：原文明确“the formation of carbonate deposits on the water distribution system of the cooling tower due to deviations in the indicators of the water chemistry conditions”，水化学指标偏差→碳酸盐沉积→冷却水温度超设计值；与手册“水处理存在缺陷”机理一致。仅作跨品牌、跨结构弱旁证。
- 可旁证 `cooling-tower-marley-nc-cold-water-overheat` c5 / `31-r17`（塔内风量不足）：**低置信、跨结构旁证**：原文“The deposits on the cooling tower filler negatively affect its aerodynamic resistance, impairing its air permeability.”，即填料沉积增大气动阻力、损害空气通透性；手册该行修理含“清洗百叶、填料和除水器”，机理同为填料沉积/堵塞影响通风。原文为自然通风塔，未给风机电流/电压、叶片角度或风量实测，不能写成机械通风 Marley NC 的风量不足实测结论，置信低于 31-r12。
- 不挂 `31-r11`（排污不充分）：原文只提“change in makeup-blowdown mode”与“decrease in the consumption of makeup water”可能使水化学指标急剧变化，未判定“排污不充分”或排污阀/排污量不足；不把补水—排污方式变化改写成排污不充分。
- 不挂 `31-r13`（进塔湿球温度超过设计值）、`31-r14`（设计湿球温度过低）、`31-r15`（实际负荷大于设计）、`31-r16`（泵抽量过大）：原文未给出这些原因判定。
- 不套用：不得把 31°C、RB-002-16 指标等数值写成 Marley NC 的运行阈值；原文未写 Marley NC、未给风机型号、未给填料材质或清洗周期。

## 6. 原文关键句
- “The most significant factors leading to an increase in the cooling water temperature above the design values include: • the formation of carbonate deposits on the water distribution system of the cooling tower due to deviations in the indicators of the water chemistry conditions; • the formation of defects in the water distribution system; • the design features of the process pipelines and the water distribution channels of the cooling tower.”
- “The deposits on the cooling tower filler negatively affect its aerodynamic resistance, impairing its air permeability. In addition, with significant deposits, the area of contact between air and water becomes smaller, the filler film-droplet operating mode is disrupted and the efficiency of heat transfer decreases.”
- “A sharp change in the water chemistry indicators is possible with a change in makeup-blowdown mode of the cooling tower bowl, for example, with periodic biocidal treatment of water or with violations due to a decrease in the consumption of makeup water.”
- “At Novovoronezh NPP II-1, the cooling tower water distribution system was cleaned from carbonate deposits by the method of combined vibration and aerohydraulic impact.”