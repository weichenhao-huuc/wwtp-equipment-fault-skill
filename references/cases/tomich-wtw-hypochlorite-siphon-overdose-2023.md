# 案例：苏格兰 Tomich 水厂次氯酸钠倒虹吸致管网氯超标

- **挂载裁定（2026-12-31）：** 已按极弱旁证挂到 `pump-grundfos-dda-high-flow` c1（入口压力高于背压）；只借原文直接写到的机理/原因层，具体不套用与限制见 fault 的 source note，不计型号级覆盖。

- 作者：Drinking Water Quality Regulator for Scotland（DWQR，苏格兰饮用水水质监管机构），Inspector: Moira Malcolm
- 标题：DWQR Incident Summary: Tomich WTW Disinfection Issue（事件编号 13368，事件等级 Significant）
- 期刊 / 收录方：DWQR 官方事件评估报告（PDF，2023-04-28）
- 年份：2023（事件日期 2023-04 与 2023-05）
- 原文：https://dwqr.scot/media/gkxhdhfn/dwqr-incident-assessment-for-incident-number-13368-at-tomich-wtw-in-april-2023.pdf
- 摘录日期：2026-12-29
- 备注：对象为**苏格兰 Tomich 水厂（Scottish Water）的次氯酸钠加药系统**（原文未写加药泵品牌、型号、泵型）。2023-04-28 与 2023-05-26 两次发生高氯事件，处理后水余氯超过 2.2 mg/L 触发高—高报警并停厂；调查发现**井口无回座式单向阀未能正确回座（nonreturn valve at the borehole wellhead was not seated properly）**，水厂停运期间原水主管向井内倒排，形成了“a negative head with greater pressure than the chlorine dosing valves”的负压头，导致次氯酸钠从储罐经加药管被虹吸进原水主管（hypochlorite siphoning from the storage tanks into the raw water main），复厂时高氯水送入供水管网。处置包括关闭加氯泵 A、隔离/排放清水池并冲洗、送救援水、复厂前后大流量冲洗至余氯正常、后续方案调整管线与更换加氯泵等。来源为监管机构官方事件报告，原文未用“入口压力高于背压”，也未写 DDA 型号；只作 DDA `9.1.1-r1`（入口压力高于背压—排放侧负压头大于加氯阀开启压力，入口侧（常压储罐）相对高于排放侧（负压原水主管），造成未启泵也持续吸药/过量投加的机理旁证，跨品牌、无型号、跨现象低置信）的 L2 弱旁证；不挂 `9.1.1-r2` 校准有误、不挂 `9.1.2-r3` 计量管线破损（原文是井口单向阀未回座，不是加药管线老化破裂）、不挂 `9.2.x` 任一 DDA 报警（原文高—高余氯报警是水质监测仪报警，不是 DDA 泵报警）；不套用 2.2 mg/L、2 小时等数值，不计型号级覆盖。

## 原文摘录

On 28 April 2023 a significant water quality incident took place at Tomich WTW, after samples taken from the treated water outlet returned elevated chlorine concentrations in excess of 2.2mg/l. A “high-high” chlorine alarm activated and the works shut down. The on-call operator attended site and took steps to isolate and drain/scour the Clear Water Tank (CWT) to waste and tankers were sent out to supply drinking water to customers from the Grunagie and Alness areas.

The site was restarted and flushed at a high volume until chlorine concentrations returned to normal. The investigations into the incident were ongoing when a repeat incident occurred on 26 May 2023 when contact tank washed water from the flushing main fed back into the contact tank causing hypochlorite to be siphoned from the storage tanks... Again the CWT had to be isolated, drained and scoured to waste until chlorine concentrations returned to normal.

The investigation found that a non-return valve at the borehole wellhead was not seated properly. When the works was shutdown the raw water main drained back to the borehole. This created a negative head with greater pressure than the chlorine dosing valves, which lead to hypochlorite siphoning from the storage tanks into the raw water main. When the works was restarted the raw water main, containing elevated concentrations of hypochlorite, was fed to the contact tank and through the works into supply.

On 28 April 2023 the operator failed to identify the issue with the borehole non-return valve and did not isolate the chlorine dosing system. The chlorine dosing system was isolated on 26 May 2023 and an alternative run to waste process was implemented.
