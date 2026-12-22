---
name: "doc-batch-to-markdown"
display_name: "文档批量转 Markdown"
display_name_en: "Docs to Markdown Batch Converter"
description: "把一批 PDF、Word、Excel、PPT、HTML 文档批量转换成干净的 Markdown 文本并生成索引清单。当用户说把这些文档转成 Markdown、批量转换 PDF 为 md、把文件整理成文本喂给 AI、给知识库做预处理时使用。"
description_zh: "把文件夹里的一批 PDF、Word、Excel、PPT、HTML 文档批量转成 Markdown，并生成一份索引清单，还会标出扫描件这类提取不出文字的文档。"
description_en: "Batch convert PDF, Word, Excel, PPT and HTML files into clean Markdown with an index, and flag scanned files that yield no text."
examples_zh: ["把 D:\\合同 里所有 PDF 批量转成 Markdown", "帮我把这批 Word 和 Excel 转成 md，整理成知识库", "这个 PDF 扫描件转出来是空的，帮我检查一下"]
examples_en: ["Convert all PDFs in this folder to Markdown", "Turn these Word and Excel files into Markdown for my knowledge base", "This scanned PDF gave empty output, please check"]
version: "1.0.0"
author: "宁子 · 工具收纳师"
---

# 文档批量转 Markdown

把文件夹里的 PDF / Word / Excel / PPT / HTML / CSV 等文档，批量转换成干净的 Markdown 文本，并生成一份 `_index.md` 索引，方便喂给 AI、做知识库或全文检索。

## 适用场景

- 用户有一堆 PDF / Word / Excel / PPT / HTML，想统一转成 Markdown。
- 用户要把文档整理成知识库、RAG 语料，或想让 AI 读完这些文档。
- 用户发现某个 PDF 转出来是空的，需要判断是不是扫描件。

## 前置条件

- 本机有 Python 3.9+。
- 已安装 MarkItDown（微软开源，命令行 `markitdown` 或 Python 包 `markitdown`）。
- 没有安装时执行（二选一）：
  - 有 uv：`uv venv .venv && source .venv/bin/activate && uv pip install "markitdown[docx,pdf,xlsx,pptx]"`
  - 有 pip：`pip install "markitdown[docx,pdf,xlsx,pptx]"`
  - Windows 无 uv 时用 `python -m pip install "markitdown[docx,pdf,xlsx,pptx]"`。
- 提示：只装 `markitdown` 不带 extras 时，碰到 docx/pdf 会报 MissingDependencyException。

## 执行步骤

1. 确认输入目录（用户给的文件夹或文件列表）和输出目录。输出目录默认是输入目录同级的 `<输入目录名>_md/`；用户指定了就按用户的。
2. 运行批量转换脚本（脚本与本技能同目录）：

```bash
python scripts/batch_convert.py "<输入目录>" --out "<输出目录>"
```

常用参数：

- `--recursive`：递归子文件夹。
- `--dry-run`：只列出将转换的文件，不实际转换。
- `--json`：额外输出一份 `_summary.json` 机器可读报告。

3. 读一遍生成的 `_index.md`，检查是否有失败或提取为空的文件（多为扫描件 PDF）。
4. 向用户汇报：转换成功数、失败数、空文本（疑似扫描件）清单、输出目录位置。
5. 遇到失败项，如实告知原因，不要伪造成功。

## 转换后自检

按 `@references/post-check.md` 里的清单逐项检查后再交付。

## 输出格式

- 每个源文件对应一个同名 `.md` 文件，放在输出目录（保持原相对目录结构）。
- `_index.md`：表格列出文件名、类型、字符数、状态（ok / empty / failed）。
- 可选 `_summary.json`：同上内容的 JSON 版本。

## 异常处理

- 缺 markitdown：提示按「前置条件」安装后重试。
- 单个文件转换失败：在索引里记 failed 和原因，继续处理其他文件。
- 转换结果为空或很短（< 20 字符）：标记 empty，并提醒「可能是扫描件/图片 PDF，需要先 OCR」。
- 输入目录不存在或没有支持的文档：直接告知用户，不生成空输出。
