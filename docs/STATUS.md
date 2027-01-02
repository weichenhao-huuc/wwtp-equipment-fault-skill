# 仓库状态（自动生成）

> 本文件由 `python scripts/stats.py --write` 根据当前仓库内容生成，**不要手改**；CI 通过 `python scripts/stats.py --check` 校验其与仓库现状一致。

## 目录与知识量

- 设备目录：**15 大类 / 77 类型 / 129 个 active 系列 + 1 个 planned 系列**
- 故障条目：**1287 条**（429 条至少挂 1 条案例旁证，858 条整条零案例）
- 原因记录：**4053 条**（949 条至少挂 1 条案例旁证，3104 条零案例）
- 维修案例：**417 篇**（已引用 417 篇，未挂载 0 篇；共 1201 次引用）
- 手册摘录：**129 份**
- 未知型号通用诊断树：**77 张**
- 多设备连锁模式（`references/cascade.yaml`）：**12 条 active**（来源引用 24 条；无未挂源 draft）

## 未知树终点收口（schema v2 口径）

- 已迁移 v2：**77 张**；存量 v1：**0 张**
- 终点合计 **1803 个**：concluded（已收口） 1125（62.4%）、safety_stop（安全停机） 22（1.2%）、blocked_on（有判别挂起） 656（36.4%）、违规（存量无判别） 0（0.0%）；违规=存量 v1 中尚未迁移的 suspected/teardown（无判别合同，当前已清零）；CI 拦截新增无判别挂起，新增/修改树必须走 v2 判别合同。

## 来源分层（`references/provenance.yaml`，盘点日 2026-12-29）

- 手册摘录 **129 份**：原厂/官方公开 PDF 75、厂商/官方公开网页 5、第三方文库/文档站副本或来源不明转载 49；直接引文 **6837 条**（原厂/官方公开 PDF 4910、厂商/官方公开网页 158、第三方文库/文档站副本或来源不明转载 1769）
- 维修案例 **417 篇**：期刊/会议论文 140、政府/水务/国企/协会等官方公开材料 109、厂商/服务商技术文章或案例 75、行业媒体/门户/自媒体 61、第三方文库/文档站副本或来源不明转载 32；案例引文 **1201 次**（期刊/会议论文 416、政府/水务/国企/协会等官方公开材料 243、厂商/服务商技术文章或案例 262、行业媒体/门户/自媒体 190、第三方文库/文档站副本或来源不明转载 90）
- 分层只说明出处类型，不代表内容真伪已逐条复核；链接巡检用 `python scripts/link_check.py --write`，报告见 `docs/audits/link-check-2026-12-29.md`（反映执行时网络可达性，不作为来源失效的单独依据）。

## 种子测试集（`scripts/eval.py`）

- 合计：**9768 项**
  - `tests/cases.jsonl`：1735
  - `tests/identify.jsonl`：667
  - `tests/triage_paths.jsonl`：5735
  - `tests/unknown_cases.jsonl`：340
  - `tests/unknown_paths.jsonl`：1278
  - `tests/cascade_cases.jsonl`：13

## 校验入口

- `python scripts/stats.py --check`：本文件与仓库现状一致
- `python scripts/validate.py`：条目结构、追问树、引文逐字溯源、catalog 一致性、provenance 来源分层覆盖、连锁层 active 有源校验
- `python scripts/link_check.py`：按 provenance 清单巡检来源链接可达性（独立脚本，不属 CI）
- `python scripts/unknown_diagnose.py --check`：通用树全覆盖、可达性、无环、无品牌名
- `python scripts/unknown_diagnose.py --check-paths`：全部根→终点路径逐条实跑
- `python scripts/eval.py`：全量种子测试集
