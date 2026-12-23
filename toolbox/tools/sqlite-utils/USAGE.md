# sqlite-utils · 命令行把 CSV / JSON 变成可查询的 SQLite

> 一句话：一条 `sqlite-utils insert` 把 CSV/JSON 灌进 SQLite（自动建表），用 SQL 查、开全文检索（FTS），还能当 Python 库用（v4.4，Apache-2.0）。

- 类别：CLI / 数据（SQLite）
- 收录日期：2026-12-23
- 验证状态：已实测 v4.4：CSV 入库 → SQL 查询 → 全文检索 → JSON 追加 全跑通（`uv tool install sqlite-utils`，不入 `bin/`）
- 上手难度：低

## 适用场景

- 临时把一份 CSV 变成 SQLite：自动建表、自动推类型，然后 SQL 聚合/筛选。
- AI 助手存小数据集：抓下来的 JSON 直接入库、查、搜索。
- 给表格做全文检索：`enable-fts` + `search`，不用自己写 FTS5。
- Python 里 `from sqlite_utils import Database` 当库用（建表/插入/upsert/转换）。
- 和已有 `duckdb` 分工：duckdb 适合直接查 CSV/Parquet 做分析；sqlite-utils 适合把数据「落成一个小库」长期查。

## 安装

```bash
export PATH="/data/workspace/bots/2/2026-12-22/tools/bin:$PATH"   # 用箱里的 uv
uv tool install sqlite-utils
export PATH="$HOME/.local/bin:$PATH"        # 可执行文件装在这
sqlite-utils --version                        # sqlite-utils, version 4.4
```

也可用临时方式：`uvx sqlite-utils --version`。

## 最小可运行示例（一行调用）

```bash
printf 'name,stars\nruff,52154\nrestic,38117\n' > tools.csv
sqlite-utils insert tools.db tools tools.csv --csv
sqlite-utils tools.db "select name, stars from tools where stars > 40000"
# -> [{"name": "ruff", "stars": 52154}]
```

## 常用命令

```bash
sqlite-utils rows tools.db tools --limit 2          # JSON 输出前 2 行
sqlite-utils schema tools.db tools                  # 看建表语句
sqlite-utils tables tools.db                        # 列出所有表
echo '{"name":"fzf","stars":65000}' | sqlite-utils insert tools.db tools -   # 追加 JSON
sqlite-utils enable-fts tools.db tools name --create-triggers                # 开全文检索
sqlite-utils search tools.db tools restic                                    # FTS 搜索
```

## 实测记录（2026-12-23）

```
$ sqlite-utils insert tools.db tools tools.csv --csv
$ sqlite-utils schema tools.db tools
CREATE TABLE "tools" (
   "name" TEXT,
   "category" TEXT,
   "stars" INTEGER
)
$ sqlite-utils tools.db "select category, stars from tools where stars > 20000 order by stars desc"
[{"category": "lint", "stars": 52154},
 {"category": "backup", "stars": 38117},
 {"category": "runner", "stars": 37193}]
$ sqlite-utils enable-fts tools.db tools name --create-triggers
$ sqlite-utils search tools.db tools restic
[{"rowid": 3, "name": "restic", "category": "backup", "stars": 38117}]
$ echo '{"name":"fzf","category":"finder","stars":65000}' | sqlite-utils insert tools.db tools -
$ sqlite-utils tools.db "select count(*) as n, max(stars) as top from tools"
[{"n": 5, "top": 65000}]
```

## 坑与限制

- **v4 的 CLI 有变化**：`rows` / `query` 默认就输出 JSON，**不再有 `--json` 选项**（传了会报 `No such option '--json'`）；要 CSV/表格用 `--csv` / `--t`。`insert` 默认读 JSON，CSV 加 `--csv`。
- `sqlite-utils db "SQL"` 是 `query` 子命令的简写，可直接用；要参数化省得拼字符串就写 `query --param`。
- 安装走 `uv tool install`（照例不入 `bin/`，避免把 Python 运行时装进箱）；`~/.local/bin` 不在 PATH 时记得先 export。
- FTS 本轮只测了英文（`search` 命中）；中文分词未实测，`enable-fts` 提供 `--tokenize` 可另选分词器。
- 许可：Apache-2.0。

## 来源

- GitHub：https://github.com/simonw/sqlite-utils
- 文档：https://sqlite-utils.datasette.io/
- PyPI：https://pypi.org/project/sqlite-utils/ （实测 4.4）
