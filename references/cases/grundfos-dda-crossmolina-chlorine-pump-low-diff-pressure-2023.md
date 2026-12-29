# 案例：爱尔兰 Crossmolina 水厂氯加药泵压差低、排放侧泄漏致消毒中断

- 作者：Environmental Protection Agency (EPA) Ireland（报告 Prepared By：Derval Devaney；EPA Inspector(s)：Derval Devaney、Veronica Boland）
- 标题：Crossmolina PWS — Site Visit Report（Site Visit Reference No. SV28458）
- 期刊 / 收录方：爱尔兰环境保护署（EPA）饮用水审计报告（官方监管 PDF）
- 年份：2023（报告 Issue Date 20/12/2023；Date Of Inspection 04/12/2023；事件日期 2023-11-21 至 2023-11-22）
- 原文：https://www.epa.ie/publications/compliance--enforcement/drinking-water/audit-reports/mayo/Crossmolina-Audit-Report-04.12.2023.pdf
- 摘录日期：2026-12-29
- 备注：对象为 Uisce Éireann 的 Crossmolina 公共供水系统 / 水厂（Crossmolina PWS，爱尔兰 Mayo 郡；Scheme Code 2200PUB1013；约 650 m3/h、服务人口 1,153；泉水水源 + 氯化消毒，处理后水进入厂内清水池）。2023-11-21 23:47 低余氯报警，22 日 00:03 收到 “chlorine dose pump failure” 报警短信但未响应；值班氯泵故障、备用氯泵事前停用，未消毒水于午夜至 22 日 15:00 进入清水池约 15 小时；22 日 15:00 手动投氯恢复消毒并发布煮水通知（11-27 解除）。报告记录：“The issue with the chlorine pumps was attributed to 'low differential pressure' affecting one pump and a 'discharge leak' on the other. A contractor visited the plant on the evening of 22/11/2023 and replaced a multi-function value on one chlorine pump. On 23rd the standby chlorine pump was replaced with a new pump.” 原文未写泵品牌、型号、泵型（是否隔膜泵、是否带流量控制的 DDA-FC/FCM 均未写），未写 “warning” / “alarm” 字样与压差数值；“multi-function value” 为报告原文拼写（疑为 multi-function valve）。来源为监管机构官网审计报告；只作 DDA `9.2.4-r3`（压差低警告或警报—吸入端与排放端压差过低）的跨品牌、无型号、非 FCM 证明的 L2 弱旁证（报告直接以 “low differential pressure” 归因，处置为更换多功能阀，与手册“排放侧安装额外的弹簧阀、增加压差”方向一致）；不套用 3 bar、2 bar、650 m3/h、15 小时等数值，不计型号级覆盖。不挂 `9.2.4-r2`（“discharge leak” 出现在另一台泵的归因中，报告未将其归因为压差低）、`9.1.4-r1` / `9.1.5-r1` / `9.1.5-r2`（未写计量头、排水口漏液或螺丝、阀门松动）、`9.2.8-*`（未写排放阀泄漏警告名）、`9.1.6-*`（未写泵不能吸入）、`9.1.1-*`（不涉及流量过高）。

## 原文摘录

The Crossmolina Public Water Supply (PWS) produces approximately 650 m3/hour serving a population of 1,153. Raw water is abstracted from a spring located approximately 1km from the water treatment plant (WTP). Treatment consists of disinfection via chlorination and treated water is stored at an on-site reservoir.

1. A chlorine pump failure resulted in undisinfected water entering the Crossmolina public Water Supply (PWS) from approximately 5 am to 3 pm on 22/11/2023. An alarm sent by text to alert staff of the failure at 11:47 pm on 21/11/2023 was not responded to. The plant does not have automatic shutdown in the event that a critical alarm is not responded to.

2. At 2.20 pm on 22/11/2023 staff logging into SCADA remotely observed the aforementioned alarms and visited the WTP promptly. They found (i) unchlorinated water had left the WTP and entered the on-site reservoir over 15 hours (from midnight to 3pm on 22/11/2023) due to failure of the duty chlorine pump, (ii) the standby chlorine pump was out of service and did not operate when the duty pump failed, and (iii) site staff had not communicated that the standby pump was out of service and due a repair and it was not known for how long this critical piece of equipment was out of service for.

7. The issue with the chlorine pumps was attributed to 'low differential pressure' affecting one pump and a 'discharge leak' on the other. A contractor visited the plant on the evening of 22/11/2023 and replaced a multi-function value on one chlorine pump. On 23rd the standby chlorine pump was replaced with a new pump.

[End of file.]