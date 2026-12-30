# 仓库状态（自动生成）

> 本文件由 `python scripts/stats.py --write` 根据当前仓库内容生成，**不要手改**；CI 通过 `python scripts/stats.py --check` 校验其与仓库现状一致。

## 目录与知识量

- 设备目录：**12 大类 / 37 类型 / 90 个 active 系列 + 1 个 planned 系列**
- 故障条目：**668 条**（405 条至少挂 1 条案例旁证，263 条整条零案例）
- 原因记录：**2629 条**（920 条至少挂 1 条案例旁证，1709 条零案例）
- 维修案例：**443 篇**（已引用 387 篇，未挂载 56 篇；共 1165 次引用）
- 手册摘录：**90 份**
- 未知型号通用诊断树：**37 张**

## 来源分层（`references/provenance.yaml`，盘点日 2026-12-29）

- 手册摘录 **90 份**：原厂/官方公开 PDF 41、厂商/官方公开网页 5、第三方文库/文档站副本或来源不明转载 44；直接引文 **2930 条**（原厂/官方公开 PDF 1217、厂商/官方公开网页 158、第三方文库/文档站副本或来源不明转载 1555）
- 维修案例 **443 篇**：期刊/会议论文 145、政府/水务/国企/协会等官方公开材料 114、厂商/服务商技术文章或案例 90、行业媒体/门户/自媒体 62、论坛/社区 UGC 1、第三方文库/文档站副本或来源不明转载 31；案例引文 **1165 次**（期刊/会议论文 412、政府/水务/国企/协会等官方公开材料 228、厂商/服务商技术文章或案例 257、行业媒体/门户/自媒体 185、第三方文库/文档站副本或来源不明转载 83）
- 分层只说明出处类型，不代表内容真伪已逐条复核；链接巡检用 `python scripts/link_check.py --write`，报告见 `docs/audits/link-check-2026-12-29.md`（反映执行时网络可达性，不作为来源失效的单独依据）。

## 种子测试集（`scripts/eval.py`）

- 合计：**5047 项**
  - `tests/cases.jsonl`：928
  - `tests/identify.jsonl`：456
  - `tests/triage_paths.jsonl`：3346
  - `tests/unknown_cases.jsonl`：65
  - `tests/unknown_paths.jsonl`：252

## 校验入口

- `python scripts/stats.py --check`：本文件与仓库现状一致
- `python scripts/validate.py`：条目结构、追问树、引文逐字溯源、catalog 一致性、provenance 来源分层覆盖
- `python scripts/link_check.py`：按 provenance 清单巡检来源链接可达性（独立脚本，不属 CI）
- `python scripts/unknown_diagnose.py --check`：通用树全覆盖、可达性、无环、无品牌名
- `python scripts/unknown_diagnose.py --check-paths`：全部根→终点路径逐条实跑
- `python scripts/eval.py`：全量种子测试集
