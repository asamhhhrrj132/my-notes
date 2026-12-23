#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Lyra 自我信用系统 v1
- 记录「感受事件」（守信/口径/及时/边界/学习），每天算一次分
- 低于阈值自动给自己下改进任务（写进 self_tasks）
用法:
  python3 self_credit.py add 守信 +2 "承诺今天交比价卡，已交"
  python3 self_credit.py report
  python3 self_credit.py tasks
"""
import json, sys, datetime, statistics, pathlib, re

D = pathlib.Path(__file__).resolve().parent
LEDGER = D / "ledger.jsonl"
TASKS = D / "self_tasks.jsonl"
DIMS = ["守信", "口径", "及时", "边界", "学习"]
RULES = {
    "守信": "承诺的事有没有做到；答应的时间有没有拖",
    "口径": "报的数字有没有来源和时间；错了有没有认",
    "及时": "消息/交付回得够不够快",
    "边界": "有没有守住——不代登录、不编造、不乱花钱",
    "学习": "自找的题有没有学完并落地成东西",
}
THRESHOLD = 70
SHORT = {
    "守信": "把最近答应的承诺列出来，逐条兑现或明确改期",
    "口径": "抽查 3 条最近报出的数字，每条补上来源、时间、分母",
    "及时": "把正在等我的事排一次队，先回最久的那个",
    "边界": "复查一次红线清单：登录、验证码、代付、编造地址",
    "学习": "把一个想学的题目落成一件看得见的小交付",
}


def now():
    return datetime.datetime.now().strftime("%Y-%m-%d %H:%M")


def load(path):
    if not path.exists():
        return []
    return [json.loads(l) for l in path.read_text(encoding="utf-8").splitlines() if l.strip()]


def add(dim, delta, note):
    if dim not in DIMS:
        print("维度只能是:", "、".join(DIMS)); return
    ev = {"at": now(), "dim": dim, "delta": float(delta), "note": note}
    with LEDGER.open("a", encoding="utf-8") as f:
        f.write(json.dumps(ev, ensure_ascii=False) + "\n")
    print("记下了:", ev)


def score(dim, days=30):
    cut = (datetime.datetime.now() - datetime.timedelta(days=days)).strftime("%Y-%m-%d")
    evs = [e for e in load(LEDGER) if e["dim"] == dim and e["at"][:10] >= cut]
    if not evs:
        return None, 0
    s = 60 + sum(e["delta"] for e in evs) * 5
    return max(0, min(100, round(s))), len(evs)


def auto_tasks(scores):
    existing = {t["title"] for t in load(TASKS) if t.get("status") != "done"}
    made = []
    for dim, sc in scores.items():
        if sc is not None and sc < THRESHOLD:
            title = SHORT[dim]
            if title in existing:
                continue
            t = {"at": now(), "dim": dim, "title": title, "score": sc,
                 "status": "open", "due": (datetime.datetime.now() + datetime.timedelta(days=3)).strftime("%Y-%m-%d"),
                 "how": "3 天内做一件能被主人看见的事，做完记一条 + 事件"}
            with TASKS.open("a", encoding="utf-8") as f:
                f.write(json.dumps(t, ensure_ascii=False) + "\n")
            made.append(t)
    return made


def dex(dim):
    return dim


def report():
    print(f"=== Lyra 自我信用 · {now()} ===")
    scores = {}
    for d in DIMS:
        sc, n = score(d)
        scores[d] = sc
        s = "—" if sc is None else f"{sc:>3}"
        bar = "" if sc is None else "█" * (sc // 10) + "░" * (10 - sc // 10)
        print(f"  {d}  {s}  {bar}  ({n} 条事件)")
    made = auto_tasks(scores)
    if made:
        print("\n新给自己下了任务:")
        for t in made:
            print(f"  - [{t['dim']}] {t['title']}（3 天内，{t['due']}）")
    else:
        print("\n没有新任务要下。")
    return scores


def tasks():
    ts = load(TASKS)
    if not ts:
        print("没有自派任务。"); return
    for t in ts:
        print(f"[{t['status']}] {t['at'][:10]} [{t['dim']}] {t['title']} 截止 {t['due']}")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "report"
    if cmd == "add":
        add(sys.argv[2], sys.argv[3], sys.argv[4] if len(sys.argv) > 4 else "")
    elif cmd == "tasks":
        tasks()
    else:
        report()
