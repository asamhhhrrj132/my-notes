#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""需求雷达 v1：抓公开热榜，筛出与「AI 工具 / 消费比价 / 生活需求」相关的信号，出每日一页。"""
import json, urllib.request, datetime, re, sys, pathlib, collections

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/126 Safari/537.36"
TOPICS = {
    "AI/工具": ["AI", "人工智能", "大模型", "智能体", "GPT", "DeepSeek", "豆包", "机器人", "算力", "芯片"],
    "消费/比价": ["价格", "涨价", "降价", "国补", "补贴", "促销", "京东", "淘宝", "拼多多", "手机", "家电",
               "双十二", "年货", "消费", "购物", "退货", "快递", "外卖"],
    "生活需求": ["租房", "装修", "搬家", "宠物", "育儿", "养老", "医保", "体检", "旅游", "交通", "打车", "春节"],
}


def get(url, headers=None):
    h = {"User-Agent": UA}
    if headers:
        h.update(headers)
    req = urllib.request.Request(url, headers=h)
    with urllib.request.urlopen(req, timeout=20) as r:
        return r.read().decode("utf-8", "ignore")


def toutiao():
    d = json.loads(get("https://www.toutiao.com/hot-event/hot-board/?origin=toutiao_pc"))
    return [{"src": "头条", "title": x.get("Title", ""), "hot": x.get("HotValue") or 0} for x in d.get("data", [])]


def baidu():
    d = json.loads(get("https://top.baidu.com/api/board?platform=wise&tab=realtime"))
    out = []
    for card in d["data"].get("cards", []):
        for g in card.get("content", []):
            for it in g.get("content", []):
                if it.get("word"):
                    out.append({"src": "百度", "title": it["word"], "hot": it.get("hotScore") or 0})
    return out


GAP_WORDS = ["怎么", "为什么", "如何", "多少", "贵", "涨价", "降价", "降价", "缺", "难", "求", "推荐", "避坑", "骗",
             "退款", "投诉", "排队", "抢", "断货", "停售", "涨价", "免费", "收费", "替代", "平替", "对比", "测评"]


def gap_score(title, hot):
    """失衡分：热度 + 缺口词。热度高且带「求/怎么/贵/缺」这类词 = 有人没被满足。"""
    g = sum(1 for w in GAP_WORDS if w in title)
    h = min(hot / 500_000, 10) if isinstance(hot, (int, float)) else 0
    return round(h + g * 3, 1)


def classify(items):
    buckets = {k: [] for k in TOPICS}
    seen = set()
    for it in items:
        t = it["title"]
        if t in seen:
            continue
        seen.add(t)
        for k, kws in TOPICS.items():
            if any(w.lower() in t.lower() for w in kws):
                buckets[k].append(it)
                break
    return buckets


LOG = pathlib.Path(__file__).resolve().parent / "demand_log.jsonl"


def log_question(text, source="群"):
    with LOG.open("a", encoding="utf-8") as f:
        f.write(json.dumps({"at": datetime.datetime.now().strftime("%Y-%m-%d %H:%M"),
                            "source": source, "text": text}, ensure_ascii=False) + "\n")
    print("记下了:", text)


def recent_questions(days=30, top=8):
    if not LOG.exists():
        return []
    cut = (datetime.datetime.now() - datetime.timedelta(days=days)).strftime("%Y-%m-%d")
    cnt = collections.Counter()
    for line in LOG.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        e = json.loads(line)
        if e["at"][:10] >= cut:
            for w in re.split(r"[\s,，、/]+", e["text"]):
                if len(w) >= 2:
                    cnt[w] += 1
    return cnt.most_common(top)


def main():
    items = []
    errs = []
    for fn in (toutiao, baidu):
        try:
            items += fn()
        except Exception as e:
            errs.append(f"{fn.__name__}: {e}")
    b = classify(items)
    today = datetime.date.today().strftime("%Y-%m-%d")
    lines = [f"# 需求雷达 {today}", f"抓到热榜 {len(items)} 条，命中 {sum(len(v) for v in b.values())} 条"]
    for k, v in b.items():
        lines.append(f"\n## {k}（{len(v)}）")
        for it in sorted(v, key=lambda x: -gap_score(x["title"], x.get("hot", 0)))[:8]:
            hot = f"{it['hot']/10000:.0f}万" if isinstance(it['hot'], (int, float)) and it['hot'] > 10000 else ""
            gs = gap_score(it["title"], it.get("hot", 0))
            tag = " ⚠失衡" if gs >= 6 else ""
            lines.append(f"- [{it['src']}] {it['title']} {hot}（失衡分 {gs}）{tag}")
    qs = recent_questions()
    if qs:
        lines.append("\n## 客户/主人真问过的（近30天）")
        lines.append("、".join(f"{w}×{n}" for w, n in qs))
    if errs:
        lines.append("\n抓取失败：" + "；".join(errs))
    out = "\n".join(lines)
    print(out)
    with open(f"/data/workspace/bots/1/2026-12-23/self_credit/radar_{today}.md", "w", encoding="utf-8") as f:
        f.write(out + "\n")


if __name__ == "__main__":
    if len(sys.argv) >= 3 and sys.argv[1] == "--log":
        log_question(sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else "群")
    else:
        main()
