# 污水厂设备故障排故 Skill

一个给 AI Agent 用的**设备故障排故知识包**：把《城镇污水处理厂运行、维护及安全技术规程》（CJJ 60-2011）里和设备故障相关的条文，整理成可检索、可校验、逐条溯源的条目，让 Agent 在用户描述现场现象时**先追问、再按条文给排查顺序**，而不是凭记忆编。

- 对象是**设备本体故障**：水泵、格栅、鼓风机、曝气器、刮泥机、脱水机、加药泵、阀门……
- 不是工艺异常诊断（出水超标、污泥膨胀、生物泡沫那类是另一个问题，本库明确不接）。
- **零大模型调用、零密钥**：仓库里只有知识条目 + 纯 Python 检索/校验脚本，模型由宿主 Agent 自带。

> 当前状态：**骨架 + 3 条样例条目 + 10 题种子测试集**（3 条：提升泵、格栅、鼓风机各 1 条，均逐条对应 CJJ 60 原文）。10/10 只是冒烟测试，样本太小，不作为指标。

## 和最近的邻居差在哪

| | [wastewater-ops-agent](https://github.com/xianyouxupeng/wastewater-ops-agent) | 本项目 |
|---|---|---|
| 覆盖面 | 10 条故障树，其中 8 条是**工艺异常**（氨氮/COD/TN/TP 超标、污泥膨胀、生物泡沫、二沉池漂泥、污泥老化），设备类只有曝气系统 1 条 | 只做**设备本体故障**：泵、格栅、鼓风机等机械电气故障 |
| 溯源 | 大量引用“厂内SOP-A03/B01/E01”这类不可核编号 | 每条 `basis` 落到 CJJ 60 条文号，`quote` 与摘录逐字比对，对不上 CI 就红 |
| 形态 | Streamlit 应用，必须接 Ollama 或在线 API | Skill 包（`SKILL.md` + 数据 + 脚本），离线可跑，宿主自带模型 |
| 质量保证 | 52 个纯函数测试 | `validate.py` 结构+引文校验 + `eval.py` 检索评测，GitHub Actions 自动跑 |

## 仓库结构

```
├── SKILL.md                    # 给宿主 Agent 的说明书：流程、输出模板、硬规则
├── references/
│   ├── schema.md               # 条目字段定义
│   ├── standards/
│   │   └── cjj60-excerpts.txt  # 引用到的 CJJ 60 条文原文摘录（校验用，非全文）
│   └── faults/
│       ├── pump-01.yaml        # 提升泵异常声响/振动/轴承温升
│       ├── grille-01.yaml      # 格栅卡阻/齿耙倾斜/传动限位故障
│       └── blower-01.yaml      # 鼓风机风压/风量/油温/电流异常
├── scripts/
│   ├── lookup.py               # 零模型检索：关键词打分，分不够就答未命中
│   ├── validate.py             # 结构 + 条文号 + 引文逐字校验
│   └── eval.py                 # 跑 tests/cases.jsonl 算 top1 命中率
├── tests/cases.jsonl           # 种子测试集（10 题）
├── docs/prior-art.md           # 动手前的查重记录
└── .github/workflows/ci.yml
```

## 用法

```bash
pip install pyyaml

# 1. 校验全部条目
python scripts/validate.py

# 2. 检索一条现场描述（不会调用任何模型）
python scripts/lookup.py "提升泵突然有很大的金属响声，泵体抖动得厉害"

# 3. 跑评测
python scripts/eval.py
```

把 `SKILL.md` 交给任意能读本地文件的 Agent 宿主即可使用；也可以用 `lookup.py` 的输出作为你自己的提示词素材。

## 怎么新增一条

1. 在 `references/standards/` 的摘录文件里，把用到的条文原文抄成 `[条文号]` 一段；
2. 新建 `references/faults/<id>.yaml`，照着 `schema.md` 填；
3. 跑 `python scripts/validate.py`，全过再提交。

## 路线图

- [ ] 条目扩到 60–80 条，覆盖 9 类单元：格栅、提升泵、鼓风机、曝气器、二沉池、回流泵、脱水机、加药、除臭
- [ ] 测试集扩到 30 题以上（含“信息不足”“超范围”两类反例），再写正式指标
- [ ] 每类设备补“易混淆设备”条目（先看清是哪台设备再下结论）
- [ ] 设备厂家手册作为第二类来源登记（`standard` 支持非标准文本）

## 免责声明

本项目为学习用途，非官方文件。摘录条文已尽量核对，但不保证与正式出版文本完全一致，现场作业请以现行有效的正式标准、设备厂家手册和本单位规程为准。任何操作须经值班长或工艺工程师确认。

## 许可

本仓库代码、知识条目与文档按 **MIT + NO CLAUDE License（MITNC-1.0）** 发布：除 Anthropic, PBC 及其关联方外，任何人可自由使用、修改、分发、商用；对 Anthropic 及其关联方（含 Claude、Claude Code、ClaudeBot 等）不授予任何权利。许可全文见 `LICENSE`，协议原文来自 [the-shop/mitnc](https://github.com/the-shop/mitnc)。

底层标准 CJJ 60-2011 条文原文的著作权属原发布方，本仓库仅作摘录引用。