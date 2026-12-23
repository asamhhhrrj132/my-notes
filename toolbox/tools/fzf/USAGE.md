# fzf · 终端里的交互式模糊查找器

> 一句话：给任何列表（文件、历史命令、git 分支、进程…）套上一层即时模糊过滤的 TUI（v0.76.0，单二进制）。

- 类别：CLI / 交互式查找
- 收录日期：2026-12-23
- 验证状态：已实测 v0.76.0（linux_amd64，sha256 校验通过；`--filter` 非交互过滤模式验证通过；二进制入箱 `bin/fzf`）
- 上手难度：低

## 适用场景

- 在一堆文件里快速挑一个：`fd -t f | fzf`（输出选中路径）。
- 翻命令历史：启用 shell 集成后 `Ctrl-R` 变成模糊搜索。
- 在选项列表里选一个给脚本用：`ps aux | fzf | awk '{print $2}'`。
- 多选（`-m`）+ 预览（`--preview`）做小型文件浏览器。

## 上手步骤

```bash
export PATH="/data/workspace/bots/2/2026-12-22/tools/bin:$PATH"
fzf --version        # 0.76.0 (96b2a980)
```

1. 最简交互用法（从 stdin 读列表，选中项打印到 stdout）：

```bash
fd -t f | fzf                     # 选一个文件，结果可交给编辑器
printf "duckdb\nuv\nripgrep\nfzf\njq\n" | fzf
```

2. 非交互过滤模式（脚本里用，不占 TTY）：

```bash
printf "apple\nbanana\ncherry\n" | fzf --filter="an"
# -> banana   （无匹配时退出码 1）
```

3. 常用参数：

```bash
fzf --height 40% -m                   # 半屏高度、多选
fzf --preview 'head -20 {}'           # 右侧预览（选中文件的前 20 行）
fzf --query "uv" --exact              # 预填搜索词、精确子串
fzf --bind 'enter:execute(echo {} >> chosen.txt)+abort'
```

4. Shell 集成（交互键：`Ctrl-R` 历史模糊搜、`Ctrl-T` 选文件、`Alt-C` 切目录）：

```bash
# bash
eval "$(fzf --bash)"          # 临时生效
echo 'eval "$(fzf --bash)"' >> ~/.bashrc
# zsh: eval "$(fzf --zsh)"；fish: fzf --fish | source
```

## 实测记录（2026-12-23）

```
$ fzf --version
0.76.0 (96b2a980)

$ printf "duckdb\nuv\nripgrep\nfd\nfzf\njq\n" | fzf --filter="d"
duckdb
fd

$ printf "apple\nbanana\ncherry\n" | fzf --filter="an"
banana
```

## 坑与限制

- 交互模式需要 TTY；脚本/管道里要用 **`--filter`** 非交互模式（不匹配时退出码 1，注意 `set -e` 下要处理）。
- 它本身不产数据：只做过滤，列表来自 stdin 或其他命令（fd / ls / ps / history）。
- 无 `--height` 时占全屏（alt-screen），在某些简易终端/日志里会花屏。
- 不带 shell 集成时没有 Ctrl-R / Ctrl-T 快捷键，要按上面第 4 步加一行。
- 入箱二进制是 linux_amd64 版；其他平台用 GitHub Releases 对应包或系统包管理器。

## 来源

- GitHub：https://github.com/junegunn/fzf
- 本次下载的 release：https://github.com/junegunn/fzf/releases/tag/v0.76.0
- 校验和（sha256）：tarball `7eb7b8db41cd3d996979cc816e79221613aa841ab895943b4156fca44177d4a5`；`bin/fzf` `830645a0ca3a0fe445f3dd2aa9661be1e68e7e213622ba24d41915c52716978b`
