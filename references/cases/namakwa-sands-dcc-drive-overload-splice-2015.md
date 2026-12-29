# 南非 Namakwa Sands 双向载料输送带（DCC）驱动过载致胶带接头失效

- 案例 id：`namakwa-sands-dcc-drive-overload-splice-2015`
- 来源：Graham Spriggs（LSL Tekpro）《THE NAMAKWA SANDS DUAL CARRY CONVEYOR (DCC) WHAT WE HAVE LEARNED FROM 13 YEARS OF OPERATION》，Beltcon 18 会议论文 B18-06，Johannesburg，2015-08-05/06，共 14 页
- 页面时间：2015-08
- 原文 URL：https://beltcon.org.za/wp-content/uploads/2024/12/B18-06-Spiggs-The-Namakwa-Sands-Conveyor-Rev-5-gs-.pdf
- 来源性质：国际散料输送会议 Beltcon 18 会议论文（IMHC）
- 来源级别：L2 公开案例，**跨行业、跨品牌、跨带型，弱旁证；不计型号级覆盖**
- 抓取日期：2026-12-29
- 适用设备边界：南非 Namakwa Sands 重矿砂矿双向载料输送带（DCC，双载输送机，ST1250 1050 mm 钢丝绳芯带，后改 ST1600），不是 Martin Sprocket & Gear CEMA 带式输送机；只取“A/B 驱动电机过载→带体过应力→硫化接头失效”的机理旁证，不套长度、带强、驱动功率等数值。

## 1. 设备与场景
- 南非 Namakwa Sands 重矿砂矿 DCC 双向载料输送机（上下分支同时、双向载料，Pretzel 换带结构），由 3.5 km 延长至 4.7 km、再延长至 6.3 km，后续规划 8.9 km；带为 ST1250 1050 mm 钢丝绳芯带（后换 ST1600）。
- 采用多驱动（A/B/C 驱动）和变频软启；运行中发现启动时序/驱动能力与带体张力不匹配。

## 2. 故障现象
- 输送机满载或启动时，A、B 驱动过载，带体被过应力拉伸；尽管按原始设计启动的安全系数足够，仍反复发生胶带硫化接头失效（splice failures）。
- 接头失效形式未在原文细分为抽绳、起泡或边缘开胶。

## 3. 检查/原因
- 原文指出：当输送机满载矿料与尾矿时，矿端 A、B 驱动过载，导致胶带过应力，并因此造成胶带接头失效（splice failures）。
- 原文未给出驱动实测电流、带体张力或接头强度数值；与 C 驱动启动响应迟到等因素共同出现。

## 4. 处置与结果
- 论文提出采用新的 PI 启动控制策略、优化驱动时序和驱动配置，使 A/B 驱动不过载、带体不过应力，以改善接头可靠性。
- 原文为运行经验总结与方案建议，未报告改造后的接头寿命/断接头次数等量化结果。

## 5. 与手册的对应与不套用
- 可旁证机理：驱动能力不足/过载使胶带运行张力超过接头承受能力，硫化接头在过应力下失效，对应 `vulcanized-splice-separation` 的“张力过大”（`72-r10-c13`）。只作 B 级低置信机理旁证。
- 不套用：原文是矿砂 DCC 双向载料钢丝绳芯带，非 Martin CEMA 单载/双向通用带机；不套 3.5/4.7/6.3/8.9 km、ST1250/ST1600、1050 mm 等数值；原文未给接头失效次数或改造后结果，不计型号级覆盖。

## 6. 原文关键句
- “Because of the above, when the conveyor is fully loaded with ROM as well as tails, drives A and B at the plant end are overloaded, and consequently over-stress the belt. This has caused belt splice failures, despite there being adequate safety factor for being started as originally specified.”
- “The C drive however, does not pull its weight until four minutes after the start has been initiated.”
