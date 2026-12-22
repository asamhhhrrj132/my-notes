# uv · 一站式 Python 包与项目管理器

> 一句话：Rust 写的单文件 Python 工具（v0.14.0），一个二进制顶替 pip + venv + pyenv + pipx，装包和建环境都是毫秒级。

- 类别：CLI / Python 开发
- 收录日期：2026-12-22
- 验证状态：已实测（Linux x86_64，v0.14.0，sha256 校验通过；二进制已入箱 `bin/uv`）
- 上手难度：低

## 适用场景

- 给单个 Python 脚本声明依赖，`uv run script.py` 自动建环境并运行（不用先手动 pip install）。
- 快速建虚拟环境：`uv venv` + `uv pip install`。
- 把 PyPI 上的命令行工具当独立命令装/跑：`uv tool install` / `uvx`。
- 管理多个 Python 版本：`uv python install 3.12`。
- 替代 `pip install` 做一次性临时环境（比如试一个新库）。

## 上手步骤

1. 本机已收纳的二进制（Linux x86_64，v0.14.0）：

```bash
export PATH="/data/workspace/bots/2/2026-12-22/tools/bin:$PATH"
uv --version        # uv 0.14.0 (x86_64-unknown-linux-gnu)
```

2. 其他机器/平台官方安装：

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
# 或 pipx install uv，或从 GitHub Releases 下载单文件
```

3. 内联依赖脚本（PEP 723）——把依赖写在脚本头部：

```python
# /// script
# requires-python = ">=3.9"
# dependencies = ["cowsay"]
# ///
import cowsay
cowsay.cow("uv works")
```

```bash
uv run demo.py
# 首次自动装 cowsay 进缓存环境，然后直接跑
```

4. 建虚拟环境并装包（本项目实测 markitdown 时的用法）：

```bash
uv venv .venv --python 3.11
source .venv/bin/activate
uv pip install 'markitdown[docx,pdf,xlsx,pptx]'
```

5. 跑一次性工具或安装 CLI：

```bash
uvx cowsay hi                      # 临时跑一个包提供的命令
uv tool install 'markitdown[all]'  # 全局装成独立命令
uv python install 3.12             # 装一个指定版本 Python
```

## 实测记录（2026-12-22）

```
$ uv --version
uv 0.14.0 (x86_64-unknown-linux-gnu)

$ uv run demo.py   # 上面那段 PEP 723 脚本
Installed 1 package in 1ms
  ________
| uv works |
  ========
        \
         \  ^__^
            (oo)\_______
            (__)\       )\/\
                ||----w |
                ||     ||
```

## 坑与限制

- `uv pip` 不是 pip 的完全替身：默认要把包装进虚拟环境（或项目 `.venv`），系统级要显式加 `--system`。
- uv 建的 venv 里默认没有 pip 模块，`python -m pip` 可能报错——用 `uv pip` 即可。
- `uv run` 会在当前目录找/建 `.venv`，首次装依赖要联网（缓存默认在 `~/.cache/uv`）。
- 内网/镜像源场景需配置 `UV_INDEX_URL` 或 `--index-url`。
- GitHub 下载的二进制是 linux x86_64 版本；macOS/Windows 用官方安装脚本或对应 release 包。

## 来源

- GitHub：https://github.com/astral-sh/uv
- 本次下载的 release：https://github.com/astral-sh/uv/releases/tag/0.14.0
- 校验和（sha256）：`5ef099434875a9c9178db4c6d058b829f9b0619aaf9258ee38dec848acc216b9`（uv-x86_64-unknown-linux-gnu.tar.gz）
