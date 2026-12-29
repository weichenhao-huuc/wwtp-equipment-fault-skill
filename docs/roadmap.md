# 路线图

> 已完成事项与逐任务整合记录见 [`../CHANGELOG.md`](../CHANGELOG.md)；当前条目、原因、案例和测试统计见 [`STATUS.md`](STATUS.md)。

## 近期优先级

1. **案例覆盖**：按 `docs/STATUS.md` 的零案例余量，继续按系列回补可溯源的公开维修案例；同品牌同系列/型号四要素案例优先，跨品牌/跨型号/跨设备仅作分级弱旁证，不套数值、不计型号级覆盖。
2. **数据维护**：每次整合后运行 `python scripts/stats.py --write` 更新 `docs/STATUS.md`，再跑全量校验（`validate.py`、`unknown_diagnose.py --check` / `--check-paths`、`eval.py`）。
3. **来源分层（待做）**：为 `sources` 增加 `source_tier`（原厂 PDF / 厂商网页 / 第三方副本）与 `verified_at`，并配链接巡检；在此之前维持现有来源性质逐条标注。
4. **内容边界**：未找到可溯源的完整公开手册/故障表的系列停在 planned 或明确「未收录」，不用论坛登录附件、跨品牌弱案例凑数。
