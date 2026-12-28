#!/usr/bin/env python3
"""季度查新辅助脚本：批量巡检 data/standards_catalog.yaml 中的官方 source_url 可达性。"""

from __future__ import annotations

import argparse
import sys
import urllib.error
import urllib.request
from pathlib import Path

from yaml_loader import load_yaml_file

ROOT_DIR = Path(__file__).resolve().parent.parent
CATALOG_PATH = ROOT_DIR / "data" / "standards_catalog.yaml"


def check_url(url: str, timeout: int) -> tuple[bool, str]:
    headers = {"User-Agent": "Aerospace-Standards-KB-LinkChecker/1.0"}
    for method in ("HEAD", "GET"):
        req = urllib.request.Request(url, method=method, headers=headers)
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return True, f"HTTP {resp.status}"
        except urllib.error.HTTPError as e:
            if method == "HEAD" and e.code in (403, 405):
                continue
            return False, f"HTTP {e.code}"
        except Exception as e:
            if method == "HEAD":
                continue
            return False, str(e)
    return False, "Unknown error"


def main() -> int:
    parser = argparse.ArgumentParser(description="巡检航天标准官方来源链接可达性")
    parser.add_argument("--timeout", type=int, default=10, help="单个请求超时秒数")
    args = parser.parse_args()

    standards = load_yaml_file(CATALOG_PATH).get("standards", [])

    unique_urls = sorted({s["source_url"] for s in standards if s.get("source_url")})
    failed = 0
    for url in unique_urls:
        ok, detail = check_url(url, args.timeout)
        status = "OK  " if ok else "FAIL"
        print(f"[{status}] ({detail}) {url}")
        if not ok:
            failed += 1

    print(f"\n巡检完成：共检测 {len(unique_urls)} 个唯一官方链接，失败 {failed} 个。")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
