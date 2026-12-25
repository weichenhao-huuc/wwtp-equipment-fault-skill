# 污水厂设备故障排故 Skill

一个给 AI Agent 用的**设备故障排故知识包**：把设备厂家说明书里的“故障现象—原因—排除方法”表，改写成**能一步步追问的决策树**，每条原因都带原文出处；安全红线用《城镇污水处理厂运行、维护及安全技术规程》（CJJ 60-2011）条文原文。

- 对象是**设备本体故障**（泵、格栅、鼓风机……），不是工艺异常诊断（出水超标、污泥膨胀那类明确不接）。
- **零大模型调用、零密钥**：仓库里只有知识条目 + 纯 Python 脚本，模型由宿主 Agent 自带。

> 当前状态：**v2 试点（4 类设备、20 个 active 系列 + 2 个 planned 系列）** —— 潜水排污泵：**Sulzer J / JS / J LS**（J4、J7、JS4、JS7、JS8、J4 LS、J7 LS）4 个现象 / 19 条原因，**DESMI XP**（铭牌 XP 开头，如 XP100-70-12/5.5/4）5 个现象 / 31 条原因，**格兰富 SL1 / SLV**（1.1–11 kW，50/60 Hz DIN，8 类故障表全覆盖）8 个现象 / 26 条原因，**KSB Amarex N**（DN 50–100，2 极 002–042 / 4 极 004–044，无 ATEX）5 个现象 / 34 条原因（表 27 的 A–E 五类故障全覆盖），**Xylem Flygt 3102 / 3127 / 3085 / 3069**（英文 IOM 90016001_2.0 / 90016101_2.0 / 898548_10.0 / 885842_25.0，含 Adaptive N™ 或 D/F/M/N 液压）与 **Xylem Flygt 3171**（西班牙文手册 90049305_1.0，覆盖 3171.091/.095/.181/.185/.350/.360/.390/.660/.670/.800/.810/.820/.830/.840/.860 共 15 个型号，含 N / F Abono / F Desmenuzador 液压；3171.350/.390 为切碎液压，按切割型现场对待，但 15 个型号共用同一张故障表、当前未单列切割条目）与 **Xylem Flygt 3202**（英文 IOM 894445_22.0，覆盖 3202.090/.095/.180/.185/.350/.390/.660/.670/.800/.810/.820/.830/.840/.850/.860/.870 共 16 个型号，N/F 共用故障表；3202.350/.390 为 Hard-Iron™ Chopper 切割型，当前未单列切割条目）与 **Xylem Flygt 3301**（西班牙文 IOM 90049605_1.0，第 3.1 节列 3301.090/.095/.180/.185/.660/.670/.800/.810/.820/.830 共 10 个型号，均为 N 液压；技术规格 883456_6.0 另列 .860/.870，未在本 IOM 型号表内）与 **Xylem Flygt 3312**（俄文共用 IOM 887315_5.0，覆盖 N3231/N3306/N3312/N3356/N3400 五个 N 液压型号，本系列只收 N3312；驱动单元分 ≤1 kV 与 1.2–6.6 kV，冷却/密封润滑按驱动单元分水+油或水乙二醇）各 5 个现象 / 23 条原因（第 7 章故障排查 7.2–7.6 或 7.1–7.5）；切割型潜水排污泵：**Xylem Flygt 3153**（3153.350/.390 为 Hard-Iron™ Chopper 切割型，德文 IOM 895519_13.0 第 7 章摘录 + 项目中文翻译）5 个现象 / 23 条原因，**KSB Amarex N S 32-160**（切割型，手册 2563.86/06-ZH-CHS，无 ATEX，结构尺寸 32-160、叶轮 S、材料 G）5 个现象 / 33 条原因（第 8 章表 22，19 行，比 Amarex N 表 27 少“泄漏监控装置”一行），**上海连成 WQX**（14 个型号，40WQX7-7-0.75 至 65WQX30-30-7.5）4 个现象 / 18 条原因；非泵类试点 **格栅机**：**南京兰江泵业 回转式格栅清污机** 4 个现象 / 10 条原因（厂商技术文章摘录，网页资料，不是正式 PDF 说明书；用于验证“未知设备定位 → 新大类 → 子类 → 条目”整条路径）；**鼓风设备**：**山东华东风机 HDSR 系列三叶罗茨鼓风机**（HDSR-50 至 HDSR-300）10 个现象 / 42 条原因（厂家使用说明书第九章故障表，风机侧 + 电机侧全表覆盖），**百事德 BKW 型三叶罗茨鼓风机** 5 个现象 / 26 条原因（厂家使用说明书第七章故障表；第三方文档站托管的 PDF 全文，来源性质已在手册摘录中标注），**章丘市锦工机械 JGR 系列三叶罗茨鼓风机**（JGR-50(H) 至 JGR-250HB，12 个型号）10 个现象 / 42 条原因（厂家官网 16 页正式 PDF 第九章故障表，含“*排气压力突然上升”脚注子表），**山东章丘丰源机械 FSR 系列罗茨鼓风机**（普通/高压系列，FSR40/50/65/80/100 等，覆盖口径 Φ40–Φ650）9 个现象 / 32 条原因（28 页正式 PDF 第八章故障表，第三方环保公司网站托管的厂家说明书）。共 **114 条故障条目、520 条原因**，全部逐字出自对应厂商资料摘录并带原文出处；另补 **59 篇公开维修案例（L2）** 作为旁证（水泵 29 篇、罗茨风机 24 篇、格栅 6 篇；已引用 49 篇，另 10 篇为写明具体型号的 WWTP 公开维修/采购/论坛/厂商项目边界记录）；114 条故障条目中 106 条、520 条原因中 160 条已有至少 1 条案例旁证（共 195 次引用），剩余 8 条零案例条目为 Flygt 3312 的 5 条（本轮 23 个 cause_key 均未找到可挂公开案例，2 篇型号级记录仅作无故障边界）、HDSR 电机不转、HDSR 漏油、锦工漏油；安全门引 CJJ 60-2011。设备目录 `references/catalog.yaml`（8 大类 17 子类，其中普通潜水排污泵 12 个 active 系列、切割型潜水排污泵 3 个 active 系列、Flygt N（其他型号）1 个 planned 系列、百事德 BK 1 个 planned 系列、格栅 `bar-screen` 1 个 active 系列、罗茨鼓风机 4 个 active 系列 + 1 个 planned 系列，其他设备 planned）+ `scripts/resolve.py` 未知设备定位 + `lookup.py` 按系列过滤，见 `docs/framework.md`。早期 CJJ 60 条文版 3 条已移到 `references/_archive_v1/`，只作对照。
>
> 为什么换源：CJJ 60 是“应…”的义务条款，不是“坏成什么样、怎么查”的排故知识；排故知识在厂家型号手册的故障表和现场案例里。CJJ 60 现在只当安全门和阈值用。

## 和最近的邻居差在哪

| | [wastewater-ops-agent](https://github.com/xianyouxupeng/wastewater-ops-agent) | 本项目 |
|---|---|---|
| 覆盖面 | 10 条故障树，其中 8 条是**工艺异常**（氨氮/COD/TN/TP 超标、污泥膨胀、生物泡沫、二沉池漂泥、污泥老化），设备类只有曝气系统 1 条 | 只做**设备本体故障**，并下钻到**型号**（`applies_to` 写明品牌/系列/型号） |
| 形态 | 静态故障树 + Streamlit 应用，必须接 Ollama 或在线 API | **追问树**：一次只问一个问题，走 `then / conclude / see / other` 四种落点；Skill 包离线可跑，宿主自带模型 |
| 溯源 | 大量引用“厂内SOP-A03/B01/E01”这类不可核编号 | 每条原因 `quote` 逐字出自厂家说明书摘录，`validate.py` 去空白后子串比对，对不上 CI 就红；59 篇补充维修案例的 `quote` 同样逐字出自 `references/cases/` 摘录并带题录；安全条款逐字出自 CJJ 60 摘录 |
| 质量保证 | `validate.py` 65 条全过 | `validate.py` 114 条全过；结构+追问树可达性+引文校验+目录校验 + `eval.py` 跑检索分类、设备定位和追问路径（893 项），GitHub Actions 自动跑 |

## 仓库结构

```
├── SKILL.md                    # 给宿主 Agent 的说明书：流程、输出模板、硬规则
├── references/
│   ├── catalog.yaml            # 设备目录：大类→子类→品牌系列→条目索引（含位置/特征/别称）
│   ├── schema.md               # 条目字段定义与校验规则
│   ├── manuals/
│   │   ├── sulzer-j-series.md  # 厂家说明书摘录（表6故障排除表、表5 C.W.L.、绝缘电阻等）
│   │   ├── desmi-xp.md         # DESMI XP 说明书摘录（第7节故障诊断表，多源对照用）
│   │   ├── liancheng-wqx.md    # 连成 WQX 说明书摘录（4 类故障表，已建条目）
│   │   ├── grundfos-sl1-slv.md # 格兰富 SL1/SLV 说明书摘录（第 10 节 8 类故障表，已建条目）
│   │   ├── ksb-amarex-n.md     # KSB Amarex N 说明书摘录（第 8 章表 27 故障帮助，已建条目）
│   │   ├── flygt-3102.md       # Flygt 3102 英文 IOM 第 7 章摘录（英文原文 + 项目中文翻译）
│   │   ├── flygt-3127.md       # Flygt 3127 英文 IOM 第 7 章摘录（英文原文 + 项目中文翻译）
│   │   ├── flygt-3085.md       # Flygt 3085 英文 IOM 第 7 章摘录（英文原文 + 项目中文翻译）
│   │   ├── flygt-3069.md       # Flygt 3069 英文 IOM 第 7 章摘录（英文原文 + 项目中文翻译）
│   │   ├── flygt-3171.md       # Flygt 3171 西班牙文 IOM 第 7 章摘录（西班牙文原文 + 项目中文翻译）
│   │   ├── flygt-3202.md       # Flygt 3202 英文 IOM 第 7 章摘录（英文原文 + 项目中文翻译，72 页在线版）
│   │   ├── flygt-3301.md       # Flygt 3301 西班牙文 IOM 第 7 章摘录（西班牙文原文 + 项目中文翻译，86 页）
│   │   ├── flygt-3312.md       # Flygt 3312 俄文 IOM 第 7 章摘录（俄文原文 + 项目中文翻译，164 页，N 液压共用手册，仅收 N3312）
│   │   ├── flygt-3153.md       # Flygt 3153 德文 IOM 第 7 章摘录（德文原文 + 项目中文翻译）
│   │   ├── huadong-hdsr.md     # 华东风机 HDSR 罗茨鼓风机说明书摘录（第九章故障表）
│   │   ├── baishide-bkw.md     # 百事德 BKW 型罗茨鼓风机说明书摘录（第七章故障表）
│   │   ├── jingong-jgr.md      # 章丘锦工 JGR 系列三叶罗茨鼓风机说明书摘录（第九章故障表+脚注子表）
│   │   ├── fengyuan-fsr.md     # 山东章丘丰源 FSR 系列罗茨鼓风机说明书摘录（第八章故障表）
│   │   └── lanjiang-rotary-screen.md  # 南京兰江泵业回转式格栅清污机厂商技术文章摘录（安装/维保/4条故障表）
│   ├── standards/
│   │   └── cjj60-excerpts.txt  # CJJ 60 条文摘录（现只用于 safety 安全门）
│   ├── cases/                  # L2 公开维修案例摘录（59 篇，逐字摘录+题录）
│   │   ├── xylem-swan-river-3171-2015.md # Flygt NZ-3171 替换受潮短路旧泵（厂商案例，3171 系列型号级记录，故障在旧泵）
│   │   ├── cqswjt-wulong-np3171-2025.md # 武隆厂采购原泵 NP3171.181MT433（采购公告，无故障描述，型号级边界记录，未挂原因）
│   │   ├── xylem-northumbrian-n3202.md # Xylem 官方案例：Northumbrian Water 泵站 N3202 节能记录（无故障描述，型号级边界记录，未挂原因）
│   │   ├── xylem-bromstensstaden-3301.md # Xylem 官方案例：斯德哥尔摩新建泵站安装 3 台 Flygt 3301（无故障描述，型号级边界记录，未挂原因）
│   │   ├── santacruz-puerto-deseado-3301-2025.md # 阿根廷圣克鲁斯省政府新闻：Puerto Deseado 泵站清淤防堵、优化 Flygt 3301 运行（无故障描述，型号级边界记录，未挂原因）
│   │   ├── xylem-onondaga-n3312-2018.md # Xylem 官方案例：纽约 Onondaga County 泵站 2 台 Flygt N3312 旁通 7 个月（无故障描述，型号级边界记录，未挂原因）
│   │   ├── xylem-columbia-n3312-2021.md # Xylem Rental 官方案例：田纳西 Columbia 1 台 Flygt N3312 旁通 8 个月（无 N3312 故障描述，型号级边界记录，未挂原因）
│   │   ├── huang-jie-2001.md       # 电机腔凝水→绝缘不达标→跳闸（水泵技术）
│   │   ├── zhang-hui-2024.md       # 叶轮堵转/缺相烧毁（电器工业）
│   │   ├── hu-kai-2025.md          # 干转故障报警（工业案例库）
│   │   ├── guo-lin-song-2022.md    # 叶轮缠绕抱死（中国给水排水）
│   │   ├── wang-youjun.md          # 流量不足五类原因：口环磨损/叶轮堵塞
│   │   ├── yuan-bao-guo-2023.md    # 排水泵站潜污泵轴承/叶片磨损，靠噪音振动发现（期刊网）
│   │   ├── shi-yong-2021.md        # 机械密封损坏→油室进水→保护停机
│   │   ├── yu-ming-2012.md         # 罗茨风机叶轮损坏/同步齿轮断齿/振动噪声超标（风机技术）
│   │   ├── chen-lin-qiong-2018.md  # 罗茨风机轴承损坏频谱分析及现场处理（工业、生产）
│   │   ├── kang-ning-2016.md       # 罗茨风机出口管线堵塞→电流高、前轴承温度高跳闸（中国高新技术企业）
│   │   ├── liang-duo-lan-2009.md   # 罗茨风机转子腐蚀磨损/间隙增大/两转子撞击（河南化工）
│   │   ├── tang-jian-2011.md       # 罗茨风机齿轮箱密封失效→漏煤气带油（冶金动力）
│   │   ├── xu-jia-jian-2001.md     # 进口罗茨风机甩油盘松动→轴承缺油→断轴（水泥工程）
│   │   ├── huang-gang-2025.md      # 潜污泵叶轮堵塞+轴承破损→电流高、流量降（黄冈水务）
│   │   ├── xian-ning-2020.md       # 污泥池潜污泵叶轮异物堵塞/卡死→流量减少/不转（咸宁水务）
│   │   ├── jin-gong-jgr125-2021.md # 污水站 JGR-125 曝气风机出口压力高+地下池缺排气口→电机过载（锦工厂商案例）
│   │   ├── han-chuan-2025.md       # 污水站罗茨风机齿轮油牌号错+电机轴承缺脂→启动困难/异响（格林环保）
│   │   ├── kaopu-wwtp-2026.md      # 污水站曝气罗茨风机半年未换油+受潮锈蚀→盘车卡滞/异响/出口压力低（维修企业案例）
│   │   ├── zhongtian-wwtp-2026.md  # 污水厂罗茨风机叶轮点蚀积垢+同步齿轮/轴承磨损→风量降/异响/温升（维修企业宣传案例）
│   │   ├── tai-yuan-wwtp-2026.md   # 太原城南污水厂罗茨风机专项预防性维保（皮带/轴承/滤棉/润滑油）
│   │   ├── li-lin-wwtp-2026.md     # 惠州沥林八厂 2# 罗茨风机轴承磨损+超负荷→转子偏移→叶轮摩擦/无法运转（政府询价函，无型号）
│   │   ├── xi-feng-hang-2026.md    # 喜丰航污水厂 2 台曝气风机 BKW8016+S32 三叶/墙板磨损→性能下降（采购询价，型号级，未挂原因）
│   │   ├── xauat-grb125-2024.md    # 西安建大草堂污水厂 GRB-125 曝气风机更换齿轮/叶轮/轴承（采购公告，型号级，未挂原因）
│   │   ├── zxhn-bk5006-2026.md     # 孝南项目 6 厂区 8 台百事德 BK5006 委外维修（采购公告，无故障描述，型号级，未挂原因）
│   │   ├── bo-tuo-bang-bk5006-2020.md # 百事德 BK5006 备用风机故障灯亮→接触器线松发热（论坛 UGC，电气控制边界，未挂本体原因）
│   │   ├── nanjing-flygt-2021.md   # Flygt Steady 潜污泵机封磨损→油室/电机腔进水；上轴承跑外圆→转子扫膛→烧毁（维修企业自述）
│   │   ├── wwdmag-grundfos-2015.md # Grundfos SL1/SLV 提升泵站油脂球/抹布/施工垃圾堵塞→运行时间拉长（行业媒体）
│   │   ├── jiangsu-water-screen-2025.md # 回转式清污机单侧齿耙卡阻→齿耙倾斜、主链条脱槽（江苏水利，泵站场景）
│   │   ├── hua-dong-wwtp-2019.md   # 污水厂 125 口径曝气风机出口 55 kPa+地下池缺排气口→过载（华东风机，同 JGR-125 案例）
│   │   └── kaopu-bkw-2026.md       # 百事德风机轴承点蚀/游隙超标→金属敲击声、轴承座温升（维修企业复盘，无型号）
│   ├── faults/
│   │   ├── pump-sulzer-j-no-start.yaml   # 泵无法启动
│   │   ├── pump-sulzer-j-trip.yaml       # 启动即停（电机保护器动作）
│   │   ├── pump-sulzer-j-low-flow.yaml   # 扬程和泵送量偏低
│   │   ├── pump-sulzer-j-noise.yaml      # 噪音或振动
│   │   ├── pump-desmi-xp-no-start.yaml   # DESMI XP 无法启动
│   │   ├── pump-desmi-xp-trip.yaml       # DESMI XP 启动即停
│   │   ├── pump-desmi-xp-low-flow.yaml   # DESMI XP 流量不足
│   │   ├── pump-desmi-xp-noise.yaml      # DESMI XP 振动/噪音
│   │   ├── pump-desmi-xp-oil-seal.yaml   # DESMI XP 油室乳化/油位低
│   │   ├── pump-grundfos-sl-no-start.yaml   # 格兰富 SL1/SLV 电机不启动
│   │   ├── pump-grundfos-sl-trip.yaml       # 格兰富 SL1/SLV 运行不久保护断路器跳闸
│   │   ├── pump-grundfos-sl-thermal-trip.yaml # 格兰富 SL1/SLV 热敏开关不久跳闸
│   │   ├── pump-grundfos-sl-low-performance.yaml # 格兰富 SL1/SLV 低于标准性能/功率
│   │   ├── pump-grundfos-sl-no-water.yaml   # 格兰富 SL1/SLV 运转但不泵送液体
│   │   ├── pump-grundfos-sl-slv-high-power.yaml # 格兰富 SLV 功耗大
│   │   ├── pump-grundfos-sl-noise.yaml      # 格兰富 SL1 噪音和振动过度
│   │   ├── pump-grundfos-sl-clog.yaml       # 格兰富 SL1/SLV 水泵堵塞
│   │   ├── pump-ksb-amarex-no-liquid.yaml   # KSB Amarex N 泵运行但不输送液体
│   │   ├── pump-ksb-amarex-low-flow.yaml    # KSB Amarex N 输送流量太小
│   │   ├── pump-ksb-amarex-overcurrent.yaml # KSB Amarex N 电流/功率消耗过大
│   │   ├── pump-ksb-amarex-low-head.yaml    # KSB Amarex N 扬程偏低
│   │   ├── pump-ksb-amarex-vibration-noise.yaml # KSB Amarex N 振动和噪声
│   │   ├── pump-flygt-3102-no-start.yaml    # Flygt 3102 泵不启动
│   │   ├── pump-flygt-3102-wont-stop.yaml   # Flygt 3102 使用液位传感器时泵不停止
│   │   ├── pump-flygt-3102-rapid-cycle.yaml # Flygt 3102 快速循环启停
│   │   ├── pump-flygt-3102-trip.yaml        # Flygt 3102 运行但电机保护跳闸
│   │   ├── pump-flygt-3102-low-flow.yaml    # Flygt 3102 输送水量太小或不出水
│   │   ├── pump-flygt-3127-*.yaml           # Flygt 3127 5 条（泵不启动/不停止/快速循环/跳闸/不出水）
│   │   ├── pump-flygt-3085-*.yaml           # Flygt 3085 5 条（同上）
│   │   ├── pump-flygt-3069-*.yaml           # Flygt 3069 5 条（同上）
│   │   ├── pump-flygt-3171-*.yaml           # Flygt 3171 5 条（同上，西班牙文手册 90049305_1.0）
│   │   ├── pump-flygt-3202-*.yaml           # Flygt 3202 5 条（同上，英文 IOM 894445_22.0）
│   │   ├── pump-flygt-3301-*.yaml           # Flygt 3301 5 条（同上，西班牙文 IOM 90049605_1.0）
│   │   ├── pump-flygt-3312-*.yaml           # Flygt 3312 5 条（同上，俄文 IOM 887315_5.0，仅收 N3312）
│   │   ├── pump-liancheng-wqx-low-flow.yaml  # 连成 WQX 流量不足或不出水
│   │   ├── pump-liancheng-wqx-no-start.yaml  # 连成 WQX 不能起动
│   │   ├── pump-liancheng-wqx-stator-burn.yaml # 连成 WQX 定子烧坏
│   │   ├── pump-liancheng-wqx-overcurrent.yaml # 连成 WQX 电流过大
│   │   ├── screen-lanjiang-overload.yaml # 格栅过载报警、停机（卡阻/链条过紧）
│   │   ├── screen-lanjiang-chain-deviation.yaml # 格栅链条跑偏、单边磨损
│   │   ├── screen-lanjiang-poor-discharge.yaml  # 格栅卸渣不净、杂物粘连耙齿
│   │   ├── screen-lanjiang-noise.yaml    # 格栅运行异响、振动大
│   │   ├── blower-hdsr-*.yaml             # 华东风机 HDSR 罗茨鼓风机 10 条（风机不转/异响振动/过热/气流不足/超压/漏油/电机不转/反转/电机过热/转速过低）
│   │   ├── blower-bkw-*.yaml              # 百事德 BKW 罗茨鼓风机 5 条（不转/异响振动/过热/漏油/风量不足）
│   │   ├── blower-jingong-*.yaml          # 锦工 JGR 罗茨鼓风机 10 条（不转/异响/过热/风量不足/漏油/电机不转/反转/过热/转速低/超压）
│   │   ├── blower-fengyuan-*.yaml         # 丰源 FSR 罗茨鼓风机 9 条（风量不足/超流/过热/撞击声/轴承齿轮/轴叶轮/漏油/振动/安全阀失灵）
│   └── _archive_v1/            # 早期 CJJ 60 条文版 3 条，不参与校验
├── scripts/
│   ├── resolve.py              # 未知设备定位：型号/子类/大类/没认出，不猜
│   ├── catalog.py              # 设备目录查询：list / show
│   ├── lookup.py               # 零模型检索：先按型号锁定系列，再关键词打分
│   ├── triage.py               # 追问树执行器：按 answers 沿 triage 走到结论
│   ├── validate.py             # 结构 + 追问树完整性 + 引文逐字 + 目录一致性校验
│   └── eval.py                 # 跑 tests/ 下三个种子集：检索分类 + 设备定位 + 追问路径
├── tests/
│   ├── cases.jsonl             # 131 题：检索分类（120 diagnose + 6 歧义 + 4 超范围 + 1 模糊）
│   ├── identify.jsonl          # 85 题：设备定位（型号/子类/大类/待收录/未认出/多系列歧义/多设备拆句/新品牌系列）
│   └── triage_paths.jsonl      # 677 条：追问树有效路径（Sulzer 26 + DESMI 38 + 兰江格栅 14 + 连成 WQX 22 + 格兰富 34 + KSB Amarex N 40 + KSB Amarex N S 32-160 33 + Flygt 3102 28 + Flygt 3127 28 + Flygt 3085 28 + Flygt 3069 28 + Flygt 3171 34 + Flygt 3202 34 + Flygt 3301 34 + Flygt 3312 34 + Flygt 3153 28 + 华东风机 HDSR 57 + 百事德 BKW 33 + 锦工 JGR 56 + 丰源 FSR 42）
├── docs/
│   ├── framework.md            # 整体框架：设备目录、未知设备定位、按系列检索防串条目
│   ├── authoring-workflow.md   # 写条目的工作流 SOP（分层、triage 规则、案例、自检表、坑位）
│   ├── multisource-comparison.md  # 多品牌手册对照（含 Sulzer / DESMI XP / 连成 WQX / KSB Amarex N / N S / Flygt 等差异、阈值口径）
│   └── prior-art.md            # 动手前的查重记录
└── .github/workflows/ci.yml
```

## 用法

```bash
pip install pyyaml

# 1. 校验全部条目与目录（结构、追问树、引文逐字比对、catalog 一致性）
python scripts/validate.py
# 施工中只查刚改的系列/大类（快，不打印全库）：
python scripts/validate.py --series flygt-3312
python scripts/validate.py --category pump

# 2. 不知道设备是什么：先定位
python scripts/resolve.py "进水渠上的齿耙卡住了"
python scripts/catalog.py list

# 3. 检索一条现场描述（自动按提到的品牌/型号过滤）
python scripts/lookup.py "Sulzer J7 的泵嗡嗡响但是不转"

# 4. 按追问树走（q1 回答 b，q4 回答 a）
python scripts/triage.py pump-sulzer-j-no-start --answers "q1=b,q4=a"

# 5. 跑种子评测（检索分类 131 + 设备定位 85 + 追问路径 677 = 893 项）
python scripts/eval.py
# 施工中只跑刚改的系列/大类相关用例：
python scripts/eval.py --series flygt-3312
python scripts/eval.py --category pump
```

把 `SKILL.md` 交给能读本地文件的 Agent 宿主即可使用；脚本只是保证“不编”和“可复测”的护栏。

## 怎么新增一条

1. 在 `references/catalog.yaml` 里确认/新建子类与系列（planned 只建目录，active 才挂条目）；
2. 把用到的厂家说明书段落逐字抄进 `references/manuals/<doc>.md`（写清文档名、原文链接、摘录日期）；
3. 新建 `references/faults/<id>.yaml`，按 `schema.md` 填 `applies_to`、`triage`、`causes`、`safety`，并把 id 登记到 catalog 对应系列的 `entries`；
4. `tests/identify.jsonl` 加定位用例，`tests/cases.jsonl` 加检索用例，`tests/triage_paths.jsonl` 加路径用例；
5. 施工中先跑增量自检：`python scripts/validate.py --series <line-id>`、`python scripts/eval.py --series <line-id>`（只看本轮系列；大范围改动可用 `--category pump`）；**提交前再跑一次全量** `python scripts/validate.py` 和 `python scripts/eval.py`，全过再提交（CI 也会跑全量）。

## 路线图

- [x] 整体框架：设备目录 `catalog.yaml` + 未知设备定位 `resolve.py` + lookups 按系列过滤 + 目录校验
- [x] 潜水排污泵扩到第二本手册（DESMI XP）：5 条条目（故障 1~7 全覆盖）+ 多源对照 + 双品牌歧义检索用例
- [x] 切割型潜水排污泵：连成 WQX 4 条条目（4 类故障表全覆盖，18 条原因）+ 型号核对 + 系列检索用例
- [x] 补 L2 期刊维修案例（`type: case`，现共 59 篇，题录+摘录原句）
- [x] 降噪/振动现象补公开维修案例（袁保国 2023，跨品牌旁证）
- [x] 非泵类设备试点：格栅机（南京兰江泵业回转式格栅清污机，4 条条目 / 10 条原因，厂商技术文章摘录，验证未知设备定位 → 新大类 → 子类 → 条目整条路径）
- [x] 潜水排污泵补强（格兰富 SL1 / SLV）：8 条条目 / 26 条原因（第 10 节 10.1–10.8 全覆盖）
- [x] 潜水排污泵补强（KSB Amarex N）：5 条条目 / 34 条原因（表 27 的 A–E 五类故障全覆盖，无 ATEX，DN 50–100）
- [x] 潜水排污泵补强（Xylem Flygt 3102）：英文 IOM 手册 90016001_2.0 第 7 章摘录 + 项目中文翻译，5 条条目 / 23 条原因；无中文官方 IOM，来源性质已在手册摘录中标注
- [x] 潜水排污泵补强（Xylem Flygt 3127 / 3085）：英文 IOM 90016101_2.0 / 898548_10.0 第 7 章摘录 + 项目中文翻译，各 5 条条目 / 23 条原因
- [x] 鼓风设备首本手册（山东华东风机 HDSR 系列三叶罗茨鼓风机）：使用说明书第九章故障表，10 条条目 / 42 条原因（风机侧 + 电机侧全表覆盖）
- [x] 切割型潜水排污泵补强（Xylem Flygt 3153）：德文 IOM 895519_13.0 第 7 章摘录 + 项目中文翻译，5 条条目 / 23 条原因（3153.350/.390 为 Hard-Iron™ Chopper）
- [x] 潜水排污泵补强（Xylem Flygt 3202）：英文 IOM 894445_22.0 第 7 章 7.1–7.5，5 条条目 / 23 条原因；覆盖 16 个型号，N/F 共用故障表，3202.350/.390 为 Hard-Iron™ Chopper 切割型、当前未单列切割条目
- [x] 潜水排污泵补强（Xylem Flygt 3301）：西班牙文 IOM 90049605_1.0 第 7 章 7.2–7.6，5 条条目 / 23 条原因；IOM 型号表列 10 个型号（均为 N 液压），技术规格 883456_6.0 另列 .860/.870，差异见 docs 第 7E 节；冷却介质为冷却液非油
- [x] 潜水排污泵补强（Xylem Flygt 3312）：俄文共用 IOM 887315_5.0 第 7 章 7.1–7.5，5 条条目 / 23 条原因；手册覆盖 N3231/N3306/N3312/N3356/N3400 五个 N 液压型号，本 line 只收 N3312；与 C3312（C 系列通道叶轮泵）同名不同系列；§5.3 绝缘译句与 §6.4/§6.5 矛盾，条目按 §6.4/§6.5 并保留说明；无 N3312 独立材质表
- [ ] Flygt N 其他型号（3315 / 3356 / 3400 / 3531）：仍为 planned，需另找可溯源官方手册再写条目
- [x] 罗茨鼓风机扩品牌（百事德 BKW 型）：使用说明书第七章故障表，5 条条目 / 26 条原因（第三方文档站托管 PDF 全文，来源性质已标注）
- [x] 罗茨鼓风机扩品牌（章丘锦工 JGR 系列）：厂家官网 16 页正式 PDF 第九章故障表，10 条条目 / 42 条原因（含鼓风机侧 + 电机侧全表与“*排气压力突然上升”脚注子表）
- [x] 罗茨鼓风机扩品牌（山东章丘丰源 FSR 系列）：28 页正式 PDF 第八章故障表，9 条条目 / 32 条原因（第三方环保公司网站托管，来源性质已标注）
- [x] 补罗茨鼓风机 L2 维修案例 2 篇（虞明 2012 叶轮损坏/齿轮断齿；陈林琼 2018 轴承损坏频谱分析），挂 `blower-jingong-noise` 的对应原因作旁证
- [x] 再补 L2 案例 6 篇：罗茨风机 4 篇（康宁 2016 出口管线堵塞→轴承温度高/电流高；梁多兰 2009 转子磨损/间隙增大/两转子撞击；唐建 2011 密封失效→齿轮箱漏气带油；徐家俭 2001 甩油盘松动→轴承缺油→断轴）+ 潜污泵 2 篇（黄冈 2025 叶轮堵塞+轴承破损→电流高/流量降；咸宁 2020 叶轮异物堵塞/卡死→流量减少/不转），分别挂到丰源、锦工、百事德、KSB、连成对应原因作跨品牌旁证
- [x] 补污水处理厂/污水站罗茨风机 L2 案例 5 篇（锦工 JGR-125 过载改造、汉川污水站、靠谱精工污水站、中天嘉源污水厂、太原城南污水厂预防性维保），均标注厂商/维修企业/官方维保来源性质，挂到锦工、丰源对应原因作旁证，不新增原因、不把案例数值当型号阈值
- [x] 再补 WWTP 罗茨风机案例 3 篇：`li-lin-wwtp-2026`（惠州沥林八厂 2#，轴承磨损+长期超负荷→转子偏移→叶轮摩擦，挂丰源 `bearing-gear` c2 与 `impact` c5）；`xi-feng-hang-2026`（喜丰航污水厂 BKW8016+S32 三叶/墙板磨损→性能下降，型号级采购记录，未挂原因）；`xauat-grb125-2024`（西安建大草堂污水厂 GRB-125 更换双齿轮/主动叶轮/轴承/220# 齿轮油，型号级采购记录，未挂原因）
- [x] 补百事德 BK5006 型号级 WWTP 记录 2 篇：`zxhn-bk5006-2026`（孝南项目 6 厂区 8 台百事德 BK5006 委外维修，无故障描述，未挂原因）；`bo-tuo-bang-bk5006-2020`（污托邦论坛帖，铭牌照片 BK5006，故障灯亮最终为接触器线松发热，属电气控制回路边界，未挂风机本体原因）
- [x] 再补 L2 案例 5 篇（Flygt 南京机封/电机腔进水；格兰富 SL1/SLV 提升泵站堵塞；江苏水利回转式清污机主链条脱槽；华东风机 125 口径污水厂过载；百事德风机轴承损坏），并把 6 篇既有跨品牌案例补挂到 Flygt、格兰富、兰江、DESMI、KSB、连成、锦工未覆盖条目；零案例条目由 64 条降至 46 条，案例引用由 38 次增至 60 次
- [x] 再补 L2 案例 13 篇（格栅链条脱轨/卸渣不净/轴承异响、Flygt 不启动/低流量、格兰富堵塞→跳闸/高功耗/噪音、罗茨风机抱死/反转等），并把一批既有跨品牌案例补挂到 Flygt、格兰富、DESMI、兰江、HDSR、BKW、JGR、FSR 的零案例原因；案例文件 43 篇、引用 115 次，零案例条目由 46 条降至 16 条，有案例原因由 53 条增至 99 条
- [x] 再补 L2 案例 7 篇（Bestech 油脂堵塞液位计、通辽泵站止回阀故障、宜宾清源止回阀回水、安庆污泥泵夹气、安全网定排泵高温过热、石家庄纤维缠绕叶轮、锦工安全阀设定过低），覆盖 Flygt 四系列快速循环/不停机 8 条、格兰富不出水/热跳闸 2 条、DESMI 跳停 1 条、丰源 FSR 安全阀 1 条；案例文件 50 篇、引用 131 次，零案例条目由 16 条降至 4 条，有案例原因由 99 条增至 115 条
- [x] 再补 L2 案例 2 篇（华东风机未开阀启动后电机烧坏、福世蓝水泥厂罗茨风机齿轮箱结合面渗漏），覆盖 HDSR `not-turn`、丰源 FSR `oil-leak`；案例文件 52 篇、引用 133 次，零案例条目由 4 条降至 3 条，有案例原因由 115 条增至 117 条
- [x] 新增 KSB Amarex N S 32-160 切割型 5 条条目 / 33 条原因（手册 2563.86/06-ZH-CHS 表 22，19 行；与 Amarex N 2563.81 分开，无泄漏监控行）；active 系列 15 个、89 条条目、405 条原因，案例引用 138 次；修 `resolve.py` / `lookup.py` 同品牌长短型号包含关系优先更具体系列，`eval.py` 671 项全过
- [x] 新增 Xylem Flygt 3069 潜污泵 5 条条目 / 23 条原因（英文 IOM 885842_25.0 第 7 章 7.2–7.6，覆盖 3069.060/.0701/.0901/.160/.170/.180/.1901/.760/.7701/.8901，D/F/M/N 液压）；active 系列 16 个、94 条条目、428 条原因，案例引用 146 次；`eval.py` 709 项全过
- [x] 新增 Xylem Flygt 3171 潜污泵 5 条条目 / 23 条原因（西班牙文手册 90049305_1.0 第 7 章 7.2–7.6，覆盖 3171.091/.095/.181/.185/.350/.360/.390/.660/.670/.800/.810/.820/.830/.840/.860 共 15 个型号，N / F Abono / F Desmenuzador 液压）；新增 2 篇 L2 记录（`xylem-swan-river-3171-2015`、`cqswjt-wulong-np3171-2025`）并把 8 条既有跨品牌案例补挂 3171；active 系列 17 个、99 条条目、451 条原因，案例 54 篇、被引用 49 篇、引用 155 次；`eval.py` 755 项全过
- [x] 新增 Xylem Flygt 3202 潜污泵 5 条条目 / 23 条原因（英文 IOM 894445_22.0 第 7 章 7.1–7.5，覆盖 3202.090/.095/.180/.185/.350/.390/.660/.670/.800/.810/.820/.830/.840/.850/.860/.870 共 16 个型号，N/F 共用故障表；3202.350/.390 为 Hard-Iron™ Chopper 切割型，当前未单列切割条目）；新增 1 篇 L2 边界记录（`xylem-northumbrian-n3202`，Xylem 官方案例、无故障描述、未挂原因）并把 20 条既有跨品牌案例补挂 3202；active 系列 18 个、104 条条目、474 条原因，案例 55 篇、被引用 49 篇、引用 175 次，101/104 条目、149/474 原因有案例旁证；`eval.py` 801 项全过
- [x] 新增 Xylem Flygt 3301 潜污泵 5 条条目 / 23 条原因（西班牙文 IOM 90049605_1.0 第 7 章 7.2–7.6，覆盖 3301.090/.095/.180/.185/.660/.670/.800/.810/.820/.830 共 10 个型号，均为 N 液压；技术规格 883456_6.0 另列 .860/.870，未在本 IOM 型号表内）；新增 2 篇 L2 边界记录（`xylem-bromstensstaden-3301`、`santacruz-puerto-deseado-3301-2025`，均无故障描述、未挂原因）并把 20 条既有跨品牌案例补挂 3301；active 系列 19 个、109 条条目、497 条原因，案例 57 篇、被引用 49 篇、引用 195 次，106/109 条目、160/497 原因有案例旁证；`eval.py` 847 项全过
- [x] 新增 Xylem Flygt 3312 潜污泵 5 条条目 / 23 条原因（俄文共用 IOM 887315_5.0 第 7 章 7.1–7.5，覆盖 N3231/N3306/N3312/N3356/N3400 五个 N 液压型号，本 line 仅收 N3312；与 C3312 区分）；新增 2 篇型号级边界记录（`xylem-onondaga-n3312-2018`、`xylem-columbia-n3312-2021`，均无 N3312 故障描述、未挂原因），23 个原因均零案例、沿用 L1 手册；active 系列 20 个、114 条条目、520 条原因，案例 59 篇、被引用 49 篇、引用 195 次，106/114 条目、160/520 原因有案例旁证；`eval.py` 893 项全过
- [ ] 其他品牌罗茨鼓风机（百事德 BK 等）与其他设备：罗茨鼓风机已有 HDSR、BKW、JGR、FSR 四本，BK 仍为 planned；离心鼓风机、脱水机等仍 planned
- [ ] 覆盖设备扩到 9 类、30 题以上测试集后再写正式指标

## 免责声明

本项目为学习用途，非官方文件。摘录已尽量逐字核对，但不保证与原厂说明书、正式出版标准完全一致；现场作业请以现行有效的设备说明书、正式标准和本单位规程为准，电气作业必须由合格电工进行。任何操作须经值班长或工艺工程师确认。

## 许可

本仓库代码、知识条目与文档按 **MIT + NO CLAUDE License（MITNC-1.0）** 发布：除 Anthropic, PBC 及其关联方外，任何人可自由使用、修改、分发、商用；对 Anthropic 及其关联方（含 Claude、Claude Code、ClaudeBot 等）不授予任何权利。许可全文见 `LICENSE`，协议原文来自 [the-shop/mitnc](https://github.com/the-shop/mitnc)。

引用的厂家说明书与 CJJ 60-2011 条文，著作权属原权利人，本仓库仅作摘录引用与引用溯源。