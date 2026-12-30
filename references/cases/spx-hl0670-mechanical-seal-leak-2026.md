# 案例：SPX Flow HL 0670 卫生级凸轮转子泵机械密封碳环开裂、频繁泄漏（跨品牌同泵型 L2 弱旁证）

- 作者：Welly Apria Nawa、Ajat Zatmika、Nurkim（Universitas Krisnadwipayana）
- 标题：Perancangan Ulang Mechanical Seal Berdasarkan Analisa Penyebab Kebocoran pada Pompa Rotary Lobe Tipe SPX Flow HL 0670 Akibat Kegagalan Mechanical Seal
- 期刊：Jupiter: Publikasi Ilmu Keteknikan Industri, Teknik Elektro dan Informatika，2026，4(5)：326–348
- DOI：https://doi.org/10.61132/jupiter.v4i5.1675
- 原文页：https://journal.aritekin.or.id/index.php/Jupiter/article/view/1675
- 摘录日期：2026-12-30
- 来源性质：期刊论文；本轮只核到期刊官网题录与公开摘要，未取得全文逐页核对，引用与结论以摘要为限。
- 对象：某研究现场（原文只写 “At the research site”，未具名）的 SPXFLOW HL 0670 sanitary lobe pump（凸轮转子泵）。
- 故障现象 / 原因：摘要称该泵频繁发生机械密封失效，特征为碳材料开裂，导致泄漏、停机及维护成本增加；摘要列出的主要原因包括碳材料脆性、压力分布不均、干运转工况和流体压力不稳定。处置：将全碳密封端面改为碳化钨、密封体改用 316 不锈钢，摘要称提高了密封可靠性、减少泄漏与停机。摘要未给泄漏量、压力/温度数值、运行小时数或具体厂名。
- **挂载建议**：仅挂 `mech-seal-leak` c1 / `10.2-r19`（机械密封损坏）作跨品牌同泵型低—中置信弱旁证。理由：摘要明确 mechanical seal failures characterized by cracking of the carbon material, resulting in leakage，直接支持“机械密封损坏→泄漏”。不挂 `mech-seal-leak` c2（维修/安装不当）、c3（缓冲液罐泄漏）、c4（元件位置不当），也不挂 `buffer-extreme`（原文未写缓冲腔压力/液位异常）；不把干运转/压力不稳写成 VX136Q 新增原因或操作阈值。
- **边界**：跨品牌（SPX Flow，非 Vogelsang）、跨行业（卫生级泵，非污水污泥）；摘要未写具体厂名、无拆检测量数据；只作机理旁证；不套用论文材料/设计改造方案或任何数值；不计 VX136Q 型号级覆盖。

## 原文摘录（摘要，照录）

> Rotary lobe pumps are a type of positive displacement pump widely used in the food, beverage, pharmaceutical, and chemical industries due to their ability to efficiently handle high-viscosity fluids. One of the critical components of this pump is the mechanical seal, which functions to prevent fluid leakage during operation. At the research site, the SPXFLOW HL 0670 sanitary lobe pump frequently experienced mechanical seal failures characterized by cracking of the carbon material, resulting in leakage, downtime, and increased maintenance and operational costs. The results of this study indicate that the primary causes of mechanical seal failure were the brittle nature of the carbon material, uneven pressure distribution, dry-running conditions, and unstable fluid pressure. To address these issues, a redesign was carried out by replacing the full-carbon material with a combination of tungsten carbide for the seal face and stainless steel SS 316 for the seal body. This modification was intended to improve the component’s strength, wear resistance, and corrosion resistance. The findings demonstrate that the redesigned mechanical seal significantly improved the reliability of the sealing system, reduced leakage and downtime, and lowered maintenance and operational costs. Therefore, the redesign of the mechanical seal for the SPXFLOW HL 0670 lobe pump proved to be an effective solution for enhancing pump performance and supporting a more efficient and sustainable production process.

## 使用边界（非原文）

- **仅凭摘要建例**：未取得全文，只使用期刊官网公开摘要；不推断研究现场所在国、工厂类型、泵运行参数或密封寿命。
- **跨品牌、同泵型弱旁证**：对象为 SPXFLOW HL 0670 卫生级凸轮转子泵，不是 Vogelsang VX136Q；只借“机械密封碳材料开裂/损坏→泄漏”的机理，不借其双端面/材质改造方案、碳化钨/316 不锈钢选材或任何数值。
- **不构成型号级覆盖**：不计 VX136Q 同型号案例；不把摘要中的 “dry-running conditions / unstable fluid pressure” 写成 VX136Q 104 条之外的新原因，也不改变既有条目分支。