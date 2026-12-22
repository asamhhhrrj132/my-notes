---
name: toolbox-health-check
description: 给工具箱做体检。当需要检查已收纳工具是否还在、是否被改动、能否运行，或者在做每日工具淘金收尾时使用。
---

# 工具体检（工具箱健康检查）

对 `/data/workspace/bots/2/2026-12-22/tools` 里的工具箱做一次体检：文档在不在、二进制还在不在、校验和有没有变、能不能跑、markitdown 能否导入，并输出一份报告。

## 何时使用

- 每次工具淘金收尾，确认新收的工具没把旧工具碰坏。
- 用户问「工具还能用吗」「工具箱还好吗」。
- 怀疑工具箱目录被改动、删除或迁移之后。

## 执行步骤

```bash
python3 /data/workspace/bots/2/2026-12-22/skills/toolbox-health-check/scripts/health_check.py
```

- 默认工具箱目录就是 `/data/workspace/bots/2/2026-12-22/tools`，换目录加 `--tools-dir <路径>`。
- 只想看结果不写报告，加 `--no-write`。
- 报告写入 `tools/logs/health-YYYY-MM-DD.md`。

## 判读

- 退出码 0 且「结论：全部通过」→ 直接汇报通过即可。
- 有 FAIL 项：把 FAIL 的工具和说明原样告诉用户；常见原因与处理：
  - `二进制缺失`：从 Gitee 私有仓库 `toolbox/bin/*.gz` 解压，或运行 `tools/sync-to-gitee.sh` 后回滚恢复（`bash toolbox/recover.sh`）。
  - `校验和不一致`：文件被改过或下载不完整；按 USAGE.md 的来源重新下载并核对 `tools/bin/checksums.sha256`。
  - `--version` 失败：权限或动态库问题；先 `chmod +x`，仍不行重新解压。
  - markitdown 显示 INFO：只是当前 Python 没装它，不算故障，按 `tools/markitdown/USAGE.md` 在 venv 里装 extras。

## 校验和从哪来

`tools/bin/checksums.sha256` 是已收纳二进制的校验和清单（二进制本身的 sha256）。新收二进制工具时要把它的 sha256 追加进去。
