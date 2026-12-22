# DuckDB CLI · 用 SQL 直接查 CSV / JSON / Parquet

> 一句话：单文件的分析型数据库（v2.0.1），不用建库、不用起服务，一条 SQL 就能把 CSV/JSON 文件当成表来查、汇总、关联、导出。

- 类别：CLI / 数据分析（SQL）
- 收录日期：2026-12-23
- 验证状态：已实测 v2.0.1：对 CSV 做 GROUP BY 聚合查询返回正确结果；二进制入箱 `bin/duckdb`（78MB，linux amd64 glibc 版）
- 上手难度：低

## 适用场景

- 把一堆 CSV/Excel 导出的表格快速统计：分组、求和、去重、top N，不用写 Python。
- 把 JSON 日志 / Parquet 当表查：`SELECT * FROM 'events.parquet' LIMIT 10`。
- 多个表格关联：直接把文件名当表名 JOIN。
- 把查询结果导出成 CSV/JSON/Parquet。

## 上手步骤

```bash
export PATH="/data/workspace/bots/2/2026-12-22/tools/bin:$PATH"
duckdb --version      # v2.0.1

duckdb -c "SELECT name, SUM(qty) AS qty FROM 'sales.csv' GROUP BY name ORDER BY qty DESC;"
duckdb -c "SELECT * FROM 'data.json' LIMIT 5;"
duckdb -c ".mode csv" -c ".headers on" -c "SELECT * FROM 'sales.csv'" > out.csv
```

交互式：直接 `duckdb` 进 SQL 提示符（`.help`、`.tables`、`.quit`）。

## 实测记录（2026-12-23）

对 `sales.csv`（apple 3/2，banana 10）执行分组求和：

```
┌─────────┬────────┐
│  name   │  qty   │
├─────────┼────────┤
│ banana  │     10 │
│ apple   │      5 │
└─────────┴────────┘
```

## 坑与限制

- 二进制很大（78MB）；musl 版在本机跑不起来，用的是 glibc 版。
- 用别的工具时读 `*.csv` 要注意引号：表名里带文件名，SQL 里写 `'sales.csv'`。
- 第一次对 Parquet/JSON 需要扩展时 DuckDB 可能联网下载扩展。
- 超大文件才好用；小数据用 jq / mlr 更轻。

## 来源

- 官网：https://duckdb.org
- GitHub：https://github.com/duckdb/duckdb
- release：https://github.com/duckdb/duckdb/releases/tag/v2.0.1（`duckdb-cli-linux-amd64.tar.gz`）
- 二进制 sha256：`47d96c334a04beb3b6b9d6571eb49b97af9f6ab2d4f96d4d8eb9a3f406962117`
