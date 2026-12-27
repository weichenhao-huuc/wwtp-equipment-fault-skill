# 跨品牌/跨类案例全库复核（2026-12-27）

本表复核 `references/faults/*.yaml` 中全部带“跨品牌/跨型号/跨系列/跨设备/跨行业/跨场景/跨泵型/跨结构/跨机型/跨阀门/跨类别/跨类型”等标记的案例引用，共 **611 次引用、146 个去重案例**。复核口径按“同功能、同结构、同机理”的原则分三级：

- **A 级（同功能同结构同类型，可跨品牌借用）**：如不同厂家同类型潜污泵、同类型罗茨鼓风机、同类型板框压滤机、同类型卧螺离心机；可借用故障机理、排查思路与处置经验，但不套型号级参数/阈值/备件。
- **B 级（同大类但结构/泵型/机型有差异，仅作参考）**：如潜水轴流泵→潜污泵、周边传动刮泥机→中心传动刮泥机、快开压滤机→板框压滤机；不能直接照搬结构、型号或数值。
- **C 级（跨设备/跨泵型，仅通用机理低置信线索）**：如曝气设备电机→格栅、无轴螺旋输送器→转鼓格栅、螺杆泵→离心潜污泵；不能当作同型号或同结构案例。

**统计**：A 级 100 个案例（491 次引用）、B 级 36 个案例（108 次引用）、C 级 10 个案例（12 次引用）。

> 说明：本表是文档/设备类型层面的复核，不是物理实验；同一案例对螺杆泵条目为 A、对潜污泵条目为 C（`terneuzen-wwtp-pcp-backpressure`）。

## 全量清单

| 案例 ID | 目标设备 | 等级 | 复核结论/理由 |
|---|---|---|---|
| `anqing-erchang-screw-pump-wear-2025` | 螺杆泵（污泥/加药输送） | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `anqing-no3-waterworks-pac-2025` | 隔膜计量泵 | B | PAC 加药泵原文未写泵型；与隔膜计量泵同属加药泵，结构未确认，按 B 级参考 |
| `anqing-shouchuang-sludge-pump-air-entrainment-2022` | 切割型潜水排污泵 | B | 剩余污泥泵泵型/是否潜水未写明，同属泵类；不能确认同结构，按 B 级参考 |
| `anqing-sludge-pump-2022` | 潜水排污泵 | B | 剩余污泥泵泵型/是否潜水未写明，同属泵类；不能确认同结构，按 B 级参考 |
| `baimiao-waterworks-2026` | 带式压滤机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `baode-coal-prep-andritz-filter-press-2016` | 板框压滤机 | B | 隔膜板框压滤机与普通板框压滤机压榨结构有差异，按 B 级参考 |
| `beijing-no9-waterworks-weir-2019` | 卧螺离心机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `beikouquan-oilfield-sludge-decanter-2021` | 卧螺离心机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `benxi-cold-rolling-filter-press-2013` | 板框压滤机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `bestech-grease-level-2026` | 切割型潜水排污泵、潜水排污泵 | B | 液位计/浮球开关属泵站辅助仪表，非泵本体故障，按 B 级参考 |
| `caledonia-flygt-2026` | 潜水排污泵 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `cayuga-heights-wwtp-pump-noise-2025` | 切割型潜水排污泵 | B | Cayuga Heights 污水厂 Allis-Chalmers 干式端吸泵/后期 Wilo-Rexa Norm 干式泵与潜水切割泵安装/泵体结构不同，仅“叶轮磨损+需高转速→噪声大、降速后噪声下降”参考；原文未直写不允许工况点，B 级 |
| `chen-lin-qiong-2018` | 罗茨鼓风机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `daqing-acrylic-filter-press-hydraulic-2006` | 板框压滤机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `eastman-belt-filter-2000` | 带式压滤机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `englewood-mclellan-pump-noise-2021` | 切割型潜水排污泵 | C | 供水立式涡轮泵与切割潜污泵跨泵型/跨介质，仅“偏离工况点→振动/汽蚀/叶轮受损”通用机理；同案在 10-r27、10-r32 引用 2 次，C 级低置信 |
| `fotang-wwtp-sludge-pump-dry-run-2020` | 螺杆泵（污泥/加药输送） | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `fushilan-gearbox-joint-2022` | 罗茨鼓风机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `greifswald-wwtp-pipeline-vibration-2025` | 切割型潜水排污泵 | B | 底座式干式泵与潜水排污泵安装/泵体结构不同，仅管路压力脉动机理通用，按 B 级参考 |
| `grundfos-kxg034-2024` | 切割型潜水排污泵、潜水排污泵 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `gumi-dogae-drum-screen-gear-wear-2026` | 转鼓式格栅除污机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `guo-lin-song-2022` | 切割型潜水排污泵、潜水排污泵 | B | 潜水轴流泵与潜水排污泵叶轮/水力结构不同，按 B 级参考 |
| `han-chuan-2025` | 罗茨鼓风机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `hangzhou-xiangfu-waterworks-low-turbidity-2021` | 卧螺离心机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `hangzhou-xiaoshan-airport-gate-valve-2025` | 切割型潜水排污泵 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `hebei-chengde-filter-press-cloth-2025` | 板框压滤机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `hua-dong-wwtp-2019` | 罗茨鼓风机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `huang-gang-2025` | 切割型潜水排污泵、潜水排污泵 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `huang-gang-xinqiaojie-2026` | 切割型潜水排污泵 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `huang-jie-2001` | 潜水排污泵 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `huangbeng-harbin-leachate-priming-2021` | 螺杆泵（污泥/加药输送） | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `huangbeng-hunan-wwtp-dry-run-2022` | 螺杆泵（污泥/加药输送） | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `huangbeng-jiangsu-wwtp-dry-run-2025` | 螺杆泵（污泥/加药输送） | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `huangbeng-ningxia-energy-crystal-blockage-2024` | 螺杆泵（污泥/加药输送） | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `huangbeng-shandong-idle-hardening-2021` | 螺杆泵（污泥/加药输送） | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `huangbeng-shandong-wwtp-noise-dry-run-2023` | 螺杆泵（污泥/加药输送） | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `huangbeng-shandong-wwtp-stator-carbonized-2020` | 螺杆泵（污泥/加药输送） | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `huangbeng-shanxi-wwtp-pressure-joint-2020` | 螺杆泵（污泥/加药输送） | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `huangling-hr280-oil-leak-2019` | 罗茨鼓风机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `hulunbuir-jinxin-diff-bearing-2024` | 卧螺离心机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `jiangsu-water-screen-2025` | 回转式格栅清污机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `jin-gong-jgr125-2021` | 罗茨鼓风机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `jingong-baosi-2021` | 罗茨鼓风机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `jinyang-wwtp-diaphragm-2026` | 隔膜计量泵 | B | PAC 加药泵原文未写泵型；与隔膜计量泵同属加药泵，结构未确认，按 B 级参考 |
| `jiuquhe-lift-pump-impeller-wear-2020` | 切割型潜水排污泵 | B | 重庆九曲河污水厂提升泵（论文未写品牌/型号/泵型、是否潜水未确认），仅“叶轮口缘磨损→效率降低/振动增大”参考；同案在 S03 low-performance 10-r22、noise 10-r32 引用 2 次，不套维修间隙/2205 材质参数 |
| `kang-ning-2016` | 罗茨鼓风机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `kaopu-bkw-2026` | 罗茨鼓风机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `kaopu-wwtp-2026` | 罗茨鼓风机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `kasukabe-water-pump-bearing-noise-2020` | 切割型潜水排污泵 | C | 埼玉县春日部市净水场送水泵（清水）与污水切割泵跨泵型/跨介质，仅“异音→电机轴承磨损→换轴承”通用机理，C 级低置信 |
| `kelamayi-petrochemical-filter-press-2012` | 板框压滤机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `keqiao-zhanglou-pump-station-power-outage-2026` | 切割型潜水排污泵 | B | 上级变电所停电属外部供电故障，非泵本体，按 B 级参考 |
| `kunming-main-city-sludge-centrate-2024` | 卧螺离心机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `lake-george-oversized-pump-vibration-2008` | 切割型潜水排污泵 | B | 上湖污水提升站长轴泵与潜水切割泵同属污水提升泵但结构不同，仅“选型过大/关小出口阀→振动/噪声”参考，B 级 |
| `lanzhou-petrochemical-carbonate-pump-2020` | 隔膜计量泵 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `league-city-swrf-step-screen-gearbox-2025` | 转鼓式格栅除污机 | B | 阶梯格栅与转鼓格栅结构不同，按 B 级参考 |
| `li-lin-wwtp-2026` | 罗茨鼓风机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `liang-duo-lan-2009` | 罗茨鼓风机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `liu-xiangbin-wwtp-grating` | 回转式格栅清污机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `lugouqiao-decanter-operation-2006` | 卧螺离心机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `luohe-shabei-coarse-screen-jam-2025` | 转鼓式格栅除污机 | B | 粗格栅类型未写明，与转鼓格栅结构不同，按 B 级参考 |
| `luohe-shanan-aeration-motor-overheat-2025` | 转鼓式格栅除污机 | C | 曝气设备电机与格栅电机属不同设备，仅“环境高温→电机过热”通用机理，C 级 |
| `luoyang-drainage-qw-pump-faults` | 切割型潜水排污泵 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `lv-wei-shaftless-screw-idle-wear-2007` | 转鼓式格栅除污机 | C | 无轴螺旋输送器与转鼓格栅属不同设备，C 级 |
| `matou-coal-prep-filtrate-2020` | 板框压滤机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `meishan-sc303-screw-press-2016` | 叠螺式污泥脱水机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `miao-ping-2023` | 叠螺式污泥脱水机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `nanchang-metro-submersible-pump-faults-2015` | 潜水排污泵 | B | 地铁区间废水泵房潜水排污泵，跨行业/跨品牌，仅“自耦装置连接错位漏水→排水能力下降、叶轮固定螺杆防松不足→叶轮松动”机理；原文无品牌型号/具体泵房/机号/单次日期，闭式单叶片叶轮、楔卡式耦合与 DESMI XP 结构不能直接等同，同案 2 次引用，B 级 |
| `nanjing-flygt-2021` | 切割型潜水排污泵、潜水排污泵 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `nanxun-power-plant-air-solenoid-2025` | 叠螺式污泥脱水机 | C | 电厂污泥输送泵进口空气电磁阀，非叠螺机本体电磁阀，跨设备/阀门类型，C 级 |
| `ningbo-zhongjin-petrochemical-decanter-2019` | 卧螺离心机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `ningxia-sinopec-centrifuge-liner-2023` | 卧螺离心机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `northumbrian-seaham-drum-screen-overload-2019` | 转鼓式格栅除污机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `process-paifang-pump-overheat-2024` | 潜水排污泵 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `puyang-wwtp-flygt-cycling-2014` | 潜水排污泵 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `qiantang-wwtp-screw-pump-pressure-2011` | 螺杆泵（污泥/加药输送） | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `rde-korolev-3400-805-2021` | 潜水排污泵 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `rose-creek-voltage-imbalance-2016` | 切割型潜水排污泵 | A | 同功能同结构同类型跨品牌（Grundfos 潜水污水泵），仅“电源相位不平衡→保护报警停机”机理；不套型号参数/阈值 |
| `saarland-intake-pumps-wear-2016` | 切割型潜水排污泵 | B | 单流道叶轮进水泵与潜水切割泵同属泵类但结构/水力型式不同，仅“耐磨环磨损/效率下降”参考，B 级 |
| `safehoo-dingpai-pump-2019` | 潜水排污泵 | B | 电厂定排热水潜水泵与污水潜污泵用途/介质不同，按 B 级参考 |
| `sandashuitang-belt-filter-2013` | 带式压滤机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `scotts-valley-wwtp-screw-pump-ragging-2025` | 螺杆泵（污泥/加药输送） | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `sdblower-safety-valve-2021` | 罗茨鼓风机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `shanghai-minhang-waterworks-differential-test` | 卧螺离心机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `shanghai-waterworks-screw-wear-2025` | 叠螺式污泥脱水机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `shanghai-xinghuo-sludge-valve` | 潜水排污泵 | B | 水厂污泥泵电动闸阀与 XFP 潜污泵泵型不同，仅闸阀开度机理通用，按 B 级参考 |
| `shangjingtao-scraper-bolt-derail-2013` | 中心传动刮泥机 | B | 周边传动刮泥机与中心传动刮泥机结构不同，按 B 级参考 |
| `shaoxing-centrifuge-retrofit-2014` | 卧螺离心机 | B | 液压差速卧螺离心机与智楷双电机/差速器结构不同，按 B 级参考 |
| `shaoxing-phase2-centrifuge-2020` | 卧螺离心机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `sheboygan-indiana-lift-station-check-valve-2009` | 切割型潜水排污泵 | B | Sheboygan 提升泵站（原文未写泵品牌型号/泵型、是否潜水未确认），仅“出口止回阀堵塞→无流量/部分流量→清除后恢复”参考；同案在 S03 low-performance 10-r23、no-flow 10-r14 引用 2 次，不套 60 hp/115% FLA |
| `shenyang-shengyuan-wwtp-blockage-2024` | 卧螺离心机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `shi-yong-2021` | 切割型潜水排污泵、潜水排污泵 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `shijiazhuang-fiber-2021` | 切割型潜水排污泵、潜水排污泵 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `shuifu-yuntianhua-plate-filter-2025` | 板框压滤机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `skinner-belt-filter-1992` | 带式压滤机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `sohu-blower-reverse-2019` | 罗茨鼓风机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `songyuan-jiangbei-wwtp-scraper-bracket-bolt-2018` | 中心传动刮泥机 | B | 刮泥机结构型式未写明，与中心传动结构不同，按 B 级参考 |
| `suolei-drum-screen-2025` | 回转式格栅清污机 | B | 转鼓格栅与兰江回转式格栅结构不同，按 B 级参考 |
| `suqian-2nd-waterworks-scraper-anchor-bolt-2014` | 中心传动刮泥机 | B | 往复式刮泥机与中心传动刮泥机结构不同，按 B 级参考 |
| `suqian-2nd-waterworks-scraper-bolt-loose-2015` | 中心传动刮泥机 | B | 往复/平流式刮泥机与中心传动刮泥机结构不同，按 B 级参考 |
| `suqian-no1-waterworks-plate-filter-2016` | 板框压滤机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `suqian-no2-waterworks-plate-filter-2015` | 板框压滤机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `tahsis-lift-station-single-phase-2024` | 切割型潜水排污泵 | A | 同功能同结构同类型跨品牌（Flygt 3153.095 潜水排污泵），仅“缺相→定子烧毁/停运换泵”机理；不套 15 HP/230 V/456 叶轮等参数 |
| `taishan-crf-pump-overload-2023` | 切割型潜水排污泵 | B | 核电站 CRF 清水潜水泵与污水切割潜污泵用途/泵型不同，按 B 级参考 |
| `taiyuan-fendong-impeller-2026` | 切割型潜水排污泵 | B | 内回流泵泵型未写明，同属泵类；不能确认同结构，按 B 级参考 |
| `tang-jian-2011` | 罗茨鼓风机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `tangshan-sanyou-lubricant-temp-2026` | 卧螺离心机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `tangxia-wwtp-aeration-retrofit-2022` | 罗茨鼓风机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `terneuzen-wwtp-pcp-backpressure` | 潜水排污泵、螺杆泵（污泥/加药输送） | A（螺杆泵）/C（潜污泵） | 对螺杆泵条目为 A 级同类型；对潜水排污泵条目为 C 级跨泵型（容积式螺杆泵→离心潜污泵） |
| `thief-river-falls-lift-station-bearing-2013` | 切割型潜水排污泵 | A | Thief River Falls 9 号提升站 75 hp 潜水污水泵与潜水切割泵同类型；原文只写 bearing failure 未写“电机轴承”，仅“轴承故障→显著噪声”参考，不套 75/80 hp 或流量数值 |
| `tianzhuang-coal-prep-filter-press-2013` | 板框压滤机 | B | 快开式压滤机与板框压滤机结构不同，按 B 级参考 |
| `tongliao-pump-station-2020` | 切割型潜水排污泵、潜水排污泵 | B | 泵站止回阀故障非泵本体，按 B 级参考 |
| `tongxiang-lift-pump-impeller-2021` | 切割型潜水排污泵 | A | 同功能同结构同类型跨品牌（ABS 潜水提升泵），仅“叶轮磨损→流量偏小、换叶轮恢复”机理；不套型号/数值 |
| `tongxiang-shenhe-screw-pump-wear-2021` | 螺杆泵（污泥/加药输送） | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `toronto-trunk-sewer-bypass-air-entrapment` | 切割型潜水排污泵 | C | 多伦多施工旁通立式涡轮泵与污水厂固定潜水切割泵跨应用/跨结构，仅“排出管高点积气→性能下降”通用机理；原文另列多项系统缺陷，C 级低置信 |
| `urumqi-petrochemical-decanter-bearing-2021` | 卧螺离心机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `villagecreek-belt-filter-2014` | 带式压滤机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `weicun-waterworks-screw-pump-seal-2024` | 螺杆泵（污泥/加药输送） | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `wenjiang-tech-park-wwtp-feed-optimization-2024` | 卧螺离心机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `wenzhou-central-wwtp-overload-noise-2024` | 卧螺离心机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `westfalia-ucc450-motor-failure-2021` | 卧螺离心机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `williams-monaco-wwtp-bearing-wear-2012` | 切割型潜水排污泵 | B | Williams-Monaco 污水厂干坑安装潜水排污泵与湿式潜水切割泵安装/冷却工况不同，仅“密封失效→轴承加速磨损→振动”参考；不套 60 hp/节电数值，B 级 |
| `wuhan-yingwuhu-screen-overload-2018` | 转鼓式格栅除污机 | B | 链条式格栅与转鼓格栅结构不同，按 B 级参考 |
| `wusong-wwtp-screw-pump-1998` | 螺杆泵（污泥/加药输送） | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `wwdmag-flygt-james-island-2015` | 切割型潜水排污泵、潜水排污泵 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `wwdmag-flygt-ottawa-2020` | 切割型潜水排污泵、潜水排污泵 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `xian-14th-reclaimed-water-plant-screw-press-clog-2025` | 转鼓式格栅除污机 | C | 网板式螺旋压榨机与转鼓格栅属不同设备，C 级 |
| `xian-ning-2020` | 切割型潜水排污泵、潜水排污泵 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `xian-qujiang-waterworks-scraper-washer-2014` | 中心传动刮泥机 | B | 双钢丝绳牵引刮泥机与中心传动刮泥机结构不同，按 B 级参考 |
| `xiangban-belt-filter-2002` | 带式压滤机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `xiangyang-mawangmiao-pump-screw-2024` | 叠螺式污泥脱水机 | C | 水厂排污泵泵体螺丝松动与叠螺机属不同设备，C 级 |
| `xiannvhe-waterworks-inverter-parameter-2025` | 卧螺离心机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `xinjiang-huatai-filter-press-2012` | 板框压滤机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `xu-jia-jian-2001` | 罗茨鼓风机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `yangzi-petrochemical-830-bearing-2017` | 潜水排污泵 | B | 水厂排江泵与 WQ 潜污泵泵型不同，仅轴承润滑脂乳化机理通用，按 B 级参考 |
| `yibin-4th-waterworks-scraper-motor-line-2017` | 中心传动刮泥机 | B | 平流/桁架式刮泥机与中心传动刮泥机结构不同，按 B 级参考 |
| `yibin-check-valve-2015` | 切割型潜水排污泵、潜水排污泵 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `yiyang-zilongjun-2025` | 切割型潜水排污泵、潜水排污泵 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `yu-ming-2012` | 罗茨鼓风机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `yuan-bao-guo-2023` | 切割型潜水排污泵、潜水排污泵 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `yuanling-waterworks-phase-reversal-2023` | 切割型潜水排污泵 | C | 供水泵房泵与切割潜污泵跨泵型/跨行业，仅相序改变→反转机理通用，C 级 |
| `zhaner-shenyang` | 罗茨鼓风机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `zhang-hui-2024` | 切割型潜水排污泵、潜水排污泵 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `zhang-shuhong-2004` | 回转式格栅清污机 | B | 背耙式格栅与回转式格栅结构不同，按 B 级参考 |
| `zhongtai-coking-quick-open-filter-press-2018` | 板框压滤机 | B | 快开式压滤机与板框压滤机结构不同，按 B 级参考 |
| `zhongtian-wwtp-2026` | 罗茨鼓风机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
| `zhuyingchun-andritz-d5lx-2022` | 卧螺离心机 | A | 同功能同结构同类型跨品牌，可跨品牌借用；不套型号参数/阈值 |
