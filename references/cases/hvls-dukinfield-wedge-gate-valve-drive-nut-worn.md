# 案例：英国 Dukinfield 水厂 PST 3 底部 10" 楔式闸阀操作不动（阀杆与传动螺母螺纹严重磨损）

- 作者/发布机构：HVL Solutions（英国阀门检修服务商；案例研究 PDF，客户为 United Utilities）
- 标题：In-situ overhaul of a 10" wedge gate valve
- 收录方：HVL Solutions 官网 case studies（服务商案例研究，不是期刊，也不是供水企业独立发布的检修报告）
- 年份：PDF 未标注发布日期（不推断年份）
- 原文：https://www.hvlsolutions.co.uk/wp-content/plugins/hvl-website/site/case-studies/dukinfield-united-utilities.pdf
- 摘录日期：2026-12-30
- 备注：对象为英国 United Utilities 的 **Dukinfield Water Treatment Works — PST 3 Bottom Valve**，阀型原文为 `10" wedge gate valve`（10 英寸楔式闸阀），是沉淀池（PST）底部排水/放空阀。原文未写品牌、型号、PN、材质、明杆/暗杆，仅写带 `actuator`（拆检前拆除执行器）；来源未提及 VAG 或 BETA 200，属于**跨品牌、无型号、结构不完全等同（原文未说明阀杆型式及楔板密封结构）的低置信弱旁证**。故障现象为 `Valve reported inoperable`（报告阀门操作不动）；拆检发现阀杆与传动螺母螺纹严重磨损（`Spindle and drive nut threads were severely worn.`）、内部固定环缺失、T 型螺栓严重腐蚀且螺母缺失，闸板及密封面状态良好。处置为更换阀杆（青铜升级 316 不锈钢）、传动螺母、压盖板、填料、螺栓和阀杆延伸段；回装后开关顺畅，2 小时保压未见泄漏。原文没有写故障发展时长、水样/水质、操作扭矩、阀门尺寸以外的参数或更换件具体尺寸。只可借“传动螺母/阀杆螺母螺纹严重磨损→闸阀启闭失效”的机理，作 VAG BETA 200 `8-r1`（关不上—阀杆螺母缺陷）与 `8-r8`（打不开—阀杆螺母缺陷）的低置信弱旁证；不挂 `8-r4`/`8-r7`（原文未说阀杆弯曲/变形，只写螺纹磨损）、不挂 `8-r5`（未说滑动面沉积）、不挂 `8-r9`–`8-r12`（修后 2 小时无泄漏是复装验收结果，原文未报告阀盖或阀杆轴承泄漏）；不套用 316 不锈钢、青铜、10 英寸、2 小时等数值/材质/尺寸，不计型号级覆盖。

## 原文摘录

> CASE STUDY · UNITED UTILITIES
>
> In-situ overhaul of a 10" wedge gate valve
>
> PST 3 Bottom Valve · Dukinfield Water Treatment Works
>
> CLIENT: United Utilities
>
> ASSET: PST 3 Bottom Valve
>
> VALVE TYPE & SIZE: 10" wedge gate valve
>
> PROBLEM: Valve reported inoperable
>
> Solution: In-situ overhaul with reverse-engineered components
>
> The challenge: A critical tank drain valve was inoperable, in a chamber location where removal would mean significant excavation costs.
>
> HVL Solutions were called to Dukinfield Water Treatment Works to assess a valve that had been reported inoperable. The valve sits in a challenging location within the chamber, making it impractical to remove without incurring significant excavation costs. The key objective was to restore the valve's operability without the need for extensive site modifications.
>
> Valve – wedge gate: The valve acts as an outlet to drain the tank when required. Without it, the tank could not be emptied; the alternative is multiple tankers to drain it out, causing maximum disruption and incurring excessive costs.
>
> Our approach: ... Isolate, lock off and remove the actuator. Remove the bonnet bolting. Strip the bonnet and internal components for inspection. Inspect the gate to assess the bronze sealing faces and setting rings for damage. Inspect the holding bracket for the thrust nut.
>
> KEY FINDINGS
>
> Spindle and drive nut threads were severely worn.
>
> Internal retaining collar was not present.
>
> T-bolts heavily corroded and nuts were missing.
>
> Gate and sealing faces were in good condition.
>
> Recommendations / In-situ overhaul: New spindle – upgraded from bronze to 316 stainless steel for improved durability. New drive nut. New gland plate in 316 stainless steel ... New gland packing. Replacement bolting. New spindle extension – upgraded from mild steel to stainless steel ...
>
> The outcome: ... The valve was checked for operability and confirmed to be retaining pressure. Finally, HVL refitted the pedestal and actuator and set the open and closed limits.
>
> TESTING & COMMISSIONING: Gate valve — Open and closed operation — Valve operates smoothly with no issues. Check valve and seals — Check sealing of the valve and gaskets by having the tank refilled — No visible leakage in a 2-hour hold period.

## 边界说明（给 C2/C3）

- 该案例可作 `8-r1`、`8-r8` 的**跨品牌同机理弱旁证**（只借“阀杆螺母/传动螺母螺纹严重磨损 → 启闭失效，换螺母后恢复”），不得写成 VAG BETA 200 型号级案例，也不得把“更换阀杆”写成 VAG 手册处置（VAG 手册对应行处置为 `Replace stem nut`）。
- 不挂其他 10 条原因：`8-r2`/`8-r6` 无异物证据；`8-r3` 无楔板缺陷证据（原文说闸板与密封面状态良好）；`8-r4`/`8-r7` 无阀杆变形证据（仅螺纹磨损）；`8-r5` 无滑动面严重沉积证据；`8-r9`/`8-r10` 无阀盖泄漏证据；`8-r11`/`8-r12` 无阀杆轴承 O 形圈或刮垢环泄漏证据。
- 原文未给出阀门品牌/型号/阀杆型式，且来源为服务商案例研究（含业务宣传性质），只能低置信旁证，不计型号级覆盖；若主审认为服务商案例研究不作为 L2 案例，可将本文件仅保留作 C3 边界记录，不挂载。