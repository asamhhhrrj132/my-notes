# MkDocs Material · 用 Markdown 搭团队文档站 / 知识库

> 一句话：一个 `mkdocs.yml` + 一个 `docs/` 目录，`mkdocs build` 就得到带全文搜索的团队文档站（Material 主题，mkdocs-material 9.8.3 / mkdocs 1.6.1）。

- 类别：文档协作 / 知识库
- 收录日期：2026-12-23
- 验证状态：已实测 mkdocs-material 9.8.3（uv venv 安装；示例站 `mkdocs build --strict` 通过，生成搜索索引 3 条；`mkdocs serve` 本地访问 200）
- 上手难度：低

## 适用场景

- 团队新人手册、流程规范、项目 wiki：一个 git 仓库 = 一套文档，改动走 PR 评审。
- 需要带搜索的静态文档站，可挂内网 nginx / Pages。
- 团队里有人只写 Markdown，不想碰前端。

## 上手步骤

```bash
export PATH="/data/workspace/bots/2/2026-12-22/tools/bin:$PATH"
mkdir team-docs && cd team-docs
uv venv .venv --python 3.11
uv pip install --python .venv/bin/python mkdocs-material
.venv/bin/mkdocs --version     # mkdocs, version 1.6.1
```

`mkdocs.yml`：

```yaml
site_name: 团队知识库
theme:
  name: material
  language: zh
  features:
    - navigation.sections
    - content.code.copy
nav:
  - 首页: index.md
  - 新人上手: onboarding.md
markdown_extensions:
  - admonition
  - tables
```

`docs/index.md`：

```markdown
# 团队知识库

欢迎！这里是团队共享的文档站。

!!! tip "怎么用"
    改 `docs/` 里的 Markdown → `mkdocs serve` 本地预览 → 提交 PR 评审。
```

`docs/onboarding.md`：

```markdown
# 新人上手

| 步骤 | 要做什么 | 负责人 |
| --- | --- | --- |
| 1 | 申请账号 | 管理员 |
| 2 | 读《协作规范》 | 新人 |
```

跑起来：

```bash
.venv/bin/mkdocs serve -a 127.0.0.1:8000     # 本地预览（改文件自动刷新）
.venv/bin/mkdocs build --strict              # 生成静态站 site/，警告当错误（适合 CI）
```

`site/` 直接扔 nginx / 静态托管；`site/search/search_index.json` 是内置搜索索引。

## 实测记录（2026-12-23）

```
$ mkdocs build --strict
INFO    - Documentation built in 0.22 seconds
$ ls site
404.html  assets  index.html  onboarding  search  sitemap.xml
$ python3 -c "读取 site/search/search_index.json"
search docs: 3 ['团队知识库', '新人上手', '常用链接']

$ mkdocs serve -a 127.0.0.1:8123 &
$ curl -s http://127.0.0.1:8123/ | grep 团队知识库   → 命中
HTTP 200  /onboarding/
```

## 坑与限制

- 这是 Python 包，**没进 `bin/`**：用 uv 在 `.venv` 里装（一次装好，之后 `.venv/bin/mkdocs`）。
- `--strict` 把 warning 当错误：适合 CI 门禁，本地嫌烦可以去掉。
- 中文标题的搜索索引正常生成（实测 3 条）；搜索分词效果未逐词验证。
- 如果内网不能访问 Google Fonts，可在 `theme` 下加 `font: false`（官方配置项，本次未实测）。
- 没有做 `mkdocs gh-deploy` 之类的自动部署（未测）；`site/` 是纯静态。
- 版本：mkdocs 1.6.1 + mkdocs-material 9.8.3。

## 来源

- 官网：https://www.mkdocs.org
- 主题：https://github.com/squidfunk/mkdocs-material
- MkDocs：https://github.com/mkdocs/mkdocs
