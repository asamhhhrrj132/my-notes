# Miller (mlr) · CSV / JSON / TSV 的瑞士军刀

> 一句话：轻量的命令行表格处理工具（v6.25.0），支持 CSV、TSV、JSON、JSONL 互转，一条命令做统计、过滤、连接，比 awk 好写。

- 类别：CLI / 表格数据处理
- 收录日期：2026-12-23
- 验证状态：已实测 v6.25.0（对 CSV 做 stats1 求和返回 15），二进制入箱 `bin/mlr`
- 上手难度：低

## 适用场景

- 快速统计：`mlr --csv stats1 -a sum,mean -f qty sales.csv`。
- 过滤行：`mlr --csv filter '$qty > 5' sales.csv` 或 `--icsv --ojson` 转 JSON。
- 格式转换：CSV ↔ JSON ↔ TSV ↔ Markdown 表格。

## 上手步骤

```bash
export PATH="/data/workspace/bots/2/2026-12-22/tools/bin:$PATH"
mlr --version
mlr --csv stats1 -a sum,mean -f qty sales.csv
mlr --icsv --ojson cat sales.csv          # CSV 转 JSON
mlr --c2p --barred cat sales.csv           # 漂亮的 ASCII 表格
mlr --csv filter '$qty > 5' sales.csv
```

## 坑与限制

- 默认输出分隔是 `=`（key=value 形式），要 CSV 要加 `--csv`（或 `--ocsv`）。
- 字段名有空格/特殊字符时用 `'${col name}'` 引用。
- 大文件处理比 DuckDB 慢，但启动快、语法轻。
- 二进制是 linux amd64 版；其他平台去 Releases 取。

## 来源

- 官网：https://miller.readthedocs.io
- GitHub：https://github.com/johnkerl/miller
- release：https://github.com/johnkerl/miller/releases/tag/v6.25.0
- 二进制 sha256：`75a8c12c035d869ee0450e0e5571eabe5a41392144fd24beb977c4f9f24a91e0`
