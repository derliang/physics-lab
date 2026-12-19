#!/usr/bin/env python3
"""只驗證、不寫檔的上架檢查：呼叫 scripts/build_catalog.py 的 build()，與 GitHub Actions 部署前的檢查同一套規則。

為什麼另寫：build_catalog.py 直接執行會改寫 simulations.json；push 前只要知道「會不會過」，不該動到工作樹。
本檔不修改產生器（AGENTS.md：上架對話不得改產生器）。
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import build_catalog  # noqa: E402

for stream in (sys.stdout, sys.stderr):
    if hasattr(stream, "reconfigure"):
        stream.reconfigure(encoding="utf-8")
try:
    catalog = build_catalog.build(build_catalog.ROOT)
except build_catalog.CatalogError as exc:
    print("上架檢查未通過（%d 項）：" % len(exc.errors), file=sys.stderr)
    for line in exc.errors:
        print("  - %s" % line, file=sys.stderr)
    sys.exit(1)
print("上架檢查通過：%d 個已上架動畫" % len(catalog))
