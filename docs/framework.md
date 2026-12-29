# 整体框架：设备目录 + 现场定位 + 分系列检索

## 为什么先搭框架

现场来的一句话经常是“池子边有个东西嗡嗡响不转了”，既不知道设备是什么，也说不清大类。
而知识条目会越加越多（后面还有格栅、鼓风机、脱水机……），如果检索直接在 `references/faults/*.yaml` 里按关键词乱扫，很快会出两个问题：

1. **答不出“这是什么设备”**：没有设备身份，后面的追问树无法确定能不能用；
2. **跨品牌串条目**：DESMI 的“噪音 7 条原因”套到 Sulzer 上，或者格栅的“卡阻”套到泵上——原因、阈值、处置都不一样，属于编造。

所以框架分三层：**目录是索引、resolve 做定位、lookup 按系列检索**。

## 三层结构

```
references/catalog.yaml
  category（大类：泵类 / 格栅 / 鼓风曝气 / 冷却换热 / 排泥刮泥 / 污泥脱水 / 加药搅拌 / 输送 / 阀门闸门）
    └ type（子类：潜水排污泵 / 切割型潜污泵 / 罗茨鼓风机 / 板框压滤机 …）
         └ line（品牌系列：Sulzer J / DESMI XP / 格兰富 SL1 / SLV / 格兰富 SE / SL 9–30 kW / KSB Amarex N / KSB Amarex KRT / KSB Amarex N S 32-160 / Xylem Flygt 3102 / 3127 / 3085 / 3069 / 3171 / 3202 / 3301 / 3231 / 3312 / 3315 / 3356 / 3400 / 3531 / Xylem Flygt 3153 / 南京兰江泵业回转式格栅清污机 / 连成 WQX / 南方泵业 WQ / WQF / WQ(JY) / WQ-QG / 上海连成 WQ(II) / Wilo-Rexa PRO-S04（切割型）/ Wilo-Rexa PRO-S03（切割型）/ EBARA DL W/C（切割型）/ Wilo-Rexa MINI3-S（切割型）/ 山东华东风机 HDSR 罗茨鼓风机 / 百事德 BK 罗茨鼓风机 / 百事德 BKW 罗茨鼓风机 / 广州龙粤环保 渣（泥）带式（辊式）脱水机（带式压滤机）/ 上海斯频德 CT、CTT 系列螺杆式逆流冷却塔 / 恒丰泰顶入式立式搅拌装置（mixer-hengfengtai，按合同定制、图 1 典型结构）…）
              └ entries（故障条目：references/faults/<id>.yaml）
```

- **category**：带别称、常见位置、总体特征；用于“只知道大概是什么”时先收窄范围。
- **type**：带常见叫法（aka）、现场能看到的特征（traits）、常见位置、排除项（excludes）；用来回答“这是哪一类设备”。
- **line**：品牌 + 系列 + 型号列表 + 手册摘录 + 状态（`active` / `planned`）+ aliases + 条目列表。
- **entries**：真正写死追问树的故障条目，`applies_to` 必须和 line 完全一致。

catalog 是**全库总目录**：`validate.py` 会检查每个故障条目恰好挂在一条 active line 下，没登记的条目直接 CI 红，从根上防止“孤儿条目”和跨系列乱挂。

## 不知道设备是什么的时候怎么走

`scripts/resolve.py "<原话>"` 按顺序判断：

1. **命中品牌/型号词**（Sulzer、J7、DESMI、WQX、格兰富、SL1、SLV…）→ 直接定位到系列或子类；
   - line 是 active → 列出型号和条目数，提示核对铭牌后进 lookup；
   - line 是 planned（如 Flygt N 其他型号）→ 明说“目录已建、条目未收录，不要套别的品牌”。
2. **命中子类别称**（潜污泵、齿耙、罗茨风机、刮泥机…）→ 定位到子类，给出 traits 让现场确认；
   - 已无 planned 子类；吸泥机仅收通用 ZCX 型中心传动单管吸泥机、搅拌机仅收恒丰泰顶入式立式搅拌装置（按合同定制、图 1 结构）、表面曝气机仅收川源 GSD SAR 浮筒式、刮泥机仅收唐山天兴 CG7D-6000 一个系列；提到其他品牌/结构仍明说未收录。
3. **只命中大类泛称**（“泵”“阀门”“风机”）→ 停在大类，列出该大类下的子类、常见位置、外观特征，让用户再选一次。
4. **什么都没命中** → 明确说“没认出设备，不要猜”，列出 9 个大类和各自常见位置，只问两个问题：**装在厂里哪个位置？长什么样、干什么用？**
5. **同时命中多个系列**（如“Sulzer 和 DESMI 哪个好”）→ 返回候选列表让用户选，不自动挑一个。

默认不建议让用户拍照片/读铭牌才能开始；现场随口一句就能先落到“大类/子类/系列”任一级，再逐级补信息。

### 一次说好几个怎么办

- **多个设备/线索**：`resolve.py` 先按标点/连接词（，。；还有/另外/然后/同时）拆小句分别定位，去重后逐条列出来，标 `[1][2]…`；**不合并、不自动挑**，由用户选一个先查（优先影响进水/溢流、有人身安全风险的）。
- **同一设备多个现象**：`lookup.py` 会把命中的条目都列出来（`一次提到多个现象：命中 N 条`），不把两个现象的追问树拼在一起；一次只选一条，按优先级让用户确认。
- **同一句里既说位置又说现象**（“进水渠上那个东西不转了”）：先定位设备，再核对型号，最后才查现象；不要跳过定位直接拿“不转”去匹配泵的条目。
- **安全优先**：出现漏电、有人触电、冒烟、焦糊味、水淹，先停机断电，不进识别/追问流程。

## 检索时怎么防串条目

`scripts/lookup.py` 现在先调用 `catalog.scope()`：

| 用户描述 | scope 结果 | 行为 |
|---|---|---|
| 提到 active 系列的品牌/型号（Sulzer、J7…） | active + allowed 条目集 | 只在该系列条目里打分 |
| 提到 planned 系列（Flygt N 其他未单列型号）或未收录设备 | planned | 直接返回空，由调用方答“未收录” |
| 没提型号，但多个系列最高分并列 | ambiguous | 返回空，要求先确认型号/品牌 |
| 没提型号，只有一个 active 系列命中 | active（不限制） | 正常返回，但额外打印警告：先核对铭牌，不是该系列不能套用 |
| 没命中或分数 < 2 | none | need_more_info |

这和 `SKILL.md` 的流程一致：**先 resolve 定位 → 再核对型号 → 再 lookup → 按 triage 一次一问**。

## 脚本与测试

| 文件 | 作用 |
|---|---|
| `references/catalog.yaml` | 设备目录（ taxonomy + 系列/条目索引，唯一总入口） |
| `scripts/catalog.py` | 看目录：`list` / `show <series或子类id>` |
| `scripts/resolve.py` | 未知设备定位（4 类结果：系列 / 子类 / 大类 / 没认出） |
| `scripts/lookup.py` | 按 scope 过滤后的条目检索；匹配词由 `catalog.line_tokens` 统一生成：`aliases` 按 `/` 拆同义写法，`series` 只拆括号外 `/` 并过滤子类泛称，`models` 整段保留不拆单位/选项 |
| `scripts/validate.py` | 原有校验 + catalog 完整性/一致性校验（条目必登记、models 对齐、别称不跨子类重复） |
| `tests/identify.jsonl` | 设备定位测试（378 条：型号、子类、大类、planned、未认出、多系列歧义、多设备拆句、格兰富/KSB/Flygt/华东风机/百事德 BK、BKW/锦工/丰源/连成/Wilo/EBARA/龙粤带式压滤机/TEIO ZDY 带式压滤机/江苏如克转鼓格栅/GOT CORP/WASTEX RDS 外进流转鼓格栅/金凯地板框压滤机/智楷卧螺离心机/唐山天兴刮泥机/江苏蔚联 QLD 启闭机/智拓博 B 系列离心鼓风机/Cincinnati Fan 4D 离心鼓风机/上海斯频德冷却塔/Marley NC 冷却塔/川源 SAR 表面曝气机/如克 PD-500 皮带输送机/恒丰泰搅拌装置/格兰富 DDA 计量泵/景津 KZG-U 压滤机/SEEPEX BN 螺杆泵/同臣 TECH 叠螺脱水机/Fudi 卧螺离心机/泰默 LS 螺旋输送机/KSB Amaprop 潜水搅拌机 系列） |
| `tests/cases.jsonl` | 检索分类测试（758 条：Sulzer/DESMI/格兰富 SL1–SLV/格兰富 SE–SL 9–30 kW/KSB Amarex N/KSB Amarex KRT/KSB Amarex N S 32-160/Flygt 3102/3127/3085/3069/3171/3202/3301/3231/3306/3312/3315/3356/3400/3531/3153/ABS XFP PE1–PE3/EBARA DKEU–DKEXU/EBARA DL W/C/南方泵业 WQ–WQF–WQ(JY)–WQ-QG/上海连成 WQ(II)/Wilo-Rexa PRO-S04/Wilo-Rexa PRO-S03/Wilo-Rexa MINI3-S/连成 WQX/兰江格栅/江苏如克转鼓格栅/GOT CORP/WASTEX RDS 外进流转鼓格栅/华东风机 HDSR/百事德 BK/百事德 BKW/锦工 JGR/丰源 FSR/龙粤带式压滤机/TEIO ZDY 带式压滤机/金凯地板框压滤机/智楷卧螺离心机/唐山天兴刮泥机/上海斯频德冷却塔/Marley NC 冷却塔/川源 SAR 表面曝气机/如克 PD-500 皮带输送机/恒丰泰搅拌装置/Grundfos DDA 计量泵/景津 KZG-U 压滤机/SEEPEX BN 螺杆泵/同臣 TECH 叠螺脱水机/Fudi 卧螺离心机/泰默 LS 螺旋输送机/KSB Amaprop 潜水搅拌机 正例、6 条歧义、超范围、模糊） |
| `tests/triage_paths.jsonl` | 追问树路径测试（2705 条，覆盖全部 478 条故障条目；本轮新增 Cincinnati Fan 4D 6 条条目 / 46 条原因 52 条、AVK 5 条条目 / 6 条原因 13 条） |

`python scripts/eval.py` 现在跑五块：检索分类 758 + 设备定位 378 + 追问树 2705 + 未知型号推断 30 + 未知型号诊断路径 81 = 3952 项。

## 以后怎么加新设备/新案例

1. **先确定在目录里的位置**：是新大类还是已有大类下的新子类？在 `references/catalog.yaml` 里把 category/type 建好（aka、常见位置、traits、excludes 写清楚）；只建目录不写条目就标 `status: planned`。
2. **抓手册、写条目**：在目标 type 下建 line（brand/series/models/manual/aliases/status: active），把故障条目 id 列进 `entries`；按 `docs/authoring-workflow.md` 写手册摘录、yaml、case、测试。
3. **同步测试**：`tests/identify.jsonl` 加一句能定位到它的现场话；`tests/cases.jsonl` 和 `tests/triage_paths.jsonl` 照旧加。
4. **跑 `validate.py` 和 `eval.py`**，全绿再提交；README 的结构/数字同步更新。

命名约定（沿用现有）：

- category id：小写短横线，如 `blower-aeration`
- type id：小写短横线，如 `submersible-sewage-pump`
- line id：`<品牌>-<系列>`，如 `sulzer-j`、`desmi-xp`
- 条目 id：`<设备缩写>-<品牌系列>-<现象>`，如 `pump-sulzer-j-trip`

## 有意的取舍

- **纯关键词、零模型**：resolve/lookup 都是 Python 规则，不需要密钥，宿主 Agent 只做“把结果转成自然语言”；误判时宁可回 unknown / ambiguous 让人补信息，不硬猜。
- **planned 不占位条目**：其他品牌泵、其他厂家冷却塔、其他未收设备等在目录里先建好“有这号设备 + 特征”，但不写假条目；等手册/案例到位再转 active（DESMI XP、连成 WQX、格兰富 SL1/SLV、格兰富 SE / SL 9–30 kW、KSB Amarex N、KSB Amarex KRT、KSB Amarex N S 32-160、Flygt 3102/3127/3085/3069/3171/3202/3301/3231/3306/3312/3315/3356/3400/3531、ABS XFP PE1–PE3、EBARA DKEU / DKEXU、EBARA DL W/C、Wilo-Rexa MINI3-S（切割型）、南方泵业 WQ / WQF / WQ(JY) / WQ-QG、上海连成 WQ(II)、Wilo-Rexa PRO-S04（切割型）、Wilo-Rexa PRO-S03（切割型）、Flygt 3153、格栅 `bar-screen`、转鼓格栅 `drum-screen`（ruke-drum-screen、drum-screen-wastex-rds）、华东风机 HDSR、百事德 BK、百事德 BKW、章丘锦工 JGR、丰源 FSR、广州龙粤环保带式压滤机（`longyue-belt-filter`）、YIXING TEIO ZDY 型带式压滤机（`belt-filter-teio-zdy`）、佛山金凯地厢式/板框式压滤机（`plate-filter-jinkaidi`）、成都智楷分离卧螺离心机（`decanter-zhikai`）、唐山天兴 CG7D-6000 中心传动刮泥机（`tianxing-cg7d`）、阀门 HD741H（`valve-hugong-hd741h`）、螺旋输送机 WLS（`screw-conveyor-duan-wls`）、闸门启闭机 QLD（`penstock-weilian-qld`）、离心鼓风机智拓博 B 系列（`centrifugal-blower-zturbo-b`）、冷却塔上海斯频德 CT、CTT 系列（`cooling-tower-sprintf-ct`，仅塔体）、皮带输送机江苏如克 PD-500（`belt-conveyor-ruke`，仅固定式单型号）、搅拌机恒丰泰顶入式立式搅拌装置（`mixer-hengfengtai`，按合同定制、仅图 1 结构）已按这个流程从 planned 转为 active；Flygt N 其他未单列型号目前仍是 planned）。
- **目录别称唯一**：同一个别称不能挂在两个子类下（validate 会报），避免定位时互相抢；真要兼容多叫法就都写进同一个子类的 aka。
- **目录不是知识**：traits 只用于“认设备”，排故原因/处置/阈值一律只能来自对应 line 的手册摘录或案例。`resolve` 的输出不构成排故结论。
