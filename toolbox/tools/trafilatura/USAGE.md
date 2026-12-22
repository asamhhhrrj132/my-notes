# trafilatura · 网页正文提取（去导航、去广告）

> 一句话：给一个网页 HTML，它把正文、标题、日期干净地抽出来（Python 库 + 命令行，v2.4.0），适合喂给 AI 或做知识库。

- 类别：Python 库 / 网页正文抽取
- 收录日期：2026-12-23
- 验证状态：已实测 v2.4.0（uv 装进临时 venv，对本地样例 HTML 成功提取正文，自动去掉 nav/footer）
- 上手难度：低

## 适用场景

- 把网页变成干净文本：`trafilatura -u https://example.com/article`。
- 拿到 HTML 但只想要正文，不要导航栏、页脚、广告。
- 配合 research-brief：先 `web_fetch` 拿到页面，再用 trafilatura 抽正文。

## 上手步骤

```bash
export PATH="/data/workspace/bots/2/2026-12-23/tools/bin:$PATH"   # 用工具箱的 uv
uv venv .venv && source .venv/bin/activate
uv pip install trafilatura
```

命令行：

```bash
trafilatura -u https://example.com/article          # 输出正文文本
trafilatura -u URL --markdown                       # 输出 Markdown
trafilatura -u URL --json --with-metadata           # 带标题/日期等元数据
```

Python 里：

```python
import trafilatura
text = trafilatura.extract(html, include_tables=True)
```

## 实测记录（2026-12-23）

样例 HTML 含 `<nav>` / `<article>` / `<footer>`，提取结果保留了标题与两段正文，自动丢掉了页脚「版权所有」：

```
API 工具推荐
这是一篇关于命令行 API 工具的文章。Hurl 可以把 HTTP 请求写成纯文本文件，并附带断言。
xh 是一个更顺手的 HTTP 客户端，语法简短。
```

## 坑与限制

- 依赖较多（首次安装要下载 urllib3/lxml 等）。
- 提取质量取决于网页结构：纯 JS 渲染的页面要先拿到渲染后的 HTML（Playwright 之类）。
- 部分站点有反爬，抓不到 HTML 本身时它也无能为力。
- 本机没有固定 venv，按上面命令现装即可。

## 来源

- 官网：https://trafilatura.readthedocs.io
- GitHub：https://github.com/adbar/trafilatura
- PyPI：https://pypi.org/project/trafilatura/
