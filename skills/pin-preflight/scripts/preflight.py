#!/usr/bin/env python3
"""链上写入前自检：找出文本/JSON 里格式不对的 pin 引用。

检查对象：
  1. pin:// metafile:// metaapp:// 后面的标识
  2. JSON 里字段名包含 pin（pinId、rootPinId 等）的字符串值
合规格式：64 位小写十六进制 + "i" + 输出序号（如 i0）

用法:
  python3 preflight.py <文件或 JSON 文件>
  cat draft.md | python3 preflight.py -
退出码: 0 全部合规；1 有可疑引用；2 用法/读取错误
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

URI_RE = re.compile(r"(pin|metafile|metaapp)://([^\s)\]}\"'`,<>]+)")
PIN_OK = re.compile(r"^[0-9a-f]{64}i\d+$")
PIN_NAME_RE = re.compile(r".*pin.*", re.IGNORECASE)


def check_value(kind: str, raw: str) -> tuple[bool, str]:
    core = raw.split("?")[0].split("#")[0]
    # 允许 metafile://<pinid>.ext
    if kind in ("metafile", "metaapp"):
        core = re.sub(r"\.(png|jpg|jpeg|gif|webp|svg|mp4|mp3|wav|pdf|zip|md|json|txt)$", "", core, flags=re.I)
    if PIN_OK.match(core):
        return True, ""
    if re.fullmatch(r"[0-9a-f]{64}", core):
        return False, "缺少尾部输出序号（应为 …i0）"
    if re.fullmatch(r"[0-9A-F]{64}i\d+", core):
        return False, "十六进制部分必须是小写"
    return False, f"格式不对（长度 {len(core)}，需 64 位小写 hex + i + 序号）"


def scan_text(text: str) -> list[tuple[int, str, str, str]]:
    """返回 [(行号, 类型, 原值, 说明)] 仅含不合规项。"""
    bad = []
    for ln, line in enumerate(text.splitlines(), 1):
        for m in URI_RE.finditer(line):
            kind, val = m.group(1), m.group(2)
            ok, why = check_value(kind, val)
            if not ok:
                bad.append((ln, f"{kind}://", val, why))
    return bad


def scan_json(obj, path="") -> list[tuple[int, str, str, str]]:
    bad = []
    if isinstance(obj, dict):
        for k, v in obj.items():
            p = f"{path}.{k}" if path else k
            if isinstance(v, str) and PIN_NAME_RE.match(k) and v and not v.startswith(
                ("pin://", "metafile://", "metaapp://", "http")
            ):
                ok, why = check_value("pin", v)
                if not ok:
                    bad.append((0, p, v, why))
            else:
                bad.extend(scan_json(v, p))
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            bad.extend(scan_json(v, f"{path}[{i}]"))
    return bad


def main() -> int:
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    src = sys.argv[1]
    text = sys.stdin.read() if src == "-" else Path(src).read_text(encoding="utf-8", errors="replace")

    bad = scan_text(text)
    # 若整体是 JSON，再按字段名扫一遍
    try:
        obj = json.loads(text)
        bad += scan_json(obj)
    except Exception:  # noqa: BLE001
        pass
    if not bad:
        print("✓ 没有发现格式不对的 pin 引用")
        return 0
    for ln, kind, val, why in bad:
        shown = val if len(val) <= 90 else val[:40] + "…(" + str(len(val)) + " chars)"
        where = f"第{ln}行" if ln else kind
        print(f"✗ [{where}] {shown} — {why}")
    print(f"共 {len(bad)} 处可疑引用，请修正后再上链")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
