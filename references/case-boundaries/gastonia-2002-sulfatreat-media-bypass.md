# C3 边界，不挂载、不计覆盖：Gastonia 污水泵站 SulfaTreat 干式化学洗涤器气流沿罐壁旁通（2002）

- 作者：Robert H. Forbes、David Hux、Larry Cummings、Steven M. Goodwin
- 标题：Three-Step Process to Success in Controlling Wastewater Collection System Odors in Gastonia, North Carolina
- 来源：Proceedings of the Water Environment Federation（WEFTEC 2002 会议论文集），2002 年，第 98–108 页
- DOI：10.2175/193864702785140447
- 链接：https://doi.org/10.2175/193864702785140447
- 摘录日期：2027-01-02
- 来源性质：`journal_article`（同行会议论文集；题录经 Crossref 核对，全文原文经检索索引取得）
- 备注：同一篇 Gastonia 论文中另一台洗涤器（SulfaTreat，500 cfm，位于 force main discharge point）的独立事件；该事件不属本线 46 条目标原因，单列边界，不能与 Purafil 介质选型不匹配事件混为一条 case。

## 原文摘录

> A 500-cfm capacity dry scrubber from the SulfaTreat Company, which uses a proprietary, iron-based media targeted for hydrogen sulfide removal, was procured for this location. The media was guaranteed for 99 % hydrogen sulfide removal at up to 100 ppm.

> Once installed, the scrubber was successful in removing only about 90 % of the inlet hydrogen sulfide, so it did not meet the guarantee. Closer investigation showed that some of the odorous air was short-circuiting up the sides of the scrubber vessel and by-passing the media.

> A polyethylene baffle strip about 18 inches wide was installed around the inside perimeter of the vessel and fastened to the side of the vessel with silicone adhesive. This baffle strip was successful in preventing the short-circuiting of air around the media, and the guaranteed hydrogen sulfide removal rates were met.

> There was still an unacceptable odor in the scrubber exhaust, however. Additional measurements of the SulfaTreat scrubber exhaust with sensory tubes showed that mercaptans and dimethyl sulfide were the pervasive odorant. Similar to the first dry scrubber installed, a second stage scrubber was added and filled with impregnated, activated carbon media.

## 四要素核对

- 具体厂/站/机：Gastonia 市 force main discharge point 的 SulfaTreat 500 cfm 干式化学洗涤器（铁基介质，目标去除 H2S）；具名城市、点位、供应商、处理能力和设备类型。
- 故障现象：安装后 H2S 去除率仅约 90%，未达到 99% 保证值；加装挡板后排气仍有不可接受臭味，检测发现硫醇和 DMS 是主要致臭物。
- 检查原因：近查发现部分臭气沿洗涤器罐体内壁短路、绕过了介质床；加装聚乙烯挡板条后短路消除、H2S 保证去除率达标；但铁基介质对硫醇/DMS 仍不足，需二级浸渍活性炭。
- 处置结果：在罐体内周加装约 18 英寸宽聚乙烯挡板条并硅胶粘接固定，消除旁通后 H2S 去除率达标；再加二级浸渍活性炭洗涤器，去除所有可检测臭味。

## 为何不能挂

- 核心原因是“气流沿罐体内壁短路、绕过介质床（short-circuiting up the sides of the scrubber vessel and by-passing the media）”，属于设备内部气流分布/密封挡板缺失导致的旁通，不是本线 46 条目标原因中的任何一条：
  - 不是 `dry-scrubber-aaf-porta-odors-smells` c2“Missing or damaged filters.”：原文没有滤材缺失、破损或未安装到位的检查结论，处置也不是补装/更换滤材，而是加装聚乙烯挡板条。
  - 不是 `dry-scrubber-aaf-porta-airflow-too-low` 任何原因：没有风机/管道/风量/静压异常，且 H2S 去除率不足由罐内旁通造成，不是系统风量低。
  - 不是 `dry-scrubber-aaf-porta-odors-smells` c3：介质选型不匹配的 c3 弱旁证已由同一论文的 Purafil 事件单列，不能把 SulfaTreat 的旁通和介质问题重复挪用。
- 品牌为 SulfaTreat，非 AAF SAAF PORTA-Scrubber；只作 C3 边界，不挂载、不计覆盖，不套用 500 cfm、99%/90%、100 ppm、18 英寸等数值或挡板做法。
