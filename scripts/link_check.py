#!/usr/bin/env python3
"""按 references/provenance.yaml 巡检来源链接可达性，报告写入 docs/audits/link-check-<date>.md。

用法：
  python scripts/link_check.py            # 只打印汇总
  python scripts/link_check.py --write    # 写巡检报告到 docs/audits/link-check-YYYY-MM-DD.md
  python scripts/link_check.py --limit 20 # 只查前 20 条（联调用）

说明：本脚本发真实网络请求（HEAD 优先，部分状态自动退回 GET Range），不登录、不跟随 JS 渲染。
单次结果只代表执行时网络环境，不直接判定来源内容失效或真伪；结果也不作为 CI 必过项。
"""
from __future__ import annotations

import argparse
import ssl
import socket
import sys
import urllib.error
import urllib.request
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime
from pathlib import Path

from provenance import PATH as PROVENANCE_PATH, ROOT, TIER_ORDER, load as load_provenance

UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36")
GET_FALLBACK_CODES = {400, 401, 403, 405, 406, 501}
STATUS_ORDER = ["ok", "restricted", "not_found", "server_error", "network", "other"]
STATUS_LABELS = {
    "ok": "可访问（2xx）",
    "restricted": "受限/需登录/拒自动访问（401/403/405/406/412/419/429/468）",
    "not_found": "明确失效（404/410）",
    "server_error": "服务端错误（5xx）",
    "network": "超时/网络/DNS/TLS 错误",
    "other": "其他 HTTP 状态",
}


def _headers() -> dict:
    return {
        "User-Agent": UA,
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        "Accept-Language": "zh-CN,zh;q=0.9,en;q=0.8",
    }


def _fetch(url: str, method: str, timeout: float, use_range: bool = False):
    headers = _headers()
    if use_range:
        headers["Range"] = "bytes=0-2047"
    req = urllib.request.Request(url, method=method, headers=headers)
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.status, resp.geturl()


def _err_detail(e: BaseException) -> str:
    reason = getattr(e, "reason", e)
    if isinstance(reason, (socket.timeout, TimeoutError)):
        return "timeout"
    if isinstance(reason, socket.gaierror):
        return f"dns: {reason}"
    if isinstance(reason, ssl.SSLError):
        return f"tls: {reason}"
    if isinstance(reason, ConnectionError):
        return f"connection: {reason}"
    return str(reason) or e.__class__.__name__


def probe(url: str, timeout: float) -> dict:
    """返回 {status, kind, detail, final_url, method}。"""
    def run(method: str, use_range: bool = False):
        try:
            code, final = _fetch(url, method, timeout, use_range=use_range)
            return {"code": code, "final_url": final, "method": method, "error": None}
        except urllib.error.HTTPError as e:
            return {"code": e.code, "final_url": e.geturl() if hasattr(e, "geturl") else url,
                    "method": method, "error": None}
        except Exception as e:  # noqa: BLE001
            return {"code": None, "final_url": url, "method": method, "error": _err_detail(e)}

    res = run("HEAD")
    if res["error"] is None and res["code"] in GET_FALLBACK_CODES:
        res = run("GET", use_range=True)
    if res["error"] is not None:
        # HEAD 阶段网络异常时，不无限重试；只记录异常类型
        return {
            "code": None, "status": "network", "kind": "network",
            "detail": f"{res['method']} {res['error']}", "final_url": url, "method": res["method"],
        }

    code = int(res["code"])
    final = res["final_url"]
    method = res["method"]
    if 200 <= code < 300:
        status = "ok"
    elif code in (404, 410):
        status = "not_found"
    elif code in (401, 403, 405, 406, 412, 419, 429, 468):
        status = "restricted"
    elif 500 <= code < 600:
        status = "server_error"
    else:
        status = "other"
    detail = ""
    if final and final.rstrip("/") != url.rstrip("/"):
        detail = f"redirect→{final}"
    return {
        "code": code, "status": status, "kind": "http", "detail": detail,
        "final_url": final, "method": method,
    }


def collect_links(prov: dict) -> dict[str, dict]:
    links: dict[str, dict] = {}
    for kind, field_key, ref_prefix in (("manuals", "manuals", "manual"), ("cases", "cases", "case")):
        for stem, entry in (prov.get(kind) or {}).items():
            urls = []
            if entry.get("source_url"):
                urls.append(str(entry["source_url"]))
            for u in (entry.get("extra_urls") or []):
                urls.append(str(u))
            for u in dict.fromkeys(urls):
                item = links.setdefault(u, {"url": u, "tiers": set(), "refs": []})
                item["tiers"].add(str(entry.get("source_tier") or "未登记"))
                item["refs"].append(f"{ref_prefix}:{stem}")
    for item in links.values():
        item["tiers"] = sorted(item["tiers"], key=lambda t: TIER_ORDER.index(t) if t in TIER_ORDER else 99)
        item["refs"] = sorted(dict.fromkeys(item["refs"]))
    return links


def _refs_text(refs: list[str], limit: int = 4) -> str:
    shown = "<br>".join(refs[:limit])
    return shown + (f"<br>… 等 {len(refs)} 项" if len(refs) > limit else "")


def render_report(links: dict[str, dict], results: dict[str, dict], args) -> str:
    now = datetime.now().astimezone()
    total = len(results)
    status_counts = Counter(r["status"] for r in results.values())
    pct = (lambda n: f"{n / total * 100:.1f}%" if total else "0.0%")
    tiers = TIER_ORDER + ["未登记"]

    rows = []
    for tier in tiers:
        subset = [r for u, r in results.items() if tier in links[u]["tiers"]]
        if not subset:
            continue
        c = Counter(r["status"] for r in subset)
        rows.append(
            f"| {tier} | {len(subset)} | {c['ok']} | {c['restricted']} | {c['not_found']} | "
            f"{c['server_error'] + c['network'] + c['other']} |"
        )

    def table_for(status: str) -> list[str]:
        items = [(u, r) for u, r in results.items() if r["status"] == status]
        if not items:
            return ["（无）", ""]
        out = [
            "| URL | 层级 | HTTP / 说明 | 引用 |",
            "|---|---|---|---|",
        ]
        for u, r in sorted(items):
            code = r["code"] if r["code"] is not None else "—"
            note = r["detail"] or ""
            out.append(
                f"| {u} | {', '.join(links[u]['tiers'])} | {code} {note} | {_refs_text(links[u]['refs'])} |"
            )
        out.append("")
        return out

    lines = [
        f"# 来源链接巡检报告（{now.strftime('%Y-%m-%d')}）",
        "",
        f"- 执行时间：{now.strftime('%Y-%m-%d %H:%M:%S %Z')}",
        f"- 清单：`references/provenance.yaml`（{len(load_provenance().get('manuals') or {})} 份手册摘录、"
        f"{len(load_provenance().get('cases') or {})} 篇案例）；来源 URL 去重后 **{total}** 条",
        f"- 方法：Python urllib；并发 {args.concurrency}，超时 {args.timeout:g}s，浏览器 UA；HEAD 优先，"
        "对 400/401/403/405/406/501 自动退回 GET（`Range: bytes=0-2047`）；不登录、不执行 JS。",
        "- 口径：2xx=执行时可访问；404/410=执行时明确失效；401/403/405/406/412/419/429/468=站点限制自动访问、"
        "需登录或人机校验（412/419/468 多为站点反爬/会话校验）；5xx/超时/DNS/TLS=执行时服务端或网络问题。**单次巡检只代表执行时网络环境，"
        "不直接判定来源内容失效或真伪，也不替代内容逐条复核。**",
        "",
        "## 汇总",
        "",
        "| 结果 | 数量 | 占比 |",
        "|---|---:|---:|",
    ]
    for st in STATUS_ORDER:
        if status_counts.get(st):
            lines.append(f"| {STATUS_LABELS[st]} | {status_counts[st]} | {pct(status_counts[st])} |")
    lines.extend([
        "",
        "| 来源层级 | 合计 | 2xx | 受限 | 404/410 | 其他失败 |",
        "|---|---:|---:|---:|---:|---:|",
        *rows,
        "",
        "## 需人工复核：明确失效（404/410）",
        "",
        *table_for("not_found"),
        "## 站点访问受限/需登录/人机校验",
        "",
        *table_for("restricted"),
        "## 服务端错误或网络异常（5xx / 超时 / DNS / TLS）",
        "",
    ])
    flaky = [(u, r) for u, r in results.items() if r["status"] in ("server_error", "network", "other")]
    if flaky:
        lines.extend(["| URL | 层级 | HTTP / 说明 | 引用 |", "|---|---|---|---|"])
        for u, r in sorted(flaky):
            code = r["code"] if r["code"] is not None else "—"
            lines.append(
                f"| {u} | {', '.join(links[u]['tiers'])} | {code} {r['detail']} | {_refs_text(links[u]['refs'])} |"
            )
        lines.append("")
    else:
        lines.extend(["（无）", ""])

    lines.extend([
        "## 全部链接明细",
        "",
        "| # | URL | 层级 | 结果 | HTTP / 说明 | 引用 |",
        "|---:|---|---|---|---|---|",
    ])
    for i, u in enumerate(sorted(results), 1):
        r = results[u]
        code = r["code"] if r["code"] is not None else "—"
        result_label = {
            "ok": "2xx", "restricted": "受限", "not_found": "404/410",
            "server_error": "5xx", "network": "网络异常", "other": f"HTTP {code}",
        }[r["status"]]
        lines.append(
            f"| {i} | {u} | {', '.join(links[u]['tiers'])} | {result_label} | "
            f"{code} {r['detail']} | {_refs_text(links[u]['refs'], limit=3)} |"
        )
    lines.append("")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="按 provenance 清单巡检来源链接")
    parser.add_argument("--write", action="store_true", help="把报告写入 docs/audits/link-check-YYYY-MM-DD.md")
    parser.add_argument("--out", help="自定义报告输出路径（配合 --write）")
    parser.add_argument("--concurrency", type=int, default=12, help="并发请求数（默认 12）")
    parser.add_argument("--timeout", type=float, default=10.0, help="单请求超时秒数（默认 10）")
    parser.add_argument("--limit", type=int, help="只查前 N 条链接（联调用，不用于正式报告）")
    args = parser.parse_args()

    if not PROVENANCE_PATH.exists():
        print(f"缺少 {PROVENANCE_PATH}", file=sys.stderr)
        return 1
    prov = load_provenance()
    links = collect_links(prov)
    urls = list(links)
    if args.limit:
        urls = urls[:args.limit]

    results: dict[str, dict] = {}
    with ThreadPoolExecutor(max_workers=max(1, args.concurrency)) as pool:
        futs = {pool.submit(probe, u, args.timeout): u for u in urls}
        for fut in as_completed(futs):
            u = futs[fut]
            try:
                results[u] = fut.result()
            except Exception as e:  # noqa: BLE001
                results[u] = {
                    "code": None, "status": "network", "kind": "network",
                    "detail": f"probe crashed: {e}", "final_url": u, "method": "HEAD",
                }
    # 保持字典顺序一致
    results = {u: results[u] for u in urls}

    counts = Counter(r["status"] for r in results.values())
    print(f"链接总数 {len(results)}：" + "，".join(
        f"{STATUS_LABELS[st]} {counts[st]}" for st in STATUS_ORDER if counts.get(st)
    ))
    if args.write:
        report = render_report(links, results, args)
        out = Path(args.out) if args.out else (ROOT / "docs" / "audits" / f"link-check-{datetime.now().strftime('%Y-%m-%d')}.md")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(report, encoding="utf-8")
        print(f"已写入 {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())