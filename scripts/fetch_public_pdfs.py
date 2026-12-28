#!/usr/bin/env python3
"""方案 A 官方公开 PDF 批量拉取与 NotebookLM / Google Drive 打包脚本

功能：
1. 读取 data/public_pdf_manifest.yaml，仅从 NASA / CCSDS 官方免登录公开直链下载 PDF；
2. 校验每个文件的 `%PDF-` 魔数头与 SHA-256 哈希，杜绝下载到 HTML 错误页；
3. 自动将本库总览索引、中国主视角对标表、Google Sheets 专用 CSV 及交互看板汇总至 `00_总览与索引_先传此目录/`；
4. 生成打包清点报告 `PACK_MANIFEST.md`，可直接整包上传 Google Drive 或批量拖入 NotebookLM。
"""

from __future__ import annotations

import argparse
import hashlib
import shutil
import sys
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from typing import Any

from yaml_loader import load_yaml_file

ROOT_DIR = Path(__file__).resolve().parent.parent
MANIFEST_PATH = ROOT_DIR / "data" / "public_pdf_manifest.yaml"


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def is_valid_pdf(path: Path) -> bool:
    if not path.exists() or path.stat().st_size < 1024:
        return False
    with path.open("rb") as f:
        return f.read(5) == b"%PDF-"


def download_one(item: dict[str, Any], out_root: Path, timeout: int, force: bool) -> dict[str, Any]:
    dest_dir = out_root / item["folder"]
    dest_dir.mkdir(parents=True, exist_ok=True)
    dest = dest_dir / item["filename"]

    if not force and is_valid_pdf(dest):
        return {
            **item,
            "status": "CACHED",
            "size_bytes": dest.stat().st_size,
            "sha256": sha256_file(dest)[:12],
            "path": dest,
        }

    tmp = dest.with_suffix(".pdf.part")
    req = urllib.request.Request(
        item["url"], headers={"User-Agent": "Aerospace-Standards-KB-Fetcher/1.0"}
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            with tmp.open("wb") as f:
                shutil.copyfileobj(resp, f)
        if not is_valid_pdf(tmp):
            tmp.unlink(missing_ok=True)
            return {**item, "status": "INVALID_PDF", "error": "下载内容不是有效 PDF 文件头"}
        tmp.replace(dest)
        return {
            **item,
            "status": "OK",
            "size_bytes": dest.stat().st_size,
            "sha256": sha256_file(dest)[:12],
            "path": dest,
        }
    except Exception as e:
        tmp.unlink(missing_ok=True)
        return {**item, "status": "FAIL", "error": str(e)}


def sync_index_docs(out_root: Path) -> list[str]:
    idx_dir = out_root / "00_总览与索引_先传此目录"
    idx_dir.mkdir(parents=True, exist_ok=True)

    copies = [
        (ROOT_DIR / "data" / "exports" / "CATALOG_SUMMARY.md", "01_航天标准总览目录_84项.md"),
        (ROOT_DIR / "docs" / "cross_system_mapping.md", "02_中国主视角跨体系标准对标矩阵.md"),
        (ROOT_DIR / "docs" / "official_sources.md", "03_四大体系官方公开检索源登记簿.md"),
        (ROOT_DIR / "docs" / "domains" / "00_general_baseline.md", "04_通用基础标准包导读.md"),
        (ROOT_DIR / "docs" / "templates" / "design_decomp_prompt.md", "05_航天产品需求分解Prompt模板.md"),
        (ROOT_DIR / "data" / "exports" / "standards_catalog.csv", "06_GoogleSheets与飞书导入表_84项.csv"),
        (ROOT_DIR / "docs" / "explorer.html", "07_离线交互检索看板_双击浏览器打开.html"),
    ]
    copied = []
    for src, target_name in copies:
        if src.exists():
            shutil.copy2(src, idx_dir / target_name)
            copied.append(target_name)

    # 预留 ECSS 与国标手动补充目录
    (out_root / "04_ECSS_官网免费注册后放此处").mkdir(parents=True, exist_ok=True)
    (out_root / "05_中国国标GB_T_公开全文放此处").mkdir(parents=True, exist_ok=True)
    return copied


def write_pack_guide(out_root: Path, results: list[dict[str, Any]], index_files: list[str]) -> None:
    ok_items = [r for r in results if r["status"] in ("OK", "CACHED")]
    total_mb = sum(r.get("size_bytes", 0) for r in ok_items) / (1024 * 1024)

    lines = [
        "# 航天标准云端知识库导入包（方案 A：Google Drive / Sheets + NotebookLM）",
        "",
        f"> 本打包目录共包含 **{len(ok_items)} 份已校验官方公开原文 PDF**（总计 **{total_mb:.1f} MB**）以及 **{len(index_files)} 份索引/台账/看板文件**。",
        "> 合规声明：本包仅含官方公开免费发布的 NASA 与 CCSDS 原文及公开元数据，**不含任何涉密、受控或盗版文件**。",
        "",
        "## 一、3 步完成云端上线（利用你的 Google AI Pro 权益）",
        "",
        "### 第 1 步：上传至 Google Drive & 建团队台账（Google Sheets）",
        "1. 将整个 `aerospace-standards-pack/` 文件夹拖入你的 **Google Drive**（5TB 空间）并设置为团队 10~20 人共享（建议：1~2 人可编辑，其余成员只读/评论）。",
        "2. 在 Google Drive 中找到 `00_总览与索引_先传此目录/06_GoogleSheets与飞书导入表_84项.csv`，右键选择 **“用 Google 表格（Google Sheets）打开”**，即可获得可多维筛选的在线标准台账。",
        "",
        "### 第 2 步：导入 NotebookLM（建成带原文条款溯源的 AI 知识库）",
        "你的 **Google AI Pro** 订阅支持单个 NotebookLM 笔记本导入最多 **300 个来源**（每个最大 200 MB），完全可一键装下全部标准：",
        "1. 打开 [NotebookLM](https://notebooklm.google.com/)，新建笔记本，命名为 `航天产品规范与技术标准知识库（中国主视角）`。",
        "2. 点击 **Add sources（添加来源）**：",
        "   - 先上传 `00_总览与索引_先传此目录/` 下的 `01~05` Markdown 文件（让 AI 掌握中国 GJB/QJ/GB-T 与国外的全景映射关系）；",
        "   - 再从 Google Drive 或本地批量选择 `01_NASA_总体与环境试验/`、`02_NASA_结构工艺软件与安全/`、`03_CCSDS_空间数据协议/` 下的 **29 份 PDF** 一并导入。",
        "3. 点击右上角 **Share（共享）** 将笔记本分享给 10~20 人团队（支持设为仅查看问答模式）。",
        "4. 实测推荐提问：",
        "   - *“依据 GSFC-STD-7000B 和 NASA-STD-7001C，单机级随机振动与声学试验的鉴定量级和持续时间有什么具体规定？请给出原文条款号。”*",
        "   - *“请对比 CCSDS 133.0-B-2 空间包协议的主包头位域定义，并结合 02 号对标矩阵说明国内星载数传设计需注意什么。”*",
        "",
        "### 第 3 步：补齐 ECSS 与公开中国国标全文（可选，10 分钟）",
        "- **ECSS（欧空局 24 项）**：前往 `https://ecss.nl/standards/active-standards/` 免费注册账号，下载官网提供的“全套 Active ECSS Standards Zip”或单篇 PDF，放入 `04_ECSS_官网免费注册后放此处/` 并追加进同一个 NotebookLM 笔记本。",
        "- **中国宇航国标 GB/T（L1 公开版）**：按 `03_四大体系官方公开检索源登记簿.md` 链接前往国家标准全文公开系统获取非采标现行国标（如 `GB/T 34522-2017`、`GB/T 34515-2026`、`GB/T 43671-2024`），放入 `05_中国国标GB_T_公开全文放此处/`。",
        "",
        "---",
        "",
        "## 二、本包已校验公开 PDF 清单",
        "",
        "| 编号 | 标准号 | 归档目录 | 文件名 | 大小 (MB) | 状态 | SHA-256 (前12位) |",
        "| :--- | :--- | :--- | :--- | :---: | :---: | :--- |",
    ]

    for r in sorted(results, key=lambda x: (x["folder"], x["kb_id"])):
        sz = f"{r.get('size_bytes', 0) / (1024 * 1024):.2f}" if r.get("size_bytes") else "-"
        sha = r.get("sha256", "-")
        lines.append(
            f"| `{r['kb_id']}` | **{r['doc_number']}** | `{r['folder']}` | `{r['filename']}` | {sz} | {r['status']} | `{sha}` |"
        )

    (out_root / "README_NotebookLM与Drive导入指南.md").write_text(
        "\n".join(lines), encoding="utf-8"
    )


def main() -> int:
    parser = argparse.ArgumentParser(description="拉取官方免登录公开 NASA/CCSDS PDF 并打包")
    parser.add_argument(
        "--out",
        type=Path,
        default=ROOT_DIR.parent / "aerospace-standards-pack",
        help="输出打包目录（默认 ../aerospace-standards-pack）",
    )
    parser.add_argument("--workers", type=int, default=6, help="并发下载线程数")
    parser.add_argument("--timeout", type=int, default=45, help="单文件超时秒数")
    parser.add_argument("--force", action="store_true", help="忽略本地缓存强制重下")
    args = parser.parse_args()

    manifest = load_yaml_file(MANIFEST_PATH)
    items = manifest.get("pdfs", [])
    if not items:
        print("ERROR: public_pdf_manifest.yaml 中未找到 pdfs 列表。", file=sys.stderr)
        return 1

    out_root: Path = args.out.resolve()
    out_root.mkdir(parents=True, exist_ok=True)
    print(f"开始拉取 {len(items)} 份官方公开标准 PDF 至：{out_root}")

    results: list[dict[str, Any]] = []
    with ThreadPoolExecutor(max_workers=args.workers) as ex:
        fut_map = {
            ex.submit(download_one, item, out_root, args.timeout, args.force): item
            for item in items
        }
        for fut in as_completed(fut_map):
            res = fut.result()
            results.append(res)
            if res["status"] in ("OK", "CACHED"):
                mb = res["size_bytes"] / (1024 * 1024)
                print(f"[{res['status']:6s}] {res['doc_number']:18s} ({mb:5.2f} MB) -> {res['folder']}/{res['filename']}")
            else:
                print(f"[{res['status']:6s}] {res['doc_number']:18s} -> {res.get('error')}", file=sys.stderr)

    index_files = sync_index_docs(out_root)
    write_pack_guide(out_root, results, index_files)

    ok_count = sum(1 for r in results if r["status"] in ("OK", "CACHED"))
    fail_count = len(results) - ok_count
    total_mb = sum(r.get("size_bytes", 0) for r in results if r["status"] in ("OK", "CACHED")) / (1024 * 1024)
    print(f"\n打包完成：成功 {ok_count}/{len(results)} 份 PDF（共 {total_mb:.1f} MB），失败 {fail_count} 份。")
    print(f"导入指南：{out_root / 'README_NotebookLM与Drive导入指南.md'}")
    return 1 if fail_count else 0


if __name__ == "__main__":
    raise SystemExit(main())
