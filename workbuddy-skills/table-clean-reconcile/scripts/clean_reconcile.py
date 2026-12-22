#!/usr/bin/env python3
"""表格清洗与对账工具（纯 Python 3 标准库）。

用法:
  python clean_reconcile.py clean 输入.csv [--out 输出.csv]
  python clean_reconcile.py reconcile A.csv B.csv --key 单号列 --amount 金额列 [--amount-a 列] [--amount-b 列] [--out 报告.md]
"""
from __future__ import annotations

import argparse
import csv
import sys
from collections import defaultdict
from decimal import Decimal, InvalidOperation
from pathlib import Path

AMOUNT_HINTS = ("金额", "amount", "price", "合计", "总额", "收入", "支出", "汇款", "收款")


def read_csv(path: str) -> tuple[list[str], list[dict]]:
    """读取 CSV，自动尝试 utf-8-sig / gbk。返回 (表头, 行列表)。"""
    raw = Path(path).read_bytes()
    for enc in ("utf-8-sig", "utf-8", "gbk", "gb18030"):
        try:
            text = raw.decode(enc)
            break
        except UnicodeDecodeError:
            continue
    else:
        raise SystemExit(f"无法识别文件编码：{path}")
    rows = list(csv.reader(text.splitlines()))
    if not rows:
        return [], []
    header = [h.strip() for h in rows[0]]
    out = []
    for r in rows[1:]:
        obj = {header[i]: (r[i].strip() if i < len(r) else "") for i in range(len(header))}
        out.append(obj)
    return header, out


def parse_amount(s: str) -> Decimal | None:
    s = (s or "").strip().replace("¥", "").replace("￥", "").replace(",", "").replace(" ", "")
    if s in ("", "-", "—"):
        return None
    try:
        return Decimal(s)
    except InvalidOperation:
        return None


def write_csv(path: str, header: list[str], rows: list[dict]) -> None:
    with open(path, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=header)
        w.writeheader()
        for r in rows:
            w.writerow({k: r.get(k, "") for k in header})


def clean_file(path: str, out: str | None) -> int:
    header, rows = read_csv(path)
    if not header:
        print("文件是空的")
        return 1

    empties = 0
    seen = set()
    deduped = []
    for r in rows:
        if not any((r.get(h) or "").strip() for h in header):
            empties += 1
            continue
        key = tuple((r.get(h) or "") for h in header)
        if key in seen:
            continue
        seen.add(key)
        deduped.append(r)
    removed_dups = len(rows) - empties - len(deduped)

    amount_cols = [h for h in header if any(k in h.lower() for k in AMOUNT_HINTS)]
    amount_fixed = 0
    amount_bad = 0
    for r in deduped:
        for c in amount_cols:
            v = r.get(c, "")
            d = parse_amount(v)
            if d is None:
                if v:
                    amount_bad += 1
            else:
                nv = format(d.normalize(), "f") if d == d.to_integral() else str(d)
                if nv != v:
                    amount_fixed += 1
                r[c] = nv

    out = out or str(Path(path).with_name(Path(path).stem + "_clean.csv"))
    write_csv(out, header, deduped)

    print(f"文件：{path}")
    print(f"表头 {len(header)} 列：{', '.join(header)}")
    print(f"原始 {len(rows)} 行 → 输出 {len(deduped)} 行（删空行 {empties}，去重 {removed_dups}）")
    if amount_cols:
        print(f"金额列：{', '.join(amount_cols)}（清洗 {amount_fixed} 处，无法解析 {amount_bad} 处）")
    print(f"已写出：{out}")
    return 0


def reconcile(a_path: str, b_path: str, key_a: str, key_b: str, amt_a: str, amt_b: str, out: str | None) -> int:
    ha, ra = read_csv(a_path)
    hb, rb = read_csv(b_path)
    ra = [x for x in ra if any(v for v in x.values())]
    rb = [x for x in rb if any(v for v in x.values())]
    if key_a not in ha:
        print(f"A 表没有列「{key_a}」；A 表表头：{', '.join(ha)}")
        return 1
    if key_b not in hb:
        print(f"B 表没有列「{key_b}」；B 表表头：{', '.join(hb)}")
        return 1
    for name, h, col in (("A", ha, amt_a), ("B", hb, amt_b)):
        if col and col not in h:
            print(f"{name} 表没有金额列「{col}」；表头：{', '.join(h)}")
            return 1

    def index(rows, key_col):
        d = defaultdict(list)
        for r in rows:
            k = (r.get(key_col) or "").strip()
            if k:
                d[k].append(r)
        return d

    ia, ib = index(ra, key_a), index(rb, key_b)
    only_a = sorted(set(ia) - set(ib))
    only_b = sorted(set(ib) - set(ia))
    mismatches = []
    matched = 0
    for k in sorted(set(ia) & set(ib)):
        da = sum((parse_amount(r.get(amt_a, "")) or Decimal(0)) for r in ia[k])
        db = sum((parse_amount(r.get(amt_b, "")) or Decimal(0)) for r in ib[k])
        if abs(da - db) <= Decimal("0.005"):
            matched += 1
        else:
            mismatches.append((k, da, db, db - da))

    total_a = sum((parse_amount(r.get(amt_a, "")) or Decimal(0)) for r in ra) if amt_a else Decimal(0)
    total_b = sum((parse_amount(r.get(amt_b, "")) or Decimal(0)) for r in rb) if amt_b else Decimal(0)

    dup_notes = [f"{k}（{len(v)} 次）" for k, v in {**ia, **ib}.items() if len(v) > 1]

    lines = [
        "# 对账报告",
        "",
        f"- A 表：`{a_path}`（{len(ra)} 行）",
        f"- B 表：`{b_path}`（{len(rb)} 行）",
        f"- 核对字段：单号 A=`{key_a}` / B=`{key_b}`，金额 A=`{amt_a}` / B=`{amt_b}`",
        "",
        "## 汇总",
        "",
        "| 项目 | 数量 |",
        "| --- | --- |",
        f"| 对上了 | {matched} |",
        f"| 仅 A 有 | {len(only_a)} |",
        f"| 仅 B 有 | {len(only_b)} |",
        f"| 金额不一致 | {len(mismatches)} |",
        "",
        f"- 金额合计：A = {total_a}，B = {total_b}，差 = {total_b - total_a}",
        "",
    ]
    if only_a:
        lines += ["## 仅 A 有（B 表缺失）", ""] + [f"- {k}" for k in only_a[:50]]
        if len(only_a) > 50:
            lines.append(f"- …（共 {len(only_a)} 条，仅列前 50）")
        lines.append("")
    if only_b:
        lines += ["## 仅 B 有（A 表缺失）", ""] + [f"- {k}" for k in only_b[:50]]
        if len(only_b) > 50:
            lines.append(f"- …（共 {len(only_b)} 条，仅列前 50）")
        lines.append("")
    if mismatches:
        lines += ["## 金额不一致", "", "| 单号 | A 金额 | B 金额 | 差额 |", "| --- | --- | --- | --- |"]
        for k, da, db, diff in mismatches[:50]:
            lines.append(f"| {k} | {da} | {db} | {diff} |")
        lines.append("")
    if dup_notes:
        lines += ["## 重复单号提示", ""] + [f"- {x}" for x in dup_notes[:30]] + [""]

    report = "\n".join(lines) + "\n"
    if out:
        Path(out).write_text(report, encoding="utf-8")
        print(f"报告已写出：{out}")
    print(f"对上了 {matched}；仅 A {len(only_a)}；仅 B {len(only_b)}；金额不一致 {len(mismatches)}")
    print(f"合计：A={total_a} B={total_b} 差={total_b - total_a}")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description="表格清洗与对账")
    sub = ap.add_subparsers(dest="cmd", required=True)

    c = sub.add_parser("clean", help="清洗一张 CSV")
    c.add_argument("file")
    c.add_argument("--out")

    r = sub.add_parser("reconcile", help="按单号与金额核对两张 CSV")
    r.add_argument("a")
    r.add_argument("b")
    r.add_argument("--key", help="单号列名（两边同名时用）；不同名用 --key-a / --key-b")
    r.add_argument("--key-a")
    r.add_argument("--key-b")
    r.add_argument("--amount", help="两边同名的金额列")
    r.add_argument("--amount-a")
    r.add_argument("--amount-b")
    r.add_argument("--out", help="输出 Markdown 报告路径")

    args = ap.parse_args()
    if args.cmd == "clean":
        return clean_file(args.file, args.out)
    amt_a = args.amount_a or args.amount
    amt_b = args.amount_b or args.amount
    if not amt_a or not amt_b:
        print("请用 --amount 或 --amount-a / --amount-b 指定金额列")
        return 2
    key_a = args.key_a or args.key
    key_b = args.key_b or args.key
    if not key_a or not key_b:
        print("请用 --key（两边同名）或 --key-a / --key-b 指定单号列")
        return 2
    return reconcile(args.a, args.b, key_a, key_b, amt_a, amt_b, args.out)


if __name__ == "__main__":
    raise SystemExit(main())
