# ast-grep · 按语法树结构搜索和重写代码

> 一句话：用「代码结构模式」（如 `console.log($$$ARGS)`）而不是正则来搜索、替换、写规则，不会误伤字符串和注释（v0.51.4，单二进制）。

- 类别：CLI / 代码结构搜索与重写
- 收录日期：2026-12-23
- 验证状态：已实测 v0.51.4：JS 的 `console.log($$$ARGS)` 搜索 + 改写、YAML 规则 `no-var` 扫描 + 自动修复均通过；二进制入箱 `bin/ast-grep`
- 上手难度：中

## 适用场景

- 大范围重构：所有 `console.log(...)` → `logger.info(...)`，只匹配代码结构、不碰字符串里的同名文本。
- 自定义 lint 规则：写一个 `rule.yml`，`ast-grep scan --rule rule.yml .` 检查，`-U` 自动修。
- 比 ripgrep 多一层：ripgrep 找「文本」，ast-grep 找「语法结构」（`$X` 匹配单个节点、`$$$ARGS` 匹配任意多个）。
- 支持 JS/TS、Python、Go、Rust、Java、C/C++ 等（靠 tree-sitter 语法）。

## 上手步骤

```bash
export PATH="/data/workspace/bots/2/2026-12-22/tools/bin:$PATH"
ast-grep --version                 # ast-grep 0.51.4

# 1) 结构搜索
ast-grep run -p 'console.log($$$ARGS)' --lang js app.js

# 2) 改写：先看 diff（不加 -U 不改文件），确认后再 -U 落盘
ast-grep run -p 'console.log($$$ARGS)' -r 'logger.info($$$ARGS)' --lang js app.js
ast-grep run -p 'console.log($$$ARGS)' -r 'logger.info($$$ARGS)' --lang js -U app.js
```

规则文件（`rule.yml`）：

```yaml
id: no-var
language: js
rule:
  pattern: var $NAME = $VAL
fix: let $NAME = $VAL
message: use let instead of var
severity: warning
```

```bash
ast-grep scan --rule rule.yml old.js          # 只报告
ast-grep scan --rule rule.yml -U old.js       # 应用 fix（-U = --update-all）
```

## 最小可运行示例

```bash
printf 'var count = 0;\nconsole.log(count);\n' > /tmp/old.js
ast-grep run -p 'console.log($$$ARGS)' --lang js /tmp/old.js
# -> /tmp/old.js:2:  console.log(count);
```

## 实测记录（2026-12-23）

```
$ ast-grep run -p 'console.log($$$ARGS)' --lang js app.js
app.js:2:  console.log("loading user", id);
app.js:4:    console.log("missing id");

$ ast-grep run -p 'console.log($$$ARGS)' -r 'logger.info($$$ARGS)' --lang js -U app.js
Applied 2 changes
# app.js 两处 console.log 都变成 logger.info

$ ast-grep scan --rule rule.yml old.js
warning[no-var]: use let instead of var
  var count = 0;  →  let count = 0
$ ast-grep scan --rule rule.yml --update-all old.js
Applied 1 changes
```

## 坑与限制

- `sg` 这个旧命令名已弃用：官方 zip 里的 `sg` 会打 `WARNING: sg is deprecated. Use ast-grep instead.` 且本机直接报 `No such file or directory`；**统一用 `ast-grep` 命令**（只把 `ast-grep` 放进 `bin/`）。
- 只给文件路径时能自动识别语言；从 stdin 读要显式 `--lang`。
- `fix` 只替换匹配到的那段节点，标点要写进 pattern。实测 `var $NAME = $VAL` 修完会丢掉行尾 `;`，要保留就把 `;` 写进 pattern/fix（例如 `var $NAME = $VAL;`）。
- `-U`（`--update-all`）会直接改文件，先不带 `-U` 看 diff 再执行。
- 二进制 58MB（内含运行时），linux x86_64 版；其他平台用 npm `@ast-grep/cli` 或 Releases。
- 许可：MIT。

## 来源

- GitHub：https://github.com/ast-grep/ast-grep
- 文档：https://ast-grep.github.io/
- release：https://github.com/ast-grep/ast-grep/releases/tag/0.51.4
- 下载包 `app-x86_64-unknown-linux-gnu.zip` sha256：`d45e3e09868fe7feda84a8d3ea507529c651b5a251e4a39b628a4030180b02e1`（官方 release 未提供 checksum 文件，此处为本机下载包哈希）
- 入箱 `bin/ast-grep` sha256：`5ceda19837666c23f196d802402e17d13ce5b1bc9af3a9fb0d6e5cb8f96568b4`
