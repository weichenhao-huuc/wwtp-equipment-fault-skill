#!/usr/bin/env python3
"""references/provenance.yaml 的加载与层级定义（validate.py / stats.py / link_check.py 共用）。"""
from __future__ import annotations

from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
PATH = ROOT / "references" / "provenance.yaml"

TIER_LABELS = {
    "official_pdf": "原厂/官方公开 PDF",
    "official_web": "厂商/官方公开网页",
    "journal_article": "期刊/会议论文",
    "official_public": "政府/水务/国企/协会等官方公开材料",
    "manufacturer_article": "厂商/服务商技术文章或案例",
    "industry_media": "行业媒体/门户/自媒体",
    "community_ugc": "论坛/社区 UGC",
    "third_party_copy": "第三方文库/文档站副本或来源不明转载",
    "book_excerpt": "专业书/案例集摘录",
    "standard": "法规/标准原文",
}

TIER_ORDER = [
    "official_pdf",
    "official_web",
    "journal_article",
    "official_public",
    "manufacturer_article",
    "industry_media",
    "community_ugc",
    "third_party_copy",
    "book_excerpt",
    "standard",
]


def load() -> dict:
    return yaml.safe_load(PATH.read_text(encoding="utf-8"))