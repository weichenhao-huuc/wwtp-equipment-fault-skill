# C3 边界，不挂载、不计覆盖：爱尔兰 EPA 对 Boyle Regional WTP（Spektron 900e）饮用水审计报告（2026）

- 作者/发布单位：爱尔兰环境保护署（EPA）Veronica Boland、Mary Grimes（Site Visit Report SV34902）
- 标题：Site Visit Report - SV34902 - Uisce Éireann（Boyle Regional）
- 来源：爱尔兰 EPA 官网饮用水审计报告 PDF
- 日期：检查 2026-03-02，报告签发 2026-05-01（检索索引 2026-01-05 有误，以报告内日期为准）
- 链接：https://www.epa.ie/publications/compliance--enforcement/drinking-water/audit-reports/roscommon/Boyle-Regional-Audit-02032026.pdf
- 摘录日期：2027-01-02
- 来源性质：`official_public`（饮用水监管机构公开审计报告）
- 对象：爱尔兰 Roscommon 郡 Boyle Regional 水厂（Uisce Éireann，服务人口 7,565，平均 2,776 m³/d），安装单台 Xylem/WEDECO Spektron 900e 闭式管道 UV 反应器作为原虫屏障；与本线 Spektron 闭式管道 UV 反应器同型号（900e 在手册示例范围内）。

## 原文摘录

> A single UV disinfection unit (Spektron 900e) is installed at the Boyle Regional WTP which Uisce Éireann advised provides a protozoal barrier.

> At the audit, the UV unit displayed operational lamp hours of 19,180 and displayed a 'wiper blade' warning alarm. Operation at 19,800 hours significantly exceeds both manufacturer and Uisce Éireann's recommended lamp replacement interval of 11,000 hours and the ageing assumptions referred to in the UV validation envelope.

> There was no UV service or calibration sticker details on the UV unit.

> Following the audit, Uisce Éireann advised that the UV lamps were replaced the day after the audit and calibration/service records were provided for the UV system.

> Recommendation 15: Verify UV system performance following lamp replacement to confirm operation with manufacturers guidelines and in accordance with the validation envelope.

## 四要素核对

- 具体厂/站/机：Boyle Regional WTP（Roscommon，Uisce Éireann），单台 Spektron 900e；具名厂站和明确型号，同型号级证据条件成立。
- 故障现象：审计时 UV 机组显示运行灯管小时 19,180 h，并显示 `'wiper blade' warning alarm`（擦拭片/擦拭环警告报警）；报告同时指出灯管小时超过制造商与水务公司建议的 11,000 h 更换周期（原文另处写 19,800 h，前后不一致照录）。
- 检查原因：报告未对 `'wiper blade' warning alarm` 做独立拆检或说明根因，只记录报警显示与灯管超时；无法确认该报警就是手册 `wiper-ring-lifetime-expired-warning` c1“擦拭环超过寿命限值”，也无法排除其他 wiper/wiper blade 报警。
- 处置结果：审计后 Uisce Éireann 回复“次日更换 UV 灯管”并提供校准/服务记录；未写擦拭环/擦拭片更换、未写报警复位或复测结果（只列建议 15 要求更换灯管后验证 UV 性能）。

## 为何不能硬挂

- 虽同为 Spektron 900e 且有 `wiper blade` 警告报警，但报告没有说明该报警的具体原因，也没有任何擦拭环/擦拭片检查、更换、复位或复测结果；四要素缺“检查原因+处置结果”对应，不符合案例四要素，不能挂 `wiper-ring-lifetime-expired-warning` c1 或 `wiper-fault-warning` c1/c2。
- 灯管小时超 11,000 h 属于已覆盖的 `lamp-lifetime-expired-warning`（本轮不动）；报告未写灯管失效报警、UV 强度低报警、通信故障、温度/流量异常等，不能挂本轮其他 57 条原因。
- 报告自身 19,180 h 与 19,800 h 不一致，且未给 UVT/UVI/流量等数值；不套用其 11,000 h、19,180 h、19,800 h 作为本线阈值或维护周期。
- 只留作 C3 审计链，不计案例覆盖，不进入 faults/unknown-trees。
