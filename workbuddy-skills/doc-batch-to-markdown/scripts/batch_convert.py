#!/usr/bin/env python3
"""批量把文档转换为 Markdown，并生成 _index.md / _summary.json。

用法:
    python batch_convert.py <输入目录> [--out 输出目录] [--recursive] [--dry-run] [--json]
"""
from __future__ import annotations

import argparse
import datetime as _dt
import json
import sys
from pathlib import Path

SUPPORTED = {
    ".pdf", ".docx", ".doc", ".xlsx", ".xls", ".pptx", ".ppt",
    ".html", ".htm", ".csv", ".txt", ".md", ".json", ".xml", ".epub",
}
TEXT_LIKE = {".txt", ".md", ".json", ".xml"}


def parse_args() -> argparse.Namespace:
    ap = argparse.ArgumentParser(description="批量文档转 Markdown")
    ap.add_argument("input", help="输入目录或单个文件")
    ap.add_argument("--out", default=None, help="输出目录，默认 <输入目录>_md")
    ap.add_argument("--recursive", action="store_true", help="递归子目录")
    ap.add_argument("--dry-run", action="store_true", help="只列出将处理的文件")
    ap.add_argument("--json", action="store_true", help="额外输出 _summary.json")
    return ap.parse_args()


def iter_files(root: Path, recursive: bool) -> list[Path]:
    if root.is_file():
        return [root]
    pattern = "**/*" if recursive else "*"
    return sorted(p for p in root.glob(pattern) if p.is_file() and p.suffix.lower() in SUPPORTED)


def convert_one(md, src: Path) -> str:
    """返回转换后的 markdown 文本。"""
    if src.suffix.lower() in TEXT_LIKE:
        return src.read_text(encoding="utf-8", errors="replace")
    result = md.convert(str(src))
    return (result.text_content or "").strip()


def main() -> int:
    args = parse_args()
    src_root = Path(args.input).expanduser().resolve()
    if not src_root.exists():
        print(f"输入路径不存在：{src_root}", file=sys.stderr)
        return 2

    files = iter_files(src_root, args.recursive)
    if not files:
        print(f"没有找到支持的文档：{src_root}")
        return 0

    out_root = Path(args.out).expanduser().resolve() if args.out else src_root.with_name(src_root.name + "_md")
    base = src_root if src_root.is_dir() else src_root.parent

    if args.dry_run:
        for f in files:
            print(f"[list] {f.relative_to(base)}")
        print(f"共 {len(files)} 个文件（dry-run）")
        return 0

    try:
        from markitdown import MarkItDown
    except ImportError:
        print(
            "缺少 markitdown。请先安装：\n"
            '  pip install "markitdown[docx,pdf,xlsx,pptx]"',
            file=sys.stderr,
        )
        return 3

    md = MarkItDown()
    out_root.mkdir(parents=True, exist_ok=True)
    rows = []
    used: set[Path] = set()

    for src in files:
        rel = src.relative_to(base)
        out_rel = rel.with_suffix(".md")
        if out_rel in used:  # 同目录下同名不同后缀（如 a.pdf 与 a.docx），加后缀区分
            out_rel = rel.with_name(f"{rel.stem}_{rel.suffix.lstrip('.')}.md")
        used.add(out_rel)
        out_file = out_root / out_rel
        out_file.parent.mkdir(parents=True, exist_ok=True)
        try:
            text = convert_one(md, src)
            chars = len(text)
            if chars < 20:
                status = "empty"
            else:
                status = "ok"
            out_file.write_text(text + "\n", encoding="utf-8")
        except Exception as exc:  # noqa: BLE001
            status = "failed"
            chars = 0
            out_file.write_text("", encoding="utf-8")
            rows.append({"file": str(rel), "status": status, "chars": chars, "error": str(exc)[:200]})
            print(f"[failed] {rel}: {exc}")
            continue
        rows.append({"file": str(rel), "status": status, "chars": chars})
        print(f"[{status}] {rel} -> {out_file.relative_to(out_root)} ({chars} 字符)")

    ok = sum(1 for r in rows if r["status"] == "ok")
    empty = sum(1 for r in rows if r["status"] == "empty")
    failed = sum(1 for r in rows if r["status"] == "failed")

    index_lines = [
        "# 转换索引",
        "",
        f"- 生成时间：{_dt.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
        f"- 输入：`{src_root}`",
        f"- 成功 {ok}，空文本（疑似扫描件）{empty}，失败 {failed}，共 {len(rows)}",
        "",
        "| 文件 | 状态 | 字符数 | 备注 |",
        "| --- | --- | --- | --- |",
    ]
    for r in rows:
        note = r.get("error", "")
        if r["status"] == "empty":
            note = "可能是扫描件或图片型 PDF，需要 OCR"
        index_lines.append(f"| {r['file']} | {r['status']} | {r['chars']} | {note} |")
    (out_root / "_index.md").write_text("\n".join(index_lines) + "\n", encoding="utf-8")

    if args.json:
        (out_root / "_summary.json").write_text(
            json.dumps({"input": str(src_root), "out": str(out_root), "items": rows}, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )

    print(f"完成：ok={ok} empty={empty} failed={failed}，输出目录：{out_root}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
