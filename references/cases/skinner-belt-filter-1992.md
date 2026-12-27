# 案例：美国 Robert A. Skinner Filtration Plant 带式压滤机——投药不足、滤带张力偏低、挤压跑料导致泥饼湿与固体损失（自来水厂污泥，跨行业弱旁证，非龙粤型号级）

- 作者：George Johnson、George G. Buchanan、Dale D. Newkirk
- 标题：Optimizing Belt Filter Press Dewatering at the Skinner Filtration Plant
- 期刊：Journal of the American Water Works Association（Journal AWWA），1992 年 11 月，第 84 卷第 11 期，47–52 页
- 年份：1992
- 原文 / 全文页：https://sci-hub.st/downloads/2020-07-26/c4/johnson1992.pdf
- 摘录日期：2026-12-27
- 来源性质：同行评议英文技术期刊论文（Journal AWWA）；美国加州大都会水务局（Metropolitan Water District of Southern California, MWD）Robert A. Skinner Filtration Plant 的全规模带式压滤优化试验。
- 备注：对象为 **Robert A. Skinner Filtration Plant**（MWD 下属水厂，处理 Colorado River/State Project 来水，混凝剂主要为铝盐和阳离子聚合物，污泥来自沉淀池与滤池反冲洗水），1985 年投运 **2 台 1.5 m 带宽 Ashbrook-Simon-Hartley 带式压滤机**（设计 750 lb/h 干重/台，进料约 50 gpm、3.4% 固体，带速 6 ft/min，带张力 300–400 psi，出泥约 18%–25% 固体）。这是**自来水厂铝盐/聚合物污泥**，不是市政污水厂污泥，也不是化工废水；原文未写龙粤 DYJ 系列型号；只作带式压滤机的**跨行业、跨品牌弱旁证**，不计龙粤型号级覆盖，不套用其带速、张力、聚合物投加量、泥饼含固率或产量数值。
- 与本轮 7 条零原因的关系：**仅建议挂 `10-r6`、`10-r8`、`10-r10`**。
  - `10-r10`（污泥絮凝效果差）：原文明确“低聚合物投加量（12–15%）时，因投加不足发生絮凝不良；泥饼薄，含固率约 1%；提高投加量后絮凝改善、含固率上升”。对应龙粤 10-r10 中“絮凝液浓度偏低/混合比不正确→絮凝效果差”的弱旁证。
  - `10-r6`（滤饼含水率较高）：原文明确“较低滤带张力时泥饼更厚、更湿；较高张力时更薄、更干但产量下降”，且低投加量时泥饼含固率极低；对应龙粤 10-r6 中“絮凝不充分/滤网张力不够”的弱旁证（原文只比较张力与泥饼含固率，无龙粤张力设定值或含水率目标）。
  - `10-r8`（压滤液或清洗水悬浮物过多）：原文指出 flooding、recycling、extrusion 等固体损失工况通常由进料固体过高、絮凝不良、聚合物过量、张力过大等引起；低投加量絮凝不良时出现泥饼含固率极低、产量降至约 340 lb/h，作者将其解释为 squeeze-out 与 recycling 的物料损失；可作为“絮凝不充分导致滤液/物料带出固体”的机制旁证，但原文没有给出滤液 SS 实测值，也没有“更换滤网”案例。
- 不挂的其他原因：原文未报告电控柜不能通电/不能启动电机（10-r1）、气压表不能调节/气路故障（10-r2）、跑偏限位保护自动停机（10-r3）、轴承损坏导致辊轴不能转动（10-r5）；不能把泵/进料/带速优化试验扩写成龙粤 10-r1、10-r2、10-r3、10-r5。

## 原文摘录

> Belt filter presses were placed into operation at the Robert A. Skinner Filtration Plant in 1985 as part of a renovation of the plant’s sludge-handling processes. Through a series of tests, operational parameters such as solids feed, sludge flow rate, polymer dosage, and belt speed and tension were identified as being critical to belt filter press efficiency and optimization.

> Two 1.5-m, 750 lb/h presses are housed in a 3,000-sq-ft sludge-processing building. ... The Skinner plant complex contains a 240-mgd conventional plant and a second 280-mgd direct filtration plant ... The belt presses are operated on an as-needed basis by rotating-shift operators. ... attaining 18 to 25 percent solids cake.

> Solids-loss press conditions (such as flooding, squeeze-out, recycling, and extrusion) are important observations when describing press operations. Flooding occurs when sludge entering the press spills off the sides, normally caused by excessive influent feed solids or poor flocculation. Recycling occurs when sludge adheres to the upper and lower belts and is recycled, normally caused by excessive polymer dosage and belt tension. Extrusion occurs when sludge is forced through the belt fabric, usually because of poor flocculation and excessive tension.

> Results of the polymer dosage optimization test are shown in Figure 4. ... At low polymer dosages (12 to 15 percent), poor flocculation occurred because of underdosing. The cake was a thin, dry material with a percent solids of roughly 1 percent. Production at this time was ≈340 lb/h (dry weight). As the dosage was increased, flocculation improved and the percent-solids curve started upward.

> Optimized belt tension is primarily dependent on floc characteristics, conditioning, and the belt fabric. Figure 5 shows the test results of varying belt tension. At lower belt tension, the product sludge tended to be thicker and wetter. At higher belt tension, the material tended to be thinner and dryer, forming a higher solids cake but with decreased production. Loss in production at higher belt tension appeared to be caused by greater squeeze-out and solids extrusion through the belt weave.

> Belt speed proved to be a sensitive and unpredictable parameter for percent-solids cake production.

> Results of the belt filter press optimization testing performed at the Skinner plant show that in most cases, production and percent-solids cake are not optimized at the same settings for belt press control parameters.

## 使用边界（非原文）

- **跨行业（自来水厂污泥）**：对象是 MWD 的 Robert A. Skinner Filtration Plant，处理铝盐/聚合物过滤厂污泥；不是市政污水处理厂污泥，也不是龙粤设备。原文未写龙粤 DYJ 型号，只作带式压滤机机制弱旁证，不计型号级覆盖。
- **原文的“dry material / roughly 1 percent”照录**：PDF OCR 文本为“thin, dry material with a percent solids of roughly 1 percent”，语义可能有 OCR/排版问题；本案例不据此改写为“含水率 1%”或“含固率 1%”去套龙粤，只说明低投加量时絮凝差、泥饼含固率极低这一原文结论。
- **试验条件不套用**：2 台 1.5 m Ashbrook-Simon-Hartley、750 lb/h、进料 50 gpm、3.4% 固体、带速 6 ft/min、张力 300–400 psi、聚合物 12–15%/30–36 mg/L、0.13% 溶液、泥饼 18%–25% 固体、产量 500–600 lb/h 等均为 Skinner 水厂参数，不是龙粤手册阈值，不得写入龙粤条目。
- **只到机制/趋势层**：原文是 6 个月的全规模参数试验，不是单次故障的“现象→检查→更换→恢复”记录；低投加量、低张力、挤压跑料的结果是趋势与机理，不能扩写成“龙粤某型号发生同样故障并已修复”。
- **不挂 10-r8 的“滤网透水间隙孔过大”**：原文没有测量或更换滤网孔径，也没有滤液 SS 数据；只能作“絮凝不充分→挤压/跑料/循环→固体损失”的絮凝类旁证，不能证明龙粤 10-r8 的“滤网透水间隙孔过大”原因。
- **不挂其他原因**：原文未报告气压表不能调节（10-r2）、电控柜不能通电（10-r1）、滤网跑偏超限保护停机（10-r3）、轴承损坏导致辊轴不能转动（10-r5）；不能把“带速是敏感参数”扩写成“带速较快导致泥饼湿”的龙粤现场故障记录，也不能把高张力导致产量下降误写成“张力不够”。