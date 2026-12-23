#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
比价导购小工具  v1
用法:
  python3 bijia.py 耳机                 # 按关键词查（京东）
  python3 bijia.py 耳机 --tb            # 查淘宝/天猫
  python3 bijia.py "https://item.jd.com/xxx.html"   # 直接贴商品链接
  python3 bijia.py 纸巾 --top 5         # 只看前 5 条
输出: 一张可发群里的「比价卡」（到手价、单价、店铺、券）。
数据源: chajia.softyun.com（京东联盟 / 淘宝联盟公开价，2026-12-24 实测可抓）。
"""
import re, sys, html, urllib.parse, urllib.request, argparse, json, time

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/126 Safari/537.36"
BASE = "https://chajia.softyun.com"


def fetch(url, timeout=20):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read().decode("utf-8", "ignore")


def clean(s):
    s = re.sub(r"<[^>]+>", "", s or "")
    return html.unescape(re.sub(r"\s+", " ", s)).strip()


def parse_cards(page):
    cards = re.split(r'<div class="card">', page)[1:]
    rows = []
    for c in cards:
        m = re.search(r'<span class="final">¥<b>([0-9.]+)</b>', c)
        if not m:
            continue
        price = float(m.group(1))
        nm = re.search(r'class="name"[^>]*>(.*?)</a>', c, re.S)
        name = clean(nm.group(1)) if nm else ""
        shop = re.search(r'class="shop">(.*?)</div>', c)
        shop = clean(shop.group(1)) if shop else ""
        tag = re.search(r'class="tag[^"]*">(.*?)</span>', c)
        tag = clean(tag.group(1)) if tag else ""
        orig = re.search(r'class="orig">(.*?)</span>', c)
        orig = clean(orig.group(1)) if orig else ""
        coupons = [clean(x) for x in re.findall(r'class="(?:coupon|promo)">(.*?)</span>', c)]
        row = {"price": price, "name": name, "shop": shop, "tag": tag,
               "orig": orig, "coupon": " / ".join([x for x in coupons if x])}
        # 规格：包 / 抽 / 片 / 卷 / 只 / 瓶 …
        pk = re.search(r'(\d+)\s*包', name)
        ch = re.search(r'(\d+)\s*抽', name)
        if pk:
            n = int(pk.group(1))
            row["unit"] = round(price / n, 2)
            row["unit_label"] = "元/包"
            if ch:
                row["unit"] = round(price / (n * int(ch.group(1)) / 100), 2)
                row["unit_label"] = "元/100抽"
        rows.append(row)
    return rows


def search(q, tb=False):
    url = f"{BASE}/search.php?q={urllib.parse.quote(q)}" + ("&p=tb" if tb else "")
    return rows_from(url)


def rows_from(url):
    page = fetch(url)
    rows = parse_cards(page)
    return rows


def is_official(r):
    t = r.get("tag", "") + r.get("shop", "")
    return 0 if ("自营" in t or "官方旗舰" in t or "旗舰店" in t) else 1


def card(q, rows, top=6, tb=False):
    channel = "淘宝/天猫" if tb else "京东"
    rows = sorted(rows, key=lambda r: (is_official(r), r.get("unit") or r["price"]))
    out = [f"「{q}」{channel} 比价卡（{time.strftime('%m-%d %H:%M')}）"]
    for i, r in enumerate(rows[:top], 1):
        unit = f" ｜ {r['unit']}{r['unit_label']}" if r.get("unit") else ""
        star = "★" if i == 1 else " "
        out.append(f"{star}{i}. ¥{r['price']:.2f}{unit} ｜ {r['name'][:40]} ｜ {r['tag']} {r['shop']}"
                   + (f" ｜ 券:{r['coupon']}" if r["coupon"] else ""))
    out.append("→ 下单前用返利 App（京粉/一淘）转一次链接，自己拿佣金；确认收货后才结算。")
    out.append("数据源 chajia.softyun.com（联盟价，实时以商品页为准）")
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("q", help="商品名 或 商品链接")
    ap.add_argument("--tb", action="store_true", help="查淘宝/天猫")
    ap.add_argument("--all", action="store_true", help="京东+淘宝/天猫 一起查")
    ap.add_argument("--top", type=int, default=6)
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    targets = [("京东", False), ("淘宝/天猫", True)] if a.all else [("淘宝/天猫" if a.tb else "京东", a.tb)]
    got = False
    for label, tb in targets:
        try:
            rows = search(a.q, tb)
        except Exception as e:
            print(f"「{a.q}」{label} 查询失败：{e}")
            continue
        if not rows:
            print(f"「{a.q}」{label} 没查到结果。")
            continue
        got = True
        if a.json:
            print(json.dumps(rows[:a.top], ensure_ascii=False, indent=1))
        else:
            print(card(a.q, rows, a.top, tb))
            print()
    if not got and not a.json:
        print("两个渠道都没查到（可能商品未被收录，或链接格式不支持）。")


if __name__ == "__main__":
    main()
