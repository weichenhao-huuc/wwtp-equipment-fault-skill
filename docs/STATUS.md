# 仓库状态（自动生成）

> 本文件由 `python scripts/stats.py --write` 根据当前仓库内容生成，**不要手改**；CI 通过 `python scripts/stats.py --check` 校验其与仓库现状一致。

## 目录与知识量

- 设备目录：**11 大类 / 32 类型 / 82 个 active 系列 + 1 个 planned 系列**
- 故障条目：**615 条**（392 条至少挂 1 条案例旁证，223 条整条零案例）
- 原因记录：**2495 条**（904 条至少挂 1 条案例旁证，1591 条零案例）
- 维修案例：**424 篇**（已引用 368 篇，未挂载 56 篇；共 1142 次引用）
- 手册摘录：**82 份**
- 未知型号通用诊断树：**32 张**

## 来源分层（`references/provenance.yaml`，盘点日 2026-12-29）

- 手册摘录 **82 份**：原厂/官方公开 PDF 34、厂商/官方公开网页 5、第三方文库/文档站副本或来源不明转载 43；直接引文 **2796 条**（原厂/官方公开 PDF 1105、厂商/官方公开网页 158、第三方文库/文档站副本或来源不明转载 1533）
- 维修案例 **424 篇**：期刊/会议论文 138、政府/水务/国企/协会等官方公开材料 110、厂商/服务商技术文章或案例 86、行业媒体/门户/自媒体 59、论坛/社区 UGC 1、第三方文库/文档站副本或来源不明转载 30；案例引文 **1142 次**（期刊/会议论文 404、政府/水务/国企/协会等官方公开材料 224、厂商/服务商技术文章或案例 251、行业媒体/门户/自媒体 181、第三方文库/文档站副本或来源不明转载 82）
- 分层只说明出处类型，不代表内容真伪已逐条复核；链接巡检用 `python scripts/link_check.py --write`，报告见 `docs/audits/link-check-2026-12-29.md`（反映执行时网络可达性，不作为来源失效的单独依据）。

## 种子测试集（`scripts/eval.py`）

- 合计：**4666 项**
  - `tests/cases.jsonl`：875
  - `tests/identify.jsonl`：430
  - `tests/triage_paths.jsonl`：3128
  - `tests/unknown_cases.jsonl`：51
  - `tests/unknown_paths.jsonl`：182

## 校验入口

- `python scripts/stats.py --check`：本文件与仓库现状一致
- `python scripts/validate.py`：条目结构、追问树、引文逐字溯源、catalog 一致性、provenance 来源分层覆盖
- `python scripts/link_check.py`：按 provenance 清单巡检来源链接可达性（独立脚本，不属 CI）
- `python scripts/unknown_diagnose.py --check`：通用树全覆盖、可达性、无环、无品牌名
- `python scripts/unknown_diagnose.py --check-paths`：全部根→终点路径逐条实跑
- `python scripts/eval.py`：全量种子测试集
