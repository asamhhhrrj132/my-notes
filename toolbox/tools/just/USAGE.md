# just · 把常用命令写成 justfile 的「配方」

> 一句话：项目里放一个 `justfile`，`just 配方名` 就跑；参数、默认值、依赖、变量、带注释的配方列表都支持（v1.60.0，单二进制）。

- 类别：CLI / 任务运行（命令配方）
- 收录日期：2026-12-23
- 验证状态：已实测 v1.60.0（官方 SHA256SUMS 校验通过；`--list` / 带参 / 默认参数 / 依赖配方 / `--dry-run` 全通过；二进制入箱 `bin/just`）
- 上手难度：低

## 适用场景

- 把项目里反复敲的长命令写成 justfile：`build` / `test` / `deploy`。
- 给 AI 助手的操作留成「可复述的配方」：一句 `just test` 替掉一长串 shell。
- 替代 Makefile：语法更简单，不用 tab 缩进（但也不做 make 那种文件依赖图）。
- 当个人小命令手册：`just --list` 一眼看全。

## 上手步骤

```bash
export PATH="/data/workspace/bots/2/2026-12-22/tools/bin:$PATH"
just --version                       # just 1.60.0
just --list                          # 列出当前目录 justfile 的所有配方（带注释）
just hello 宁子                      # 带参数
just build                           # 用默认参数
just --dry-run release               # 只打印要跑的命令
```

`justfile` 示例：

```make
# 列出所有配方
default:
    @just --list

# 打个招呼：just hello 名字
hello name="world":
    echo "hello {{name}}"

ver := "1.0.0"

# 模拟构建步骤
build target="linux":
    @echo "building {{ver}} for {{target}}"

# 依赖另一个配方
release: build
    @echo "released {{ver}}"
```

## 最小可运行示例

```bash
printf 'hello name="world":\n\techo "hello {{name}}"\n' > /tmp/justfile
just --justfile /tmp/justfile hello 宁子
# -> hello 宁子
```

（在本会话没有 `justfile` 的目录里就用 `--justfile`；有 justfile 的目录直接 `just hello`。）

## 实测记录（2026-12-23）

```
$ just --list
Available recipes:
    build target="linux" # 模拟构建步骤
    default              # 列出所有配方
    hello name="world"   # 打个招呼：just hello 名字
    release              # 依赖另一个配方

$ just hello 宁子
hello 宁子
$ just build
building 1.0.0 for linux
$ just build mac
building 1.0.0 for mac
$ just release
building 1.0.0 for linux
released 1.0.0
$ just --summary
build default hello release
```

## 坑与限制

- 不做文件依赖/增量构建（不是 make 的完整替代）；要按修改时间重跑，用 shell 里自己判断。
- 每行配方默认在独立 shell 里执行，`cd` 不会带到下一行；要连着跑就写在同一行或用 `set shell := ["bash", "-uc"]`。
- 配方名前有 `#` 注释就会出现在 `just --list` 里，写注释顺手。
- 默认在「当前目录或上级目录」找 `justfile`；在别的目录跑用 `--justfile path` 或 `just -f`。
- 入箱二进制是 linux x86_64 musl 静态版（7MB）；其他平台去 Releases 下对应包。
- 许可：CC0-1.0。

## 来源

- GitHub：https://github.com/casey/just
- 文档：https://just.systems/man/en/
- release：https://github.com/casey/just/releases/tag/1.60.0
- 下载包 `just-1.60.0-x86_64-unknown-linux-musl.tar.gz` sha256：`c8f0c3c43a4ad4061857a491dce23427f2828f24cff2ebb6dd8d8024ba79a131`（与官方 `SHA256SUMS` 一致）
- 入箱 `bin/just` sha256：`ac08ccfbe85ec5098c9b0c2e303755993ceae1e869430728a4ac78c1170f32da`
