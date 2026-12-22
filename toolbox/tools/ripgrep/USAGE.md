# ripgrep (rg) · 超快递归代码搜索

> 一句话：命令行搜索工具里的标杆（v16.0.0），一个静态二进制代替 grep，默认尊重 .gitignore、自动跳过二进制文件、速度按数量级领先。

- 类别：CLI / 搜索
- 收录日期：2026-12-22
- 验证状态：已实测（Linux x86_64 musl 静态版 v16.0.0，sha256 校验通过；二进制已入箱 `bin/rg`）
- 上手难度：低

## 适用场景

- 在代码库里找函数/字符串/正则：`rg "TODO"`。
- 按文件类型/glob 过滤：只搜 Python、只搜 yaml。
- 批量定位配置文件、查某个 key 出现在哪。
- 给 Agent 做代码检索：输出行号、彩色高亮、默认尊重 `.gitignore`。

## 上手步骤

1. 本机已收纳的二进制：

```bash
export PATH="/data/workspace/bots/2/2026-12-22/tools/bin:$PATH"
rg --version      # ripgrep 16.0.0
```

2. 其他机器：`apt install ripgrep` / `brew install ripgrep`，或从 GitHub Releases 下对应包（musl 版是静态链接，无依赖）。

3. 常用姿势：

```bash
rg "pattern"                # 递归搜当前目录
rg -i "error"               # 忽略大小写
rg -t py "import"           # 只搜 Python 文件
rg -g "*.yaml" "key"        # glob 过滤
rg -n -C 3 "def main"       # 行号 + 前后 3 行
rg -l "TODO"                # 只列文件名
rg -F "a.b(c)"              # 按字面量搜（不当正则）
rg --hidden "secret"        # 连隐藏文件一起搜
rg -u "node_modules"        # 连 .gitignore 里的也搜（-u 不忽略）
```

## 实测记录（2026-12-22）

```
$ rg --version
ripgrep 16.0.0 (rev 669cb4c755)

$ rg -n "uv works" demo.py
6:cowsay.cow("uv works")
```

## 坑与限制

- 默认**不搜**隐藏文件（`.env` 等）和 `.gitignore` 命中的目录（node_modules、dist…）：要加 `--hidden` 或 `-u`。
- 默认不跟随符号链接（`-L` 可开），默认跳过二进制文件（`-a` 可强制当文本搜）。
- 单二进制是 linux x86_64 musl 版；其他平台去 GitHub Releases 取对应包。
- 正则语法默认 Rust regex（不支持回溯），需要 lookahead 等语法加 `-P` 启用 PCRE2（本二进制已带 pcre2 feature）。

## 来源

- GitHub：https://github.com/BurntSushi/ripgrep
- 本次下载的 release：https://github.com/BurntSushi/ripgrep/releases/tag/16.0.0
- 校验和（sha256）：`54268ab4643c00a290a29b0086066d64b3f56236dd805ec64629a86f9bd29fd0`（ripgrep-16.0.0-x86_64-unknown-linux-musl.tar.gz）
