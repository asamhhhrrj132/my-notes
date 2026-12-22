# ShellCheck · 给 shell 脚本挑错

> 一句话：静态分析 shell 脚本（v0.12.0），把引号没加、变量未定义、`$()` 写错等问题在运行前就指出来，还附带修改建议。

- 类别：CLI / 脚本质量
- 收录日期：2026-12-23
- 验证状态：已实测 v0.12.0：对含未加引号变量的脚本报出 SC2086 并给出改法；二进制入箱 `bin/shellcheck`
- 上手难度：低

## 适用场景

- 写完 `.sh` 脚本跑一遍，避免 `rm $file` 这类经典坑。
- 检查工具箱里的 `sync-to-gitee.sh`、`recover.sh` 这类脚本。
- 加到 CI 里做脚本检查。

## 上手步骤

```bash
export PATH="/data/workspace/bots/2/2026-12-22/tools/bin:$PATH"
shellcheck --version
shellcheck script.sh
shellcheck -S warning script.sh      # 只报 warning 及以上
shellcheck -f gcc script.sh           # 用 gcc 风格输出，便于 IDE 解析
```

## 实测记录（2026-12-23）

对 `echo $1` 的脚本，退出码 1，输出：

```
In bad.sh line 2:
echo $1
     ^-- SC2086 (info): Double quote to prevent globbing and word splitting.
Did you mean: echo "$1"
```

## 坑与限制

- 默认只认 `#!/bin/bash` 或 `#!/bin/sh` 开头的脚本；没有 shebang 的要 `-s bash` 指定。
- 有些提示是风格类（info），可用 `-S warning` 过滤。
- 不检查运行时逻辑错误，只查静态问题。

## 来源

- 官网：https://www.shellcheck.net
- GitHub：https://github.com/koalaman/shellcheck
- release：https://github.com/koalaman/shellcheck/releases/tag/v0.12.0
- 二进制 sha256：`2e1c33d3178d2638978618a20bdb9d0dc099899d2570d91a6f5cc37224aece46`
