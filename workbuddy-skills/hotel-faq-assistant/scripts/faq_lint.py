#!/usr/bin/env python3
"""检查 FAQ.md：条目是否有答案、是否过短、是否留占位词、是否重复。

用法: python faq_lint.py FAQ.md
退出码: 0 通过；1 有问题；2 用法错误
"""
import re
import sys

PLACEHOLDERS = ("待补充", "XXX", "TODO", "【", "】")


def parse(text):
    items = []
    cur = None
    for line in text.splitlines():
        s = line.strip()
        if s.startswith("## Q") or s.startswith("##Q"):
            cur = {"q": s.split("：", 1)[-1] if "：" in s else s, "a": ""}
            items.append(cur)
        elif cur is not None and (s.startswith("A：") or s.startswith("A:")):
            cur["a"] = s[1:].lstrip("：:").strip()
    return items


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    try:
        text = open(sys.argv[1], encoding="utf-8").read()
    except OSError as exc:
        print(f"读不到文件：{exc}")
        return 2

    items = parse(text)
    if not items:
        print("没有找到问答条目（格式应为 `## Q：问题` 和 `A：回答`）")
        return 1

    problems = 0
    seen = {}
    for i, it in enumerate(items, 1):
        q, a = it["q"], it["a"]
        if not a:
            print(f"[缺答案] 第 {i} 条：{q}")
            problems += 1
            continue
        if len(a) < 8:
            print(f"[答案过短] 第 {i} 条：{q} → {a}")
            problems += 1
        for ph in PLACEHOLDERS:
            if ph in a:
                print(f"[未填占位] 第 {i} 条：{q} → {a}")
                problems += 1
                break
        key = re.sub(r"\s+", "", q)
        if key in seen:
            print(f"[重复问题] 第 {i} 条与第 {seen[key]} 条重复：{q}")
            problems += 1
        seen[key] = i

    print(f"共 {len(items)} 条问答，发现 {problems} 个待处理项")
    if problems == 0:
        print("✓ 自查通过")
        return 0
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
