# 案例：电厂海水电解制次氯酸钠装置电极结垢致槽电压升高、降电流运行并酸洗恢复（跨品牌、跨结构、低-中置信弱旁证）

- 作者：Ammar Asof（Jurusan D3 Teknik Mesin, Sekolah Tinggi Teknik – PLN）、Nurmiati Pasra（Jurusan Teknik Elektro, Sekolah Tinggi Teknik – PLN）、Gilang Yuri Wibowo（Jurusan D3 Teknik Mesin, Sekolah Tinggi Teknik – PLN）。
- 标题：`Optimalisasi Acid Cleaning Pada Cell Generator Chlorination Plant Dengan Menggunakan Acuan Tegangan`
- 来源：`Jurnal Power Plant`，ISSN 2356-1513，页 20–25；PDF 未印出版年（检索记录及引用文献标为 2019 年）。
- 来源性质：**journal_case_study**（印尼期刊论文，基于电厂 chlorination plant 的二次运行数据、访谈与酸洗成本计算；研究对象为海水直接电解制次氯酸钠，不是食盐水成套发生器）。
- 原文：https://media.neliti.com/media/publications/523087-none-dee009af.pdf
- 摘录日期：2026-12-30
- 对象：某发电厂冷却水防海生物用 chlorination plant，采用 Cell Generator 电解海水制 NaOCl；文内未写电厂名、发生器品牌/型号/系列；设备为 9 个 8 inch 模块（文内管道体积计算部分提及 `modul cell generator chlorine ada 9 buah`），运行电流约 900 A，调试/最优槽电压 82 V。数据为二次运行数据与现场访谈，不是 EASYCHLORGEN。
- 故障/现象：海水电解在产 NaOCl 同时产生 Mg、Ca 等矿物质沉积（endapan）；沉积使电解槽内阻 R 增大，在相同电流下槽电压 V 上升、发热/功率损失增加；为避免 cell 过热损坏，运行中被迫降低电流，导致 NaOCl 浓度不足、加氯效果下降（原文：injeksi chlorine menjadi tidak optimal）。原文未给具体 NaOCl 浓度数值。
- 原因/检查：电极表面 Ca/Mg 碳酸盐等矿物结垢（CaCO3、Mg(OH)2，原文还列 MnO2、Fe2O3 等）导致电解槽电阻增大→在恒电流下 V=I·R、P=I²·R 上升；以槽电压为酸洗判据。原文给出酸洗以 82 V、900 A 为调试基准（`Tegangan yang diharapkan setelah dilakukan proses Acid Cleaning sebesar 82 Volt`），用 HCl 循环清洗，使碳酸盐转化为可溶盐。
- 处置：将酸洗触发依据从“运行 250 h（约 10 d，折合每月 3 次）”改为“以槽电压升高为依据（每月约 1 次）”；用 HCl 进行酸洗（原文列出 HCl 25 L/次、NaOH 10 L/次、稀释水 275 L/次及冲洗水等成本构成，基于 2014-12–2015-01 运行数据）。
- 结果：按电压判据酸洗后，在 900 A 下槽电压可恢复/保持约 82 V（与调试值相符），加氯效率恢复；每月酸洗次数从 3 次降到 1 次，酸洗总成本从 Rp 6,283,953/月降到 Rp 2,094,651/月（节省 Rp 4,189,302/月）。原文未给清洗前后产氯量、NaOCl 浓度的具体数值。
- **挂载建议**（仅跨品牌、跨结构、低-中置信弱旁证）：
  - `13-r29`（`电极上结垢` → `检查软水器是否正常运行，检查盐的质量，然后...`）：原文直接指出海水电解的 Mg/Ca 矿物沉积使 cell generator 槽电压在相同电流下升高、为防 cell 烧损被迫降电流并导致 NaOCl 浓度不足；处置为酸洗除垢；结果槽电压恢复至调试基准 82 V（900 A）、加氯效率恢复。低-中置信支持“电极结垢 → 槽电阻增大 → 恒电流下槽电压升高/发热 → 酸洗除垢后电压恢复”的机理与检查方向。**不借**其 82 V/900 A、250 h、每月 1 次 vs 3 次、HCl 25 L/NaOH 10 L、成本 Rp 等数值/周期/清洗剂用量作为 EASYCHLORGEN 参数；不把海水直接电解结构等同于 EASYCHLORGEN 的食盐水电解槽；不补写 EASYCHLORGEN `13-r29` 被截断的补救原句（本案例只作机理旁证，原文亦未提软水器或盐质量检查）。
- **不建议挂载**：
  - `13-r31`（`导线断线/接头松动`）：原文提电极接线端子发热（`panasnya terminal elektroda`），系结垢增大电阻所致，未写导线断线或接头松动检查/处置；不挂。
  - `13-r28`（`电解槽内的盐度不足`）：原文只讲海水电解的矿物结垢，未讲盐水浓度不足；不挂。
  - `13-r30`（`报警点设置过低`）/`13-r32`（`电解槽内的盐度高`）：原文未涉及报警点设置或高盐度，不挂。
  - `13-r33`（`电源故障`）/`13-r34`（`继电器故障`）：原文只讲槽电压/电流运行，未写电源或继电器故障，不挂。
  - 其余 `13-r1`–`13-r27`、`13-r35`–`13-r43`：原文未涉及，不挂。
- **边界**：对象为电厂海水直接电解制次氯酸钠 cell generator（9 个 8 inch 模块，非食盐水+软水成套发生器），未写品牌/型号；期刊论文基于二次运行数据与成本计算，不是原厂服务报告；只借“电极结垢—槽电压升高—酸洗恢复”的定性机理，挂 `13-r29` 低-中置信；不套数值/周期/成本，不计型号级覆盖，不新增原因。

## 原文摘录（Jurnal Power Plant, pp. 20–25）

### 第 20 页：摘要与引言（结垢—电压升高—降电流）

> In fact, electrolysis of sea water also produce side reactions. Namely the deposition of minerals such as magnesium (Mg) and calcium (Ca). As a result, the cell voltage chlorine generator will increase in the use of the same current. Therefore, it is necessary that the process of cleaning acid cell kembalibersih chlorine generator.

> Endapan mineral ini mengakibatkan naiknya tegangan cell generator chlorine pada pemakaian arus yang sama. Untuk menghindari kerusakan pada cell generator chlorine akibat naiknya tegangan, arus yang digunakan untuk memproduksi cairan sodium hypochlorite harus diturunkan. Hal ini berakibat pada menurunnya konsentrasi cairan sodium hypochlorite sehingga injeksi chlorine menjadi tidak optimal. Oleh karenanya, perlu dilakukan proses acid cleaning agar cell generator Chlorine kembali bersih.

### 第 21 页：结垢导致电阻与电压上升

> Adanya pengendapan mineral dalam cell generator, akan meningkatkan resistance dari elektroda (anoda/katoda) cell generator. Naiknya R akan diikuti pula dengan naiknya tegangan dan daya.

> Tujuan dilakukannya proses Acid Cleaning adalah untuk menghilangkan Pengendapan magnesium hidroksida (Mg(OH2)), pengendapan calcium carbonate (CaCO3), pengendapan mangan oksida (MgO2) dan ferit oksida (Fe2O3) pada cell generator Chlorination Plant.

### 第 23–25 页：酸洗判据、结果与成本

> Commissioning of the data, has been conducted several times a dry acid process based on the operating time of 250 H / ± 10 days. But the acid cleaning process is inefficient and ineffective.

> Dari data dan hasil perhitungan di atas bahwa proses Acid Cleaningmenunjukkan bahwa efektifitas injeksi chlorination plant yang optimal dengan arus 900 A dan tegangan 82 Volt sesuai dengan saat komisioning.

> Pelaksanaan acid cleaning berdasarkan acuan run hours dinilai kurang efektif, dikarenakan dalam sebulan sudah dilakukan 3 kali proses acid cleaning jika dibandingkan dengan acid cleaning dengan acuan tegangan dalam sebulan hanya dilakukan 1 kali proses acid cleaning yang tentunya biaya yang dikeluarkan lebih hemat.

> Berdasarkan running hours membuat waktu pelaksanaan acid cleaning menjadi tidak fleksibel. Hal ini dikarenakan permissive agar dilaksanakan acid cleaning belum release (dibolehkan). Oleh karena itu, tindakan pertama yang harus dilakukan oleh operator hanya sebatas menurunkan arus agar tegangan antar cell generator turun sehingga cell tidak terbakar. Akan tetapi, penurunan arus berakibat tidak tercukupinya konsentrasi NaOCl yang diproduksi sehingga injeksi cairan chlorine menjadi tidak optimal dan kemungkinan terjadinya biofouling pun semakin tinggi.

## 使用边界（非原文）

- 本案例只借“电极矿物结垢 → 槽电阻增大 → 恒电流下槽电压升高、发热 → 酸洗除垢后槽电压恢复”的定性机理，挂 `13-r29` 低-中置信；不借 82 V/900 A、250 h、每月 1 次/3 次、HCl/NaOH 用量、Rp 成本等数值/周期，不把海水电解结构等同于 EASYCHLORGEN 食盐水电解槽，不补写 `13-r29` 被截断的原文补救句，不将 `panasnya terminal elektroda` 写成 `13-r31` 导线/接头松动。
- 原文未写品牌/型号、NaOCl 浓度数值、软水器或盐质量检查；只作跨品牌、跨结构 L2 低-中置信弱旁证，不计型号级覆盖，不新增原因。