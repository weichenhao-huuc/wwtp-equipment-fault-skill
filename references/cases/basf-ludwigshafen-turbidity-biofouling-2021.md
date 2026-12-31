# 案例：德国 BASF Ludwigshafen 污水厂 WTW 在线浊度传感器光学窗口生物膜与水垢污染——超声清洗替代机械刮刷（跨品牌、跨结构低置信弱旁证）

- 案例 id：`basf-ludwigshafen-turbidity-biofouling-2021`
- 作者：Xylem Analytics Germany Sales GmbH & Co. KG（WTW；应用报告，未署个人作者）
- 标题：Experiences with ultrasonic cleaning systems for turbidity sensors at BASF's Ludwigshafen wastewater treatment plant
- 来源：Xylem 应用报告 A200712（PDF，4 页，2021-08）
- 年份：2021（版权 2021，文章日期 August 2021）
- 原文 URL：https://amp.xylem.com/asset/c1150ff0-508d-4830-a423-2d95b00eb3f9/Application-Report-Case-Study-Experiences-with-ultrasonic-cleaning-systems.pdf
- 抓取日期：2026-12-31
- 来源性质：厂商应用报告（Xylem/WTW 出品，非期刊、非业主独立报告；具名业主 BASF Ludwigshafen 污水厂与具名型号 WTW VisoTurb 700 IQ / ViSolid 700 IQ）
- 来源级别：L2 公开案例，**跨品牌（WTW，非 Hach）、跨结构（浸没式光学窗口+内置超声清洗，非 TU5x00 小瓶测量室+擦拭器/手动清洗）低置信弱旁证；不计 Hach TU5x00 型号级覆盖**
- 对象边界：德国 BASF Ludwigshafen 污水处理厂总出水、机械二级沉淀后、6 m 深竖井内安装的在线浊度测量点；测试传感器为 WTW VisoTurb 700 IQ（浊度，ISO EN DIN 7027）与 ViSolid 700 IQ（TSS/较锐角度），带内置超声清洗，替换/替代原机械刮刷方案。不是 Hach TU5300 sc/TU5400 sc，也不是饮用水厂低浊度监测。

## 1. 设备与场景

- BASF Ludwigshafen 污水处理厂设计处理量约 600 万人口当量，年处理约 1.2 亿 m³ 污水，以 BASF 生产废水为主，兼接纳少量市政污水。
- 浊度测量用于工艺控制、防止水力冲击超载和早期识别生物系统不稳定；测点位于总出水、机械二级沉淀后 6 m 深竖井。
- 原在线浊度传感器采用机械刮刷（wiper systems）清洁；在 BASF 水质条件下刮刷系统被证明易损、维护量大。

## 2. 故障现象

- 废水组分导致在原本光滑的表面上较快生长生物膜（biological lawn），污染传感器光学测量窗口。
- 废水中石灰/钙质含量高，与生物生长共同形成沉积物/水垢，机械刮刷系统长期无法应对。
- 结果是测量值不可靠（unreliable measured values），并带来很高的人工维护量；实际运行中人员几乎每天都要维护。

## 3. 检查/原因

- 原文将问题归因于：光学测量窗口被生物膜污染，且石灰质沉积与生物生长共同形成机械刮刷无法长期去除的污垢层。
- 原文明确指出：机械刮刷系统对该测量任务“susceptible and maintenance-intensive”（易受影响且维护密集）。
- 这是“光学窗口污染→测量不可靠→清洗/维护”的机理；原文未报告光源故障、电子故障、流量故障、干燥剂故障或校准错误。

## 4. 处置与结果

- 改用带内置超声清洗的 WTW VisoTurb 700 IQ 与 ViSolid 700 IQ 传感器进行测试；超声源集成在传感器内，通过高频振动减少或阻止各类污垢在光学窗口上生长。
- 与需每日清洁的机械刮刷探头相比，VisoTurb 700 IQ 在困难应用中可连续正确测量超过 4 周，此后仍需人工清洁；ViSolid 700 IQ 可超过 6 周无需额外人工清洁。
- 原文称带超声清洗的传感器在该应用中明显更适用（significantly more suitable），光学窗口运行数周后仍保持清洁。
- 原文未给出人工清洁的具体操作步骤、清洁剂、校准周期或 Hach TU5x00 的适配参数。

## 5. 与 Hach TU5x00 手册的对应与不套用

- 可旁证 `turbidity-analyzer-hach-tu5x00` 的 `污染警报` 原因（小瓶或小瓶隔室污染物→清洁或擦干小瓶和小瓶隔室）：原文“the optical measurement windows of the sensors... become contaminated”“unreliable measured values”“manual cleaning of the sensor was also necessary”，与“光学窗口污染→读数不可靠→清洁”机理方向一致。**仅作跨品牌、跨结构低置信弱旁证，不称同型号、同结构，不计型号级覆盖。**
- 不挂 `浊度太高`：原文未报告校准范围不当或超过 1000 FNU 量程。
- 不挂 `低流量`/`无气流`/`高流量`/`泵`/`干燥机`/`湿度 PCB`/`激光`/`测量头打开`/`小瓶安装情况`/`进水` 等任何其他 cause_key：原文未涉及这些故障。
- 不挂 `擦拭器更换`/`清洗模块`：原文的机械刮刷是传感器外部刮刷系统，与 TU5x00 自动清洗单元的擦拭器到期/故障不是同一部件，不硬挂。
- 不套用：不得把 WTW VisoTurb 700 IQ 的超声清洗方式、>4 周/>6 周维护间隔、6 m 安装深度、600 万人口当量、1.2 亿 m³/a 等写成 Hach TU5x00 的规格、清洗周期或维护阈值；不得把“更换为超声清洗传感器”写成 TU5x00 的处置步骤。

## 6. 原文关键句

- “Due to the special composition of the wastewater, an adapted biocenosis, which leads to a faster growth of a biological lawn on otherwise smooth surfaces, can be detected. This has a negative effect on the optical measurement windows of the sensors, as they become contaminated.”
- “Together with the biological growth, deposits form here that cannot be dealt with in the long term using mechanical wiper systems.”
- “A high manual maintenance effort is just as much the consequence as unreliable measured values.”
- “Since the wiper systems proved to be susceptible and maintenance-intensive for the given measurement task, an alternative method for sensor cleaning was sought, ideally without external mechanically moving parts.”
- “Therefore, turbidity and total suspended solid (TSS) sensors from the Xylem brand WTW (VisoTurb® 700 IQ and ViSolid® 700 IQ) with integrated ultrasonic cleaning were used as a test.”
- “the VisoTurb® 700 IQ probe (with turbidity measurement according to ISO EN DIN 7027) was able to measure correctly and without problems for more than four weeks. After that, however, manual cleaning of the sensor was also necessary.”
