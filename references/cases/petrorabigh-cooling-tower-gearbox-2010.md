# 案例：沙特 PetroRabigh 冷却塔 Sumitomo SFC-070 齿轮箱——内部噪音、振动、小齿轮背隙过大，拆检见中间轴顶部小推力滚子轴承严重损坏

- 案例 id：`petrorabigh-cooling-tower-gearbox-2010`
- 作者：Abdulrahman AlKhowaiter（Machinery Consultant）
- 标题：PetroRabigh Cooling Tower Gearboxes Failures Study & Reliability Upgrades
- 载体/日期：CSD Saudi Aramco Report，2010-05-07（7 页技术报告 + 附件；第三方文档站 pdfcoffee 转载，上传者 El Kojack）
- 年份：2010
- 原文 URL：https://pdfcoffee.com/failure-analisys-pdf-free.html
- 抓取日期：2026-12-29
- 来源性质：企业技术报告（沙特阿美 CSD 报告，署名作者；第三方文档站 pdfcoffee 公开转载；非期刊、非同行评议）
- 来源级别：L2 公开案例，**跨品牌、跨型号（Sumitomo SFC-070 冷却塔齿轮箱）弱旁证；不计 Marley NC 型号级覆盖**
- 对象边界：沙特 PetroRabigh 炼化厂冷却塔群，约 50 台冷却风机齿轮箱，Sumitomo SFC-070，185 kW，低速输出约 120 rpm，电机约 1750 rpm；投运约 1.5 年。非 Marley NC 铸铁减速机，原文未写冷却塔/风机品牌。

## 1. 设备与场景
- PetroRabigh 装置区多座冷却塔共约 50 台冷却风机齿轮箱；型号 Sumitomo Heavy Industries SFC-070，额定 185 kW，双级斜齿/螺旋锥齿传动，滚动轴承，EP-320 油浴润滑。
- 投运约 1.5 年后，一个月内 6 台齿轮箱因内部噪音大、振动、小齿轮背隙过大被拆下，为投运以来首次记录故障。

## 2. 故障现象
- 拆下的 6 台齿轮箱均出现高处可听的内部噪音（high internal noise）、振动（vibration）和小齿轮背隙过大（excess pinion backlash）。
- 现场同塔结构振动约 0.12 inch/s rms，电机径向/轴向振动也低（约 0.12 inch/s rms 最大），说明塔体结构、风机平衡和电机—齿轮箱对中良好。
- 拆下齿轮箱的油位/油色正常，管路设置正确；电机—齿轮箱联轴器间隔套为轻质碳纤维增强复合材料，橡胶垫套联轴器状态良好，5 台现场检查未见弯曲间隔套、腐蚀轮毂或磨损橡胶套。

## 3. 检查/原因
- 拆解 3 台齿轮箱：所有被拆检齿轮箱中间轴顶部的小推力滚子轴承（small roller thrust bearing on top of intermediate shaft）均严重损坏。
- 小齿轮齿面磨损/损伤，与配对螺旋齿轮最大接触斑点仅约 60%（低于装配要求的至少 80%），造成齿面过载和表面疲劳；原文归因于工厂装配时中间齿轮轴高度/下轴承座垫片厚度设置错误。
- 一台低速轴下轴承出现剥落/点蚀，两台中间轴上下主调心滚子轴承滚子表面疲劳；原文归因于工厂垫片预紧过大。
- 润滑油污染、缺油、轴承预紧设计、电机/联轴器对中均被排除；报告结论认为过早失效均由制造厂装配错误造成（非设计、安装、维护）。

## 4. 处置与结果/建议
- 按正确装配程序重装/大修齿轮箱，所有齿轮做蓝色接触斑点检查，至少 80% 接触；用压铅法测量并记录轴承预紧垫片；按推荐改用 EP-220 齿轮油；将齿轮箱管路由镀锌钢改为 316 不锈钢法兰连接；可拆除小齿轮轴冷却风扇；修整风机轮毂法兰腐蚀并焊 316 不锈钢环。
- 报告未给整改后连续运行时长。

## 5. 与 Marley NC 手册的对应与不套用
- 可旁证 `cooling-tower-marley-nc-reducer-noise` c1 / `31-r1`（减速器轴承）：原文明确“six gearboxes have been removed due to high internal noise, vibration, and excess pinion backlash”，拆检“On all units, the small roller thrust bearing on top of intermediate shaft is found heavily damaged.”，即减速器内部噪音/振动伴中间轴顶部小推力滚子轴承严重损坏；与手册“减速器噪音—减速器轴承”机理一致。仅作跨品牌、跨型号弱旁证。
- 不挂 `31-r2`（齿轮）：原文确有齿面接触斑点不足/磨损，但 Marley NC 31-r2 已由既有 `sinopec-shanghai-ethylene-sl98-reducer-gear-2012` 覆盖，本轮不重复挂载，也不改动既有引用。
- 不挂 `31-r3`（螺栓和帽螺栓松动）：原文明确冷却塔结构振动低、电机/齿轮箱对中良好、联轴器状态良好，无螺栓松动证据。
- 不挂 `31-r4`（传动轴失衡或轴联器磨损）：原文检查的联轴器橡胶套、间隔套、轮毂均良好；未报告传动轴失衡或联轴器磨损。
- 不挂 `31-r6`（减速器轴承磨损）：原文确有多处轴承损坏，但既有 `aux-sable-cooling-tower-motor-reducer-bearing-2008` 已覆盖 31-r6；且本报告重点是 31-r1 减速器噪音/轴承损坏，不重复挂载。
- 不挂 `31-r7`（马达失衡）、`31-r8`（减速器轴弯曲）：原文电机振动低、联轴器对中良好，未报告电机失衡或减速器轴弯曲。
- 不套用：不得把 185 kW、120 rpm、1750 rpm、60%/80% 接触斑点、EP-220、0.12 inch/s rms 等数值写成 Marley NC 的轴承型号、间隙、油品牌号或振动阈值。

## 6. 原文关键句
- “In the past month, six gearboxes have been removed due to high internal noise, vibration, and excess pinion backlash.”
- “The motor to gearbox coupling spacers are lightweight carbon fiber reinforced composite type, with well designed rubber grommet type coupling hubs, all in good condition.”
- “On all units, the small roller thrust bearing on top of intermediate shaft is found heavily damaged.”
- “On all units, the pinion gear teeth are worn out and damaged with only 60% maximum contact with mating spiral helical gear.”
- “Detailed analysis of several machines and field installation led to the conclusion that the failures are not design, installation, or maintenance related. The premature failures are all due to manufacturer assembly errors.”