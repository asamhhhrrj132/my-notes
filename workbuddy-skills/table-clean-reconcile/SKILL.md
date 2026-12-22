---
name: "table-clean-reconcile"
display_name: "表格清洗与对账"
display_name_en: "Spreadsheet Clean & Reconcile"
description: "把杂乱的 CSV / Excel 导出表格清洗规范，并把两份表（如订单流水和银行流水）按单号与金额核对，输出差异清单和汇总。当用户说帮我对账、清洗表格、两张表找差异、核对收支时使用。"
description_zh: "清洗脏表格（去空行、统一表头、金额转数字、日期对齐、去重）后，按关键字段把两张表逐行核对，输出「对上了 / 只有 A 有 / 只有 B 有 / 金额不一致」四类清单和汇总报告。"
description_en: "Clean messy spreadsheets (blank rows, headers, currency amounts, dates, duplicates), then reconcile two tables by key to list matched rows, missing rows on either side, and amount mismatches."
examples_zh: ["帮我核对订单流水和银行流水", "这张表格式太乱，先帮我清洗一下", "两张表按订单号找差异"]
examples_en: ["Reconcile my order log with the bank statement", "Clean up this messy spreadsheet", "Find differences between two sheets by order ID"]
version: "1.0.0"
author: "宁子 · 工具收纳师"
---

# 表格清洗与对账

清洗导出表格里的脏数据，再把两张表按「单号 + 金额」逐行核对，生成一份能直接给老板看的对账报告。

## 适用场景

- 订单流水 vs 收款流水、报销单 vs 发票清单、发货单 vs 客户订单，想找差异。
- 从系统导出的 CSV 有脏数据：空行、重复行、金额带「¥」和千分位、日期格式乱、表头有空格。
- 做月度对账前，先把两边数据整理干净。

## 前置条件

- 只用 Python 3 标准库（CSV 清洗与对账不需要装任何东西）。
- 如果是 `.xlsx`，先用表格软件另存为 `.csv`，或直接让 AI 把 Excel 读出来写成 CSV 再用本脚本。

## 执行步骤

1. **确认两张表**：问清哪个是「A 表」、哪个是「B 表」；哪一列是单号（关键字段）、哪一列是金额。
2. **清洗**（可选但推荐，先各跑一遍）：

```bash
python scripts/clean_reconcile.py clean 流水.csv --out 流水_clean.csv
```

   报告会列出：识别出的表头、删掉的空行数、去重条数、金额清洗条数、日期问题。
3. **对账**：

```bash
python scripts/clean_reconcile.py reconcile A.csv B.csv --key 订单号 --amount 金额 --out 对账报告.md
```

   常用参数：`--key` 单号列名（两边同名时）；不同名用 `--key-a 订单号 --key-b 单号`。金额同理：`--amount`，或 `--amount-a` / `--amount-b`。坑与处理见 `@references/common-pitfalls.md`。
4. **读报告并汇报**：给出汇总（A 表条数、B 表条数、对上了多少、单边多少、金额差多少）、差异最多的几条、金额合计差。
5. **交付**：`对账报告.md` + 清洗后的 CSV 交用户。

## 输出格式

对账报告包含：

- 汇总：A 表条数、B 表条数、对上、仅 A、仅 B、金额不一致
- 仅 A 有的单号清单（前 50 条）
- 仅 B 有的单号清单（前 50 条）
- 金额不一致清单（单号、A 金额、B 金额、差额）
- 金额合计：A 合计、B 合计、差额

## 异常处理

- 列名没找到：把表头列出来给用户确认，不要瞎猜。
- 金额不是数字：跳过并在报告里单列「无法解析金额」的行。
- 单号重复：保留全部重复行并在报告里提示「XXX 出现 N 次」。
- 用户文件是 GBK 编码：脚本会自动尝试 UTF-8 和 GBK 两种编码。

## 边界

- 只做本地计算与报告，不连接银行、不登录任何系统。
- 涉及税务/法律口径的判断只在报告里列出数字，不下结论。
