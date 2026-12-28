# 案例：Vibration of Belt-driven Roots Blower——公共底座刚度不足引发皮带频率共振与机械密封漏油

- 作者：日本机械学会振动数据库（v_BASE）委员会（PDF 页脚署名，未署个人作者）
- 标题：Vibration of Belt-driven Roots Blower（事例编号 0828）
- 来源：日本机械学会（JSME）DMC 事例资料 PDF（URL 路径 /2024/04/；PDF 内未印年份、会议全称与页码）
- 原文：https://www.jsme.or.jp/dmc/uploads/sites/40/2024/04/828_E_final_HP.pdf
- 摘录日期：2026-12-28
- 备注：对象为三叶罗茨鼓风机，4 根 V 带驱动，45 kW，转速略低于 30 Hz；未写厂名、行业、品牌与型号，不能确认是污水处理厂、也不能确认属于锦工 JGR 系列。现象：轴承机械密封漏油约 1 cc/h（标准为 ≤4 cc/天），机体振动大，主要频率 33.8 Hz、半幅 50 μm0-P，达到风机制造商允许值的 2 倍；排查轴承频率未见对应，主要成分为皮带通过频率（基频 8.42 Hz，33.8 Hz 为 4 倍频），锤击公共底座测得 37 Hz 固有频率，与 33.8 Hz 接近。原因：鼓风机地脚螺栓悬挑固定在槽钢翼缘（水平板）上，公共底座刚度不足。处置：在槽钢上下翼缘间加筋板、并在底座槽钢下方缝隙灌浆填实，固有频率提高到 55.2 Hz，振动半幅降至 10 μm0-P（主成分为 16.9 Hz），机械密封漏油 9 天为 0 cc；确认加筋无问题后焊接筋板作为永久措施。只作“基础/公共底座刚度不足→皮带频率共振→异常振动（并致机械密封漏油）”的 B 级跨品牌、跨行业弱旁证：同系列/型号、厂名、行业均未写，原文数值不得套用到 JGR 或当作 JGR 阈值，不计 JGR 型号级覆盖；原文漏油为机械密封漏油，不能挂到 JGR `oil-leak` c1“齿轮油过多”。

## 原文摘录

Object Machine:

> Roots blower driven by four V belts (three lobes, refer to Fig.1), 45kW, rotational speed a little less than 30Hz

Observed Phenomena:

> From the roots blower bearing mechanical seal, oil leakage occurred (1cc/hr, standard: 4cc/day or less). Examinations revealed that the blower main body had large vibrations, and that increasing vibrations caused the amount of leakage oil to be remarkable. Vibration measurement indicated that the major frequency was 33.8Hz, with a half amplitude of 50μm0-P, which reached twice the permissible value specified by the blower manufacturer (Fig.2).

Cause Estimation / Analysis and Data Processing:

> Vibration frequencies varied according to the rotational speed. Since self-aligning type roller bearing are used, the vibration frequencies that occurred on the roller bearings was checked, but there was no agreement. The major component of vibrations corresponded to the frequency originating from the pulley belt.
>
> ... The fundamental frequency (n = 1) in this case was 8.42Hz.
>
> ... reviewing the frequency analysis (Table 1) from the above viewpoint proved that higher harmonic components of the joint passage frequencies (belt frequencies) were remarkable, while the remaining were integer-multiple of the rotational speed of the blower. Hammering in the vertical direction of the common base for blower installation resulted in a strong response of a 37Hz natural frequency on the anti-drive side base, which is close to the major component of vibrations of 33.8Hz (4th of belt frequency).

Countermeasures and Results:

> Blower installation bolts are overhung and fixed on the flange portion (horizontal plate) of the channel (refer to Fig.3a). With an intention of increasing the stiffness (stiffening) of the common base, temporary ribs were inserted between the top and the bottom flanges, and moreover, the gap beneath the base channel was filled with mortar (Fig.3b). Consequently, the natural frequency was raised to 55.2Hz, and the half amplitude of vibrations was 10μm0-P (mainly 16.9Hz component). After confirming that the installation of ribs posed no problem, the ribs were welded as a countermeasure. As for the oil leakage from the mechanical seal, the amount of oil leakage of 0cc for nine days was confirmed, thus this problem was also settled.

Lesson:

> Belt-driven machines always involve vibrations of a belt rotation frequency, to which attention shall be paid.