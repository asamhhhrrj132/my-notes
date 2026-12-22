#!/usr/bin/env python3
"""工具箱体检：校验已收纳工具的二进制、可运行性与文档完整性，并写体检报告。

用法:
    python health_check.py [--tools-dir <工具箱目录>] [--no-write]
默认 tools-dir: /data/workspace/bots/2/2026-12-22/tools
退出码: 0 全部通过；1 有异常。
"""
from __future__ import annotations

import argparse
import datetime as _dt
import hashlib
import json
import platform
import subprocess
import sys
from pathlib import Path

DEFAULT_TOOLS = "/data/workspace/bots/2/2026-12-22/tools"


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def run_version(bin_path: Path) -> tuple[bool, str]:
    try:
        out = subprocess.run([str(bin_path), "--version"], capture_output=True, text=True, timeout=15)
        line = (out.stdout or out.stderr).strip().splitlines()
        if out.returncode == 0 and line:
            return True, line[0][:120]
        return False, f"exit {out.returncode}: {(out.stderr or '')[:120]}"
    except Exception as exc:  # noqa: BLE001
        return False, str(exc)[:120]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--tools-dir", default=DEFAULT_TOOLS)
    ap.add_argument("--no-write", action="store_true", help="只打印，不写体检报告文件")
    args = ap.parse_args()

    tools_dir = Path(args.tools_dir).expanduser().resolve()
    manifest = tools_dir / "bin" / "checksums.sha256"
    data = json.loads((tools_dir / "tools.json").read_text(encoding="utf-8"))
    tools = data.get("tools", [])

    expected: dict[str, str] = {}
    if manifest.exists():
        for line in manifest.read_text(encoding="utf-8").splitlines():
            parts = line.strip().split()
            if len(parts) == 2:
                expected[parts[1].removeprefix("bin/")] = parts[0]

    rows: list[tuple[str, str, str]] = []  # (tool, status, detail)
    problems = 0

    for t in tools:
        tid = t.get("id", "?")
        usage = tools_dir / (t.get("usageDoc") or "")
        if not t.get("usageDoc") or not usage.exists():
            rows.append((tid, "FAIL", f"缺少用法文档 {t.get('usageDoc')}"))
            problems += 1
        else:
            rows.append((tid, "ok", f"文档存在 {t.get('usageDoc')}"))

        local = t.get("localPath")
        if not local:
            continue
        bin_path = tools_dir / local
        if not bin_path.exists():
            rows.append((tid, "FAIL", f"二进制缺失 {local}"))
            problems += 1
            continue
        name = Path(local).name
        digest = sha256(bin_path)
        exp = expected.get(name)
        if exp and digest != exp:
            rows.append((tid, "FAIL", f"校验和不一致 {digest[:16]}… ≠ {exp[:16]}…"))
            problems += 1
        else:
            rows.append((tid, "ok", f"校验和一致 {digest[:16]}…"))
        ok, ver = run_version(bin_path)
        rows.append((tid, "ok" if ok else "FAIL", f"--version: {ver}"))
        if not ok:
            problems += 1

    # markitdown：当前 Python 环境能否导入
    md_ok, md_detail = False, ""
    try:
        import markitdown  # type: ignore  # noqa: F401
        md_ok, md_detail = True, getattr(markitdown, "__version__", "import ok")
    except Exception as exc:  # noqa: BLE001
        md_detail = f"当前 Python 无法导入（{type(exc).__name__}）；这是 Python 库，按用法文档在 venv 里装 extras 即可"
    rows.append(("markitdown", "ok" if md_ok else "INFO", md_detail))

    ok_n = sum(1 for _, s, _ in rows if s == "ok")
    lines = [
        "# 工具集体检报告",
        "",
        f"- 时间：{_dt.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
        f"- 环境：{platform.system()} {platform.machine()}，Python {platform.python_version()}",
        f"- 工具箱：`{tools_dir}`",
        f"- 结论：{'全部通过' if problems == 0 else f'发现 {problems} 个问题'}（ok {ok_n} 项）",
        "",
        "| 工具 | 状态 | 说明 |",
        "| --- | --- | --- |",
    ]
    for tool, status, detail in rows:
        lines.append(f"| {tool} | {status} | {detail} |")
    report = "\n".join(lines) + "\n"
    print(report)

    if not args.no_write:
        logs = tools_dir / "logs"
        logs.mkdir(parents=True, exist_ok=True)
        out = logs / f"health-{_dt.date.today().isoformat()}.md"
        out.write_text(report, encoding="utf-8")
        print(f"体检报告已写入：{out}")

    return 0 if problems == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
