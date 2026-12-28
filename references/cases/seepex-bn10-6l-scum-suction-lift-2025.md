# 案例：印尼乳品厂污水 scum 池 SEEPEX BN 10-6L 螺杆泵吸程过大、介质过稠、未灌泵干转——定子侵蚀、转子划伤、流量/压力持续下降（同品牌 BN 不同规格 L2 旁证）

- 作者：Riki Candra Putra、Jamaludin（Universitas Muhammadiyah Tangerang，机械工程专业）
- 标题：`Analisa Kerusakan Pompa Progressive Cavity Pada Pengoperasian di Kolam Lumpur Scum Dengan Posisi Suction Lift`
- 收录方 / 来源：《Motor Bakar: Jurnal Teknik Mesin》Vol. 9 No. 4 (2025)，第 1–9 页；DOI `10.31000/mbjtm.v9i4.14794`；2025-07-29/30 出版
- 原文 PDF：https://jurnal.umt.ac.id/index.php/mjtm/article/download/14794/pdf/43999
- 文章页面：https://jurnal.umt.ac.id/index.php/mjtm/article/view/14794
- 摘录日期：2026-12-28
- 来源性质：印度尼西亚开放获取机械工程期刊现场案例论文（非厂商宣传、非采购公告）。
- 对象：某**乳品厂**（`pabrik susu`）污水处理区 scum 池，2 台 SEEPEX **BN 10-6L** 单螺杆泵（PCP）；论文未写厂名/城市，但给出具体型号、数据表摘要、现场测量、拆检照片与处置建议。**BN 10-6L 不在本 line 的手册覆盖范围 BN 2-12S–17-12S 内**，属同品牌 BN 系列不同规格。
- 故障现象：首次投运即出现异常噪声、容量不足；随后容量与压力持续下降，最终无法吸料、无法建立压力。原文：`Kerusakan awal terlihat saat pertama kali pompa digunakan yaitu timbulnya suara yang tidak normal dan kapasitas yang kurang. Dan terus menerus pompa mengalami penurunan kapasitas dan tekanan. Pada akhirnya pompa tidak bisa digunakan lagi karena sudah tidak bisa menghisap dan memberikan tekanan lagi.`
- 检查/原因：
  1. **实际吸程超厂家数据表**：现场静态 suction lift 为 **4 m**，而原厂数据表写明 `max. 2.5 m`；选型时用户向厂家提供的是 2.5 m。原文：`Ketinggian suction lift di lapangan ternyata sebesar 4 meter, sedangkan informasi yang diberikan oleh pengguna kepada pabrikan pada saat pemilihan pompa adalah 2.5 meter.`
  2. **实际含固率/粘度超选型**：选型时告知 2–5%，现场为 **6.5%**；论文摘要称 `a liquid viscosity equivalent to a density of 6.5%`，并指出 `the viscosity exceeds 5%`。原文：`Konsentrasi padatan yang diinfokan oleh pengguna sebelum pemilihan pompa adala 2-5% sedangkan konsentrasi padatan aktual dilapangan adalah 6.5%.`
  3. **未正确灌泵/未排气，运行中干转**：用户未邀请厂家开机、吸入管未充满液体；虽改为 swan neck，但未做 priming plug，启动前吸入管未满。原文：`Kemungkinan pompa tidak di priming dengan benar. Pipa inlet harus diisi dengan cairan, misalnya air sampai penuh.`；`Pompa tetap dijalankan saat kondisi kapasitas masih belum mencapai, sehingga memungkinkan pompa mengalami dry running.`；`pihak pengguna tidak membuat priming plug, sehingga saat sebelum pompa dijalankan pipa suction tidak terisi penuh oleh cairan`。
  4. 论文指出高吸程 + 高粘度假定使进入定子腔的流速降低，长时间干转，定子与转子摩擦升温；即使装有 stator 温度探头，短时干转也可能已损坏定子（论文引文观点）。
- 拆检结果：NBR 定子内腔侵蚀，表面白色斑点、粗糙、密封线破坏；转子表面划伤；原文：`bagian dalam dari stator yang terbuat dari elastomer sudah mengalami erosi. Pada permukaan stator terdapat bercak-bercak putih yang apabila disentuh terdapat gradasi permukaan yang kasar.`；`bagian rotor yang baret, dimungkinkan baret-baret tersebut terjadi karena gesekan dengan stator dan padatan-padatan yang dalam kondisi kering di dalam rongga stator.`
- 处置与建议：提高液位或把泵移近液源；加水稀释并搅拌混合；充分 priming；在前端增设 priming 泵或潜水开式叶轮泵；更换定子；再次开机前请厂家检查。原文建议：`Menaikkan level cairan atau mendekatkan jarak pompa ke sumber cairan.`；`Kondisi cairan agar bisa dibuat lebih encer dengan menambahkan cairan dan diaduk/mixing`；`Pompa di priming hingga flow tercapai.`；结论：`Stator harus diganti apabila ingin mendapatkan performa pompa kembali optimal dan merubah posisi pompa agar tekanan suction semakin mendekati positif.`

## 对应 BN 手册原因（建议挂载）

- **8-r4 `Suction head too great.`**（P1、P2、P3、P7）：现场吸程 4 m > 数据表 max. 2.5 m；表现为吸不上、容量不足、异常噪声；直接对应“吸程过大”。
- **8-r5 `Viscosity of conveying product too great.`**（P1、P2、P3）：现场含固率/粘度 6.5% > 选型 2–5%；论文明确把高粘度列为进入定子腔流速降低、容量不足的原因；直接对应“介质粘度过大”。
- **8-r9 `Pump running partially/ completely dry.`**（P1、P2、P3、P6、P9）：未灌泵、吸入管未满、容量未建立仍继续运行；导致 NBR 定子侵蚀/密封线破坏、转子划伤，最终不能吸料/建压；直接对应“部分/完全干转”。
- 不挂 8-r15：定/转子磨损是干转的结果，本案例根因证据集中在 r4/r5/r9；避免同一案例把结果当根因重复挂载。
- 不挂 8-r2（转向未写）、8-r3（未写吸入管/轴封漏）、8-r6（转速未写错误）、8-r8（未测出口压力）、8-r20（含固率 6.5% 是相对选型 2–5%，但手册 r20 是“含固率和/或颗粒尺寸过大”，论文未把含固率单列为 r20 的颗粒/含固原因，主因论述是粘度；可留主审决定，本表不硬挂）、8-r25（未写机械密封漏）。

## 使用边界

- **同品牌同 BN 系列、不同规格**：对象的型号为 SEEPEX **BN 10-6L**，不在本 line 的 BN 2-12S–17-12S 覆盖范围；对本 line **不是型号级覆盖**，只作同品牌、同单螺杆结构的跨规格 L2 旁证，不折算为 2-12S–17-12S 的型号级案例。
- **不套数值**：论文中的 4 m、max. 2.5 m、6.5%、2–5%、125 °C（论文引文值）等均只属于 BN 10-6L/该现场，不是 BN 2-12S–17-12S 手册阈值；B 不得写入 BN 2-12S–17-12S 条目阈值或 confirm 判据。
- **厂名匿名**：论文只写“pabrik susu”（乳品厂），未写厂名/地点；但提供了具体型号、数据表、现场测量与拆检照片，按项目“具体型号级期刊案例”口径可作 L2；不计具体厂名级覆盖。
- **不新增原因**：案例只旁证 r4/r5/r9，不把论文中“NBR 125 °C 损坏”等引文阈值写成手册原因或阈值。
- **因果照录**：论文未给出压力表读数（`pada jalur pipa discharge tidak dipasang pressure gauge`），不能把“压力下降”量化为具体数值；不把“温度探头未有效保护”写成所有 BN 的配置结论。

## 原文摘录

> Limbah yang dihasilkan bisa berupa fasa cair, dengan tingkatan viskositas yang berbeda-beda dan ditampung di sebuah kolam primer yang berasal dari pusat pemprosesan produksi. Kemudian dari kolam tersebut akan dipindahkan ke fasilitas pengolahan limbah anaerob dengan menggunakan pompa jenis progressive cavity atau bisa juga disebut pompa screw.

> Pompa PCP yang dianalisa pada penelitian ini digunakan di area pengolahan limbah di pabrik susu. Pompa tersebut digunakan untuk memindahkan air limbah jenis scum yang berasal dari pemrosesan susu cair yang ditampung di kolam limbah untuk disalurkan menuju ke kolam anaerobik.

> Pompa PCP yang dianalisa pada penelitian ini, kondisinya sudah mengalami kerusakan besar. Kerusakan awal terlihat saat pertama kali pompa digunakan yaitu timbulnya suara yang tidak normal dan kapasitas yang kurang. Dan terus menerus pompa mengalami penurunan kapasitas dan tekanan. Pada akhirnya pompa tidak bisa digunakan lagi karena sudah tidak bisa menghisap dan memberikan tekanan lagi.

> Berdasarkan data teknis dari pompa didapat adalah sebagai berikut: ... Tekanan inlet : kondisi suction lift max. 2.5 m ... Solids content : 2-5 % ... Size of solids : ≤ 2 mm ... Product temperature : 5°C - 30°C ... Daya motor : 2.2 kW

> Pemeriksaan langsung ke lapangan untuk mendapatkan data-data aktual dan mendapatkan foto-foto. Pertama dilakukan pemeriksaan ketinggian suction pompa terhadap permukaan cairan yang didapat nilai ketinggian statis suction lift pompa adalah 4 meter

> Dari ketinggian suction lift dan kekentalan cairan dengan kepadatan 6.5% memperlihatkan bahwa data aktual di lapangan berbeda dengan spesifikasi pada data teknis manufaktur. Data di lapangan mempunyai nilai yang melebihi dari standar dari data spesifikasi pompa.

> Memberikan informasi kepadatan sebesar 2-5% kepada pabrikan.
> - Tidak mengundang pihak pabrikan untuk melakukan start-up pompa.
> - Kemungkinan pompa tidak di priming dengan benar. Pipa inlet harus diisi dengan cairan, misalnya air sampai penuh.
> - Pompa tetap dijalankan saat kondisi kapasitas masih belum mencapai, sehingga memungkinkan pompa mengalami dry running.

> Pipa swan neck yang direkomendasikan mengharuskan adanya lubang priming (priming plug) agar memudahkan memasukkan air ke dalam swan neck piping, tetapi pihak pengguna tidak membuat priming plug, sehingga saat sebelum pompa dijalankan pipa suction tidak terisi penuh oleh cairan

> Bagian dari pompa yang pertama kali mengalami kerusakan adalah stator, karena stator terbuat dari karet elastomer NBR, maka stator NBR akan mengalami kerusakan apabila temperatur operasional melebihi 125°C (Kanny & Mohan, 2017) dan menjadi retak karena sebab dry running

> Pada Gambar 9 terlihat bagian dalam dari stator yang terbuat dari elastomer sudah mengalami erosi. Pada permukaan stator terdapat bercak-bercak putih yang apabila disentuh terdapat gradasi permukaan yang kasar. Hal tersebut mengindikasikan stator mengalami degradasi secara cepat dan akan menyebabkan kerusakan pada seal lines yang akan menurunkan kinerja kapasitas dan tekanan pompa.

> Pada Gambar 10 memperlihatkan beberapa bagian rotor yang baret, dimungkinkan baret-baret tersebut terjadi karena gesekan dengan stator dan padatan-padatan yang dalam kondisi kering di dalam rongga stator.

> Berdasarkan informasi dari pengguna dan dari data teknis pabrikan, terdapat perbedaan. Ketinggian suction lift di lapangan ternyata sebesar 4 meter, sedangkan informasi yang diberikan oleh pengguna kepada pabrikan pada saat pemilihan pompa adalah 2.5 meter.
>
> Konsentrasi padatan yang diinfokan oleh pengguna sebelum pemilihan pompa adala 2-5% sedangkan konsentrasi padatan aktual dilapangan adalah 6.5%.

> - Menaikkan level cairan atau mendekatkan jarak pompa ke sumber cairan.
> - Kondisi cairan agar bisa dibuat lebih encer dengan menambahkan cairan dan diaduk/mixing sehingga kondisi cairan lebih homogen dan lebih mudah untuk terhisap
> - Pompa di priming hingga flow tercapai.
>
> Diberikan tambahan pompa priming atau tipe submersible open impeller yang dipasangkan sebelum cairan melewati pompa PCP.

> Pihak pengguna menjalankan prosuder menjalankan pompa pertama kali tidak sesuai dengan rekomendari manual operating dari pabrikan sehingga saat pompa awal dijalankan sudah mulai terjadi dry running yang dapat menyebabkan stator menjadi rusak. Stator harus diganti apabila ingin mendapatkan performa pompa kembali optimal dan merubah posisi pompa agar tekanan suction semakin mendekati positif.