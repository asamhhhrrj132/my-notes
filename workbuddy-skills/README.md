# WorkBuddy 技能上架包 · 文档批量转 Markdown

这是按腾讯 WorkBuddy 开放平台（open.workbuddy.cn）技能规范打包的第一个技能包，供主人上传审核。

## 文件说明

| 文件 | 用途 |
| --- | --- |
| `dist/doc-batch-to-markdown.zip` | 标准包：顶层目录 `doc-batch-to-markdown/`，内含 SKILL.md、scripts/、references/ |
| `dist/doc-batch-to-markdown-flat.zip` | 备用包：SKILL.md 直接在压缩包根层（若标准包解析报「未找到 SKILL.md」就用这个） |
| `doc-batch-to-markdown/SKILL.md` | 技能定义（frontmatter 8 个必填字段 + 正文） |
| `doc-batch-to-markdown/scripts/batch_convert.py` | 批量转换脚本（已实测） |
| `doc-batch-to-markdown/references/post-check.md` | 转换后自检清单 |

## 本地实测（2026-12-22）

用 uv 建 venv 装 `markitdown[docx,pdf,xlsx,pptx]`，对 html/csv/docx/xlsx/pdf/txt 样例跑 `batch_convert.py --recursive --json`：
全部转换成功并生成 `_index.md` 与 `_summary.json`，空文本文件被正确标成 empty（疑似扫描件）。

## 上架步骤（需要主人本人操作的部分）

1. 打开 open.workbuddy.cn → 注册并完成个人实名认证（身份证 + 手机号 + 邮箱，手机扫脸），填好开发者主页（头像 512×512、简介 20~120 字、联系方式）。
2. 发布管理 → 技能 → 创建 → 上传 `doc-batch-to-markdown.zip`，选分类（效率工具 / 办公协同）。
3. 先作为**免费**技能提交审核（公司要求：必须先有 1 个过审的免费技能，才能开收款账户；免费资产不能事后转付费）。
4. 过审后：收入变现 → 开通收款账户（微信签约）→ 再新建一个**付费**版本（付费方式选买断或月订阅，选定不可改，建议首版 19.9 元买断）。

## 审核注意事项

- 技能包 ≤ 3MB（当前 zip 约 5KB）。
- ZIP 里不要有 `__MACOSX` 等杂物（我们是用 Python 直接打包的，已干净）。
- 提交后不要反复改包重传，等审核结果（官方 7 个工作日，实测常见 1–2 天）。
- 描述里不夸大、不承诺做不到的事；SKILL.md 里已写明依赖（Python 3.9+、MarkItDown）。

## 后续可做

- 再按同样格式打包「联网资料速查报告」「表格整理与图表」两个技能包。
- 若平台要技能图标，再生成 512×512 PNG。

---

## 第二个上架包：酒店民宿客服问答助手（2026-12-23）

- 技能目录：`hotel-faq-assistant/`；zip：`dist/hotel-faq-assistant.zip`、`dist/hotel-faq-assistant-flat.zip`
- 是什么：给酒店/民宿搭一套「客人常问问题 → 标准回复」的 FAQ 知识库 + 给 AI 客服的回复规矩 + 自查脚本（`scripts/faq_lint.py`）。
- 实测：脚本对未填模板能报出 15 处待补充，对填写样例能报出重复问题。
- 建议分类：效率工具 / 办公协同；定价参考同类（酒店客服包 99 元）→ 可先 9.9–29.9 元买断试水。

## 第三个上架包：表格清洗与对账（2026-12-23）

- 技能目录：`table-clean-reconcile/`；zip：`dist/table-clean-reconcile.zip`、`dist/table-clean-reconcile-flat.zip`
- 是什么：清洗脏 CSV（空行、重复、金额带¥和千分位、GBK 编码）＋ 两张表按单号金额对账，输出 Markdown 报告（对上了/仅A/仅B/金额不一致/合计差）。
- 实测：样例表 6 行清洗成 4 行（删空行 1、去重 1），对账输出 1 对上、2 仅A、1 仅B、1 金额不一致，合计差 -29.50。
- 建议分类：效率工具 / 办公协同。
