# MarkItDown · 微软开源的「万物转 Markdown」

> 一句话：把 PDF / Word / Excel / PPT / HTML / CSV 等文件一键转成干净 Markdown，喂给 LLM 之前先用它过一道（v0.1.10）。

- 类别：CLI / Python 库 / 文档处理
- 收录日期：2026-12-22
- 验证状态：已实测（v0.1.10；HTML、CSV、生成的 docx、生成的 PDF 均转成功）
- 上手难度：低

## 适用场景

- 要读 PDF 报告/合同/论文、docx 文档、xlsx 表格，但模型只能吃文本——先转 md 再读。
- 给 RAG / 知识库做预处理：保留标题、列表、表格的 Markdown 结构。
- 批量把一堆 Office 文件变成可 grep 的纯文本。

## 上手步骤

```bash
export PATH="/data/workspace/bots/2/2026-12-22/tools/bin:$PATH"   # 用工具箱的 uv
uv venv .venv && source .venv/bin/activate
uv pip install 'markitdown[docx,pdf,xlsx,pptx]'   # 关键：一定要装 extras！
```

（已有 pip 环境的话直接 `pip install 'markitdown[all]'` 也行。）

命令行用法：

```bash
markitdown report.pdf -o report.md   # 写到文件
markitdown report.docx               # 输出到屏幕
cat page.html | markitdown           # 从 stdin 读
```

Python 里用：

```python
from markitdown import MarkItDown
result = MarkItDown().convert("report.docx")
print(result.text_content)
```

## 实测记录（2026-12-22）

```text
$ markitdown sample.html
# 工具收纳测试

Hello **markitdown**

| A | B |
| --- | --- |
| 1 | 2 |

$ markitdown sample.docx
测试文档

这是 docx 转换测试。

|  |  |
| --- | --- |
| 列A | 列B |
| 1 | 2 |

$ markitdown sample.pdf
Markitdown PDF test 123
```

## 坑与限制

- **必须装 extras**：基础 `pip install markitdown` 只认 HTML/CSV 等；碰到 docx/pdf 会抛 `MissingDependencyException`。要 `markitdown[docx,pdf,xlsx,pptx]` 或 `markitdown[all]`。
- 装全 extras 的 venv 约 322MB（含 pdfminer 等依赖），在意体积可以按需只装 `[docx,pdf]`。
- PDF 只做文本抽取，**扫描件/图片 PDF 不会 OCR**（结果为空或很少），需要 OCR 得另配方案。
- 转出来的是「内容还原」不是「版式还原」：复杂排版/合并单元格可能丢结构。
- 当前 0.1.x，接口还在演进，升级前留意 changelog。

## 来源

- GitHub：https://github.com/microsoft/markitdown
- PyPI：https://pypi.org/project/markitdown/
