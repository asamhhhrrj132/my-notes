# Ruff · 极快的 Python 代码检查与格式化

> 一句话：Rust 写的 Python linter + formatter，`ruff check --fix` 修问题、`ruff format` 统一风格（v0.17.8，单二进制），一个顶替 flake8 + isort + black。

- 类别：CLI / Python 代码质量
- 收录日期：2026-12-23
- 验证状态：已实测 v0.17.8（官方 sha256 校验通过；`ruff check` 报出 I001/F401 → `--fix` 自动修 → `ruff format` 格式化 → 复检通过；二进制入箱 `bin/ruff`）
- 上手难度：低

## 适用场景

- AI 写完 Python 先跑一遍：`ruff check --fix . && ruff format .`，把未用 import、格式问题一次清掉。
- 给项目当 lint/format 门禁：CI 跑 `ruff check .`、`ruff format --check .`。
- 配合已有的 `pre-commit` 挂到提交前。
- 比 `python -m py_compile` 更进一步：语法 + 风格 + 常见 bug 一起查。

## 上手步骤

```bash
export PATH="/data/workspace/bots/2/2026-12-22/tools/bin:$PATH"
ruff --version                       # ruff 0.17.8

ruff check .                         # 只检查
ruff check --fix .                   # 自动修可修的（F401/I001 等）
ruff format .                        # 格式化（类似 black）
ruff format --check .                # 只检查格式，不改文件
```

配置写在 `pyproject.toml`（或 `ruff.toml`）：

```toml
[tool.ruff]
line-length = 100

[tool.ruff.lint]
select = ["E", "F", "I"]   # 默认只开 E4/E7/E9/F，想查更多要自己开
```

## 最小可运行示例

```bash
cd /tmp && cat > bad.py <<'EOF'
import os

def greet(name):
    msg = "hello " + name
    if name == None:
        print( "nobody" )
    return msg
EOF
ruff check bad.py          # 报 I001 + F401
ruff check --fix bad.py    # 自动修
ruff format bad.py         # 格式化
ruff check bad.py          # All checks passed!
```

## 实测记录（2026-12-23）

```
$ ruff check bad.py
I001 [*] Import block is un-sorted or un-formatted
F401 [*] `os` imported but unused
Found 2 errors.
[*] 2 fixable with `--fix`.

$ ruff check --fix bad.py
Found 1 error (1 fixed, 0 remaining).

$ ruff format bad.py
1 file reformatted

$ ruff check bad.py
All checks passed!
```

格式化后 `if name == None:` 保留原样、`print( "nobody" )` 变成 `print("nobody")`。

## 坑与限制

- 默认规则集偏小（E4 / E7 / E9 / F 一类）；更全的规则要在 `[tool.ruff.lint] select` 里开。
- 只做静态检查，不做类型检查（那是 mypy/pyright 的活），也不跑测试。
- `ruff check --fix` 只修「可自动修」的项，修不了的原样报告。
- 入箱二进制是 linux x86_64 版（24.6MB）；其他平台可用 `uv tool install ruff` 或 GitHub Releases。
- 许可：MIT。

## 来源

- GitHub：https://github.com/astral-sh/ruff
- 文档：https://docs.astral.sh/ruff/
- release：https://github.com/astral-sh/ruff/releases/tag/0.17.8
- 下载包 `ruff-x86_64-unknown-linux-gnu.tar.gz` sha256：`eb8f0373b712c82e328f85665d1db98ca3442c7e3a7bf6ba64bc9cbaaf94d5d5`（与官方 `.sha256` 一致）
- 入箱 `bin/ruff` sha256：`fb2f2e382a5a9d4fa90bd76e9f7170a035f36a7ca69e2c63c6f1b137196d423b`
