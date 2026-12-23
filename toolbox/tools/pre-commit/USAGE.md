# pre-commit · 全队共用一套提交前检查

> 一句话：把 lint / 格式化 / 语法检查写进仓库里的 `.pre-commit-config.yaml`，全队一装，每次 `git commit` 前自动跑同一套门禁（v4.7.0）。

- 类别：团队代码质量门禁
- 收录日期：2026-12-23
- 验证状态：已实测 v4.7.0（uv venv 安装；示例仓库 3 个 hook 自动修完 sample.txt 并报错，第二次运行全部通过；`pre-commit install` 写入 .git/hooks）
- 上手难度：低

## 适用场景

- 团队统一格式：一个 `.pre-commit-config.yaml` 提交进仓库，所有人共享同一套检查。
- 提交前挡住尾随空格、缺结尾换行、坏 YAML 这类低级问题。
- CI 里跑 `pre-commit run --all-files` 当兜底门禁。

## 上手步骤

```bash
export PATH="/data/workspace/bots/2/2026-12-22/tools/bin:$PATH"
source /data/workspace/bots/2/2026-12-22/tools/git-config/env.sh    # 需要 git 在 PATH
uv venv .venv --python 3.11
uv pip install --python .venv/bin/python pre-commit
.venv/bin/pre-commit --version      # pre-commit 4.7.0
```

在 git 仓库根目录放 `.pre-commit-config.yaml`：

```yaml
repos:
  - repo: https://github.com/pre-commit/pre-commit-hooks
    rev: v5.0.0
    hooks:
      - id: trailing-whitespace
      - id: end-of-file-fixer
      - id: check-yaml
```

```bash
.venv/bin/pre-commit install          # 写进 .git/hooks/pre-commit，之后 git commit 自动跑
.venv/bin/pre-commit run --all-files  # 立刻对全仓库跑一遍
.venv/bin/pre-commit autoupdate       # 升级 hook 的 rev
```

## 实测记录（2026-12-23）

```
$ pre-commit run --all-files   # 第一次：sample.txt 里带尾随空格且无结尾换行
trim trailing whitespace.................................................Failed
- files were modified by this hook
Fixing sample.txt
fix end of files.........................................................Failed
- files were modified by this hook
Fixing sample.txt
check yaml...............................................................Passed

$ pre-commit run --all-files   # 第二次
trim trailing whitespace.................................................Passed
fix end of files.........................................................Passed
check yaml...............................................................Passed

$ pre-commit install
pre-commit installed at .git/hooks/pre-commit
```

## 坑与限制

- 第一次跑会从 GitHub clone hook 仓库（要联网）；之后有缓存。
- 需要 git 在 PATH（本机 git 在 `tools/git`，先 source `git-config/env.sh`）。
- hook 自动改了文件后本次会返回失败：把改好的文件重新 `git add` 再 commit 即可。
- 这是 Python 工具，**没进 `bin/`**：用 uv 在 `.venv` 里装。
- 如果用 `git commit --no-verify` 可以绕过 hook，门禁靠 CI 兜底。

## 来源

- 官网：https://pre-commit.com
- GitHub：https://github.com/pre-commit/pre-commit
- hooks 仓库：https://github.com/pre-commit/pre-commit-hooks（实测 rev v5.0.0）
- PyPI：https://pypi.org/project/pre-commit/
