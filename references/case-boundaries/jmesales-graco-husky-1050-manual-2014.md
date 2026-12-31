# C3 边界，不挂载、不计覆盖：Graco Husky 1050 官方/经销商手册故障排除表（通用判据，无具体维修事件）

- 来源/原文标题：Husky® 1050 Air-Operated Diaphragm Pump Instructions/Parts（文件 333085EN-A）
- 托管：John M. Ellsworth Company（Graco 经销商 PDF 副本）；标注 2014 年
- 原文：https://www.jmesales.com/content/docs/Graco/333085EN-A.pdf
- 摘录日期：2026-12-31
- 来源性质：制造商手册第三方副本（`third_party_copy`）
- 对象：Graco Husky 1050 气动隔膜泵系列（含金属/塑料多种子型号）

## 原文摘录

> Troubleshooting
>
> Pump cycles but will not prime. Check valve ball severely worn or wedged in seat or manifold. Replace ball and seat. See page 18.
>
> Pump will not cycle, or cycles once and stops. Air valve is stuck or dirty. Disassemble and clean air valve. See page 16. Use filtered air.
>
> Pump operates erratically. Clogged suction line. Inspect; clear. … Diaphragm ruptured. Replace. See page 21.
>
> Pump leaks fluid externally from joints. Loose manifold screws or fluid cover screws. Tighten manifold screws or fluid cover screws. See page 13. … Manifold o-rings worn out. Replace o-rings. See page 18.
>
> Check Valve Repair … NOTE: To ensure proper seating of the check balls, always replace the seats when replacing the balls. Also, on models with manifold o-rings, replace the o-rings.

## 对象判断

- 手册面向 Husky 1050 全系列，列出了常见故障现象、可能原因和对应处置步骤，但都是“若出现 A，则查 B、换 C”的通用表格。
- 全文没有具体客户/工厂名称、设备序列号、发生时间、拆检照片、故障件失效分析或修复后运行验证数据；它是维修方法说明，不是维修事件。

## 为何不能硬挂 / 借用边界

- 手册故障表不能当作案例来源：没有“某台泵实际出现何故障、实际检查发现何原因、实际换了什么、修后是否恢复”的事实链。
- 不能把表格中 `Air valve is stuck or dirty → clean air valve`、`diaphragm ruptured → replace diaphragm` 等条目拆成具体 case_id 挂到目标线 47 条 cause；否则就是把手册知识点伪装成现场案例。
- 仅作为 C3 边界记录，说明“已检索到同型号官方手册，但手册不等于案例”。

## 四要素核对

| 对象 | 故障现象 | 检查原因 | 处置结果 |
| --- | --- | --- | --- |
| 有（Husky 1050 全系列） | 只有通用故障清单 | 只有通用原因表 | 只有通用处置步骤，无单次维修结果 |
