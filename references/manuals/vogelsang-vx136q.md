# Vogelsang VX136Q 旋转凸轮转子泵操作说明书摘录（英文原文 + 项目中文翻译）

- 文档：`Operating Instructions — Rotary Lobe Pump VX136Q`
- 编制 / 发布：`Vogelsang GmbH & Co. KG`（封面、版权页、页脚标明）
- 主源文档号 / 版本：`WBV.PU.002.EN VX136Q V2.0`；封面日期 `2018-01-25`；**74 页**；英文；原版操作说明 `Original operating instructions`。
- 主源 URL：https://www.hurleyengineering.com/hubfs/Vogelsang%20Literature%202025/Operation%20Manuals/vx136q.pdf
- 同版对照副本（仅核对文本，未作主源）：https://envirep.com/wp-content/uploads/2020/12/VX136.pdf（PDF 元数据创建 2021-01-26，内容同为 `WBV.PU.002.EN VX136Q V2.0`）。
- 下载 / 摘录日期：2026-12-30
- 来源性质：原厂完整操作说明书 PDF（Original operating instructions），由美国经销商 Hurley Engineering 网站托管；文件封面、版权页、页脚均标 Vogelsang / VX136Q / `WBV.PU.002.EN VX136Q V2.0`，不是产品样本、报价单或摘要。`hurleyengineering.com` 不是 Vogelsang 官网，故 provenance 记 `third_party_copy`。
- 说明：本文件只摘录项目引用的条文、参数与故障表，非全文。`quote` 一律取 2018 英文主源原文；中文为**项目翻译**，不是官方中文版。`validate.py` 校验的 quote 以本文件英文原文为准。
- 覆盖边界：只收 **Vogelsang VX136Q 旋转凸轮转子泵**，以手册 `WBV.PU.002.EN VX136Q V2.0` 第 3 章规格表及第 10 章故障表（p67–68）为准；规格 70 / 105 / 140 / 210，具体材质、凸轮（转子）材质、轴封（单端面/双端面、干式缓冲腔、冲洗/循环）、缓冲腔、齿轮箱、驱动（电机/液压/PTO/内燃机）及控制配置按铭牌和订单核对。不并入 Vogelsang VX100Q、VX186Q 或其他 VX 系列，也不把本手册故障表套到单螺杆泵、 progressing cavity pump 或离心泵上。

## 1. 产品识别、结构与关键参数

- 封面：`Operating Instructions` / `Rotary Lobe Pump` / `VX136Q`；Issuer `Vogelsang GmbH & Co. KG`；页脚 `WBV.PU.002.EN VX136Q V2.0`。
- 第 1.4 节 Machine versions：可选带/不带泵连接件、带/不带底座、驱动可选电驱/液压/PTO/内燃机、带/不带系统控制。
- 第 4.4 节 Intended use：`The Vogelsang rotary lobe pump (hereafter referred to as "pump" or "machine") is a self-priming positive displacement pump for pumping fluids ranging from water-like to highly viscous (hereafter referred to as "medium").`（自吸正排量泵，输送水状到高黏度介质；介质可化学中性、酸性或碱性，可含固体颗粒和/或气体）。不得用于潜在爆炸性环境、汽蚀工况，或未经卫生要求确认的食品行业。
- 第 3 章 VX136Q 规格表（p11）：最高转速 `800 min-1`；规格 70/105/140/210 的理论排量 `1.29/1.93/2.58/3.87 l`，理论流量 `1032/1544/2064/3096 l/min`（`62/93/124/186 m3/h`），最大压差 `10/10/8/5 bar`（仅适用于短时运行；连续运行需联系厂家服务部门），理论转矩 `240/355/390/395 Nm`（按最大压差和水、NBR 凸轮设计）；最大自由通径 `Ø 40 mm`。
- 第 3 章材料限制：FPM 凸轮最大压差 `6 bar`；Duronit 盒式机械密封最大 `10 bar`；钢/不锈钢凸轮需咨询厂家服务。高黏度介质须按黏度降低转速，防止吸入侧断流/汽蚀。
- 第 3.1 节凸轮材质温度上限（照录，不与高背压叠加套用）：NBR/NBR 白/SBR/EPDM-SL/EPDM-AL/EPDM 白/PUR/CSM/FPM 多为 `80 °C`（SBR `60 °C`、PU/Werobust `50 °C`），1.4571/C45 钢凸轮 `150 °C`、注释 `200 °C*`；带 `*` 注明高差压与高温组合须咨询 Vogelsang。第 3.1 节明确 NBR/SL 适用于 `Sewage sludge`（污泥），但实际污泥含固率/磨蚀性/温度与所选凸轮材质必须按铭牌和订单核对。
- 第 4.5 节安全警示：维护、打开盖板/拆连接件和排故前，必须停机并防止再次启动（`Before starting maintenance and repair work (opening covers, disassembling connectors) and before troubleshooting, switch the machine off and secure it against being switched on again.`）；超过最大压差可能导致零件爆裂、介质高压喷出；介质温度 `>60 °C` 或干运转会使泵壳/管路很热；严禁干运转，应设温度/液位/流量等干转保护；有冻裂风险时排空泵并按手册重新灌液。
- 第 4.6.2 节：电驱附近必须设维护/检修开关，能切断电源并锁定在 OFF 位（如挂锁）；第 7 章启动检查表强调正排量泵绝不能在封闭管路中运行（`Positive displacement pumps must never be operated in a sealed pipe.`），启动前确认进出口管路接通、泵已灌液、放空阀关闭、联轴器/皮带张紧与旋向正确、缓冲腔与齿轮箱液位正常。
- 第 8.5 节齿轮箱：齿轮油量 `2 litres`；每 `500` 运行小时（至少每 3 个月）检查并补油至检查口，首次运行 `20` 小时后换油，之后每 `2000` 运行小时换油；缓冲/淬冷液与齿轮油同周期更换。第 8.1 节：缓冲腔压力须先泄压再维护，拆堵头/盖时介质可能高压喷出。
- 手册未给出统一的振动烈度报警值、轴承温度停机值、电机绝缘电阻值或变频器参数；这些不得用其他品牌/系列数值推算，现场按 CJJ 60、铭牌和随机文件执行。

## 2. 第 10 章 Troubleshooting 原文与项目翻译

### 2.1 章节说明与安全入口

- 第 10.1 节现象→原因代码对照（p67）：16 个现象，原因代码 A–W；第 10.2 节 Help 表（p67–68）按 A–W 代码列可能原因/可能处置/参见章节。
- 第 10.2 节表头：`Possible cause` / `Possible remedy` / `Observe notices and safety notes -> Chapter`。
- 第 4.5、7、8 章安全警示同样适用于排故：排故前先停机、断电（电驱）并挂牌上锁，确认旋转凸轮停稳；带压介质/缓冲腔先泄压；不得在封闭出口或堵塞状态下运行容积泵；拆开泵盖前按手册要求隔离介质、泄压并穿戴防护用品。

### 2.2 第 10.1 节 现象 → 原因代码（p67，逐条照录）

| 现象（英文原文） | 现象（项目中文翻译） | 原因代码（原文） |
|---|---|---|
| `No pump delivery` | 泵无输送量/不出料 | `A, B, D, E, G, J, R` |
| `Pump stops after start` | 泵启动后随即停机 | `J, K, M, R, S, V` |
| `Intake flow breaks away after start` | 启动后吸入流中断/断流 | `D, E, G, S, V` |
| `Irregular pump delivery` | 泵输送量不稳定/脉动异常 | `D, E, G, J` |
| `Capacity too low` | 输送能力/流量过低 | `D, G, J, R, S, T, U` |
| `Pump blocked` | 泵卡死/堵塞 | `C, F, J, K, M, R, U, V` |
| `Power consumption too high` | 功耗/电流过高 | `C, M, R, S, V` |
| `Drive belt slips` | 驱动皮带打滑 | `F, H, M, R, S` |
| `Leakage on the pump` | 泵体泄漏 | `C, R, U` |
| `Pressure and level variations in the buffer chamber` | 缓冲腔压力/液位波动 | `O, U, V, W` |
| `Leakage at the mechanical seal` | 机械密封处泄漏 | `P, W` |
| `Extreme pressure and level changes in the buffer chamber` | 缓冲腔压力/液位剧烈变化 | `P` |
| `With a dry buffer chamber: buffer chamber tank more than half full` | 干式缓冲腔配置下：缓冲腔液罐超过半满 | `Q` |
| `Pump too hot` | 泵体过热 | `A, C, M, N, R, S, U` |
| `Motor too hot` | 电机过热 | `C, K, L, M, R, S, V` |
| `Noises & vibrations` | 噪声与振动 | `C, D, E, F, G, I, J, K, M, N, R, S` |

### 2.3 第 10.2 节 Help 表 原因/处置（逐行照录，p67–68）

| 行号 | 代码 | 可能原因（英文原文） | 原因中文翻译（项目翻译） | 可能处置（英文原文） | 参见章节（原文） |
|---:|:---:|---|---|---|---|
| 1 | A | `Pump is not priming` | 泵未灌液/未建立吸入 | `Fill the pump with fluid.` |  |
| 2 | B | `Incorrect direction of rotation` | 旋向错误 | `Change the pump's direction of rotation.` | `"Flow direction"` |
| 3 | C | `Pipe causing pump housing warping` | 管路使泵壳变形/受附加应力 | `Check the orientation of the pipe to the pump. If necessary, provide a compensator or secure the pipe.` | `"Installation in pipes"` |
| 4 | D | `Leakage in the suction pipe` | 吸入管路泄漏 | `Check the suction-side pipe system for leakage.` |  |
| 5 | D | `Gas formation` | 吸入侧气体积聚/气体析出 | `Vent the suction pipe and pump chamber, top up fluid.` |  |
| 6 | E | `Suction pipe clogged` | 吸入管路堵塞 | `Check the free flow of the pipe system on the suction side.` |  |
| 7 | F | `Foreign matter in medium` | 介质中混入异物 | `Clean the pump unit. Install strainer in the suction pipe.` |  |
| 8 | G | `NPSHa too low (medium evaporates during feeding)` | 有效汽蚀余量 NPSHa 过低（输送中介质汽化） | `Increase the suction pipe diameter, shorten the suction pipe length, simplify suction pipe assembly, reduce the suction height, reduce the speed, adjust the medium temperature.` | `"Installation in pipes"` |
| 9 | H | `Belt tension too low` | 皮带张紧力不足 | `Tighten in accordance with manufacturer's specifications.` | `"Base, support surface for machine"` |
| 10 | I | `Coupling not correctly aligned` | 联轴器对中不良 | `Check the orientation and align according to manufacturer's specifications if necessary.` |  |
| 11 | J | `Belt drive slips` | 皮带传动打滑 | `Tighten in accordance with manufacturer's specifications.` | `"Base, support surface for machine"` |
| 12 | K | `Faulty electrical connection` | 电气接线/供电故障 | `Check electrical equipment.` | `"Drive"` |
| 13 | K | `Error in the hydraulic system` | 液压系统故障（液压驱动配置） | `Check the hydraulics.` | `"Drive"` |
| 14 | L | `Motor speed too low during variable frequency drive operation` | 变频运行时电机转速过低 | `Install external fan, increase motor speed.` | `"System control": Variable frequency drive operation` |
| 15 | M | `Stiff running caused by swollen lobe elastomer` | 凸轮弹性体溶胀导致转动发涩/卡滞 | `Check the medium resistance of the lobe elastomer.` | `"Specifications": Material description for rotary lobes` |
| 16 | M | `Stiff running caused by accumulation of solid matter in the gaps` | 间隙内固体物积聚导致转动发涩/卡滞 | `Clean pump chamber; increase the gaps -> Chapter "Reducing the starting torque"; adjust the drive.` | `"Repair", "Drive"` |
| 17 | N | `Oil level in the gearbox is not OK` | 齿轮箱油位异常 | `-> Chapter "Gearbox"` | `"Maintenance"` |
| 18 | O | `Operation-related fluctuations in buffer chamber` | 运行相关的缓冲腔正常波动 | `-> Chapter "Buffer chamber"` | `"Maintenance"` |
| 19 | P | `Mechanical seal damage` | 机械密封损坏 | `Change the mechanical seal, -> Chapter "Cartridge mechanical seal change"` | `"Repair"` |
| 20 | P | `Faulty repair of the mechanical seal` | 机械密封维修/安装不当 | `Change the mechanical seal, -> Chapter "Cartridge mechanical seal change"` | `"Repair"` |
| 21 | P | `Buffer fluid tank leaking` | 缓冲液罐/储液罐泄漏 | `Check buffer fluid tank for leaks.` | `"Maintenance"` |
| 22 | Q | `Seal leaking` | 轴封泄漏（干式缓冲腔配置） | `-> Chapter "Dry buffer chamber"` | `"Maintenance"` |
| 23 | R | `Differential pressure too high` | 压差过高 | `Reduce differential pressure.` | `"Specifications"` |
| 24 | S | `Medium viscosity above the nominal value` | 介质黏度高于额定值 | `Reduce speed. Increase medium temperature.` | `"Intended use"` |
| 25 | T | `Medium viscosity below the nominal value` | 介质黏度低于额定值 | `Increase speed, decrease medium temperature, replace wear parts.` | `"Repair"` |
| 26 | T | `Gaps too large` | 间隙过大 | `Reduce gaps -> Chapter "Reducing the starting torque" but with the procedure reversed` | `"Maintenance"` |
| 27 | U | `Medium temperature above the nominal value` | 介质温度高于额定值 | `Reduce medium temperature.` | `"Intended use", "Specifications": Material description for rotary lobes` |
| 28 | V | `Medium temperature below the nominal value` | 介质温度低于额定值 | `Increase medium temperature (after consulting Vogelsang).` |  |
| 29 | W | `Mechanical seal elements not in the best position` | 机械密封元件未处于最佳位置 | `Pressurise the buffer chamber once with the max. permissible buffer chamber pressure (tank pressure) (single mechanical seal: 5 bar, double mechanical seal: 10 bar). Then restore the design pressure.`（表内另给两步：先在不加压状态投运缓冲腔并观察液位/压力，再调整罐压高于设计压力；单端面机械密封最大 `5 bar`、双端面 `10 bar`） | `"Buffer chamber" "Pressurisable buffer fluid tank"` |

- 行号规则：本表按第 10.2 节 Help 表自上而下编号为 `r1–r29`，cause_key 记为 `10.2-r<行号>`；同一代码（D/K/M/P/T）下有多条不同原因行时按行分别编号，不合并。第 10.1 节一个现象对应多个代码时，分别进入对应现象条目，但同一原因行的 quote、代码和物理含义保持一致。
- 表内“after consulting Vogelsang”的处理：V 行要求升温前先咨询 Vogelsang，现场不得自行大幅升温或越过凸轮材质温度上限。W 行的缓冲腔加压步骤须按所配单/双端面机械密封和随机资料执行，不得把 `5 bar/10 bar` 当成所有配置通用值。