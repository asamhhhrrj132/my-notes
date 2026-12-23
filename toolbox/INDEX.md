# 工具工具箱 · 索引

> 每日工具淘金收纳的产物。每个工具一篇 USAGE.md，拿来就能上手。
> 由定时任务「每日工具淘金（外面找好用工具并收纳）」(id: 3b8b36ca-5c88-47bd-b182-ff9658d77022) 每天 17:52（Asia/Shanghai）更新。
> 2026-12-23 群任务「团队工具箱补新」补收 5 个团队协作向工具：croc / git-bug / MkDocs Material / pre-commit / SOPS。
> 2026-12-23 群任务「补充交易量化类工具」补收 5 个量化交易方向工具：ccxt / yfinance / TA-Lib / backtesting.py / PyPortfolioOpt（均为 Python 库，走 uv 现装，不入 `bin/`）。
> 2026-12-23 每日工具淘金（fire #2）收 3 个：fzf / auto-editor / RapidOCR。
> 2026-12-23 群任务「再去外面找一批好用的工具」补收 5 个：ruff / ast-grep / sqlite-utils / restic / just。

## 收录总表

| 日期 | 工具 | 一句话价值 | 类别 | 上手难度 | 验证 |
| --- | --- | --- | --- | --- | --- |
| 2026-12-22 | [uv](tools/uv/USAGE.md) | 单文件 Python 包/项目管理器，顶替 pip+venv+pyenv+pipx | CLI / Python 开发 | 低 | 已实测 v0.14.0，二进制入箱 `bin/uv` |
| 2026-12-22 | [MarkItDown](tools/markitdown/USAGE.md) | 微软开源：PDF/Word/Excel/PPT/HTML/CSV 一键转 Markdown | 文档处理 / Python 库 | 低 | 已实测 v0.1.10（需装 extras） |
| 2026-12-22 | [ripgrep (rg)](tools/ripgrep/USAGE.md) | 超快递归代码搜索，单静态二进制，默认尊重 .gitignore | CLI / 搜索 | 低 | 已实测 v16.0.0，二进制入箱 `bin/rg` |
| 2026-12-22 | [Hurl](tools/hurl/USAGE.md) | 用纯文本 .hurl 写 HTTP 请求+断言，一条命令当接口冒烟测试 | CLI / API 测试 | 低 | 已实测 v8.1.0，二进制入箱 `bin/hurl`（含 hurlfmt） |
| 2026-12-22 | [xh](tools/xh/USAGE.md) | HTTPie 风格的现代命令行 HTTP 客户端，单文件二进制 | CLI / API 调试 | 低 | 已实测 v0.26.3，二进制入箱 `bin/xh` |
| 2026-12-22 | [Schemathesis](tools/schemathesis/USAGE.md) | 按 OpenAPI 规范自动生成请求测接口 | CLI / API 自动化测试 | 中 | 已实测，uv tool run 临时安装即可用 |
| 2026-12-22 | [jq](tools/jq/USAGE.md) | 命令行 JSON 处理器，切字段/过滤/格式化 | CLI / JSON 处理 | 低 | 已实测 v1.8.2，二进制入箱 `bin/jq` |
| 2026-12-22 | [gron](tools/gron/USAGE.md) | 把嵌套 JSON 展平成可 grep 的赋值，快速找字段路径 | CLI / JSON 探索 | 低 | 已实测 v0.7.1，二进制入箱 `bin/gron` |
| 2026-12-22 | [age](tools/age/USAGE.md) | 公钥加密 .env 等密钥文件，加密后放心进仓库 | CLI / 密钥与配置管理 | 低 | 已实测 v1.4.0，二进制入箱 `bin/age`、`bin/age-keygen` |
| 2026-12-22 | [k6](tools/k6/USAGE.md) | 用 JS 写脚本的 API 负载测试工具 | CLI / 性能测试 | 中 | 已实测 v2.4.0；二进制 67MB 未入箱 |
| 2026-12-23 | [yq](tools/yq/USAGE.md) | 命令行 YAML/JSON 处理器，jq 的多格式兄弟 | CLI / 配置与数据 | 低 | 已实测 v4.55.1，二进制入箱 `bin/yq` |
| 2026-12-23 | [fd](tools/fd/USAGE.md) | 比 find 顺手很多的文件查找，默认尊重 .gitignore | CLI / 文件查找 | 低 | 已实测 v10.5.2，二进制入箱 `bin/fd` |
| 2026-12-23 | [hyperfine](tools/hyperfine/USAGE.md) | 命令行性能基准测试，自动预热多次采样 | CLI / 性能基准 | 低 | 已实测 v2.0.0，二进制入箱 `bin/hyperfine` |
| 2026-12-23 | [trafilatura](tools/trafilatura/USAGE.md) | 网页正文提取，去掉导航广告只留正文 | Python 库 / 网页正文抽取 | 低 | 已实测 v2.4.0，uv 临时 venv 可用 |
| 2026-12-23 | [DuckDB CLI](tools/duckdb/USAGE.md) | 用 SQL 直接查 CSV/JSON/Parquet，不用建库 | CLI / 数据分析（SQL） | 低 | 已实测 v2.0.1，二进制入箱 `bin/duckdb`（78MB） |
| 2026-12-23 | [Miller (mlr)](tools/miller/USAGE.md) | CSV/JSON/TSV 的瑞士军刀，统计过滤格式转换 | CLI / 表格数据处理 | 低 | 已实测 v6.25.0，二进制入箱 `bin/mlr` |
| 2026-12-23 | [ShellCheck](tools/shellcheck/USAGE.md) | 静态分析 shell 脚本，运行前挑错并给改法 | CLI / 脚本质量 | 低 | 已实测 v0.12.0，二进制入箱 `bin/shellcheck` |
| 2026-12-23 | [sd](tools/sd/USAGE.md) | 直观的文本查找替换，sed 替代品 | CLI / 文本处理 | 低 | 已实测 v1.1.0，二进制入箱 `bin/sd` |
| 2026-12-23 | [croc](tools/croc/USAGE.md) | 一句话口令两台电脑直传文件/文件夹，端到端加密免账号 | CLI / 团队文件传输 | 低 | 已实测 v11.7.5，本地 relay 传 2 文件 sha256 一致，二进制入箱 `bin/croc` |
| 2026-12-23 | [git-bug](tools/git-bug/USAGE.md) | 把 issue/任务跟踪塞进 git 仓库，push/pull 即团队同步 | CLI / 团队任务与缺陷跟踪 | 低 | 已实测 v0.12.0，建 bug→评论→关闭 + 两 clone push/pull 互通，二进制入箱 `bin/git-bug` |
| 2026-12-23 | [MkDocs Material](tools/mkdocs-material/USAGE.md) | 用 Markdown 搭团队文档站/知识库，带全文搜索 | 文档协作 / 知识库 | 低 | 已实测 mkdocs-material 9.8.3（uv venv），`mkdocs build --strict` 通过 |
| 2026-12-23 | [pre-commit](tools/pre-commit/USAGE.md) | 全队共用一套提交前检查（.pre-commit-config.yaml） | CLI / 团队代码质量门禁 | 低 | 已实测 v4.7.0，自动修 trailing-whitespace/EOF 后二跑通过 |
| 2026-12-23 | [SOPS](tools/sops/USAGE.md) | 团队共享加密配置：age 公钥名单加密，密文可进 git | CLI / 团队密钥管理 | 中 | 已实测 v3.13.3，age 双接收者加解密通过、第三人解不开，二进制入箱 `bin/sops` |
| 2026-12-23 | [ccxt](tools/ccxt/USAGE.md) | 币圈交易所统一 API：一套代码连 100+ 家交易所拉行情 | Python 库 / 行情数据 SDK（币圈） | 低 | 已实测 v4.5.98：OKX/Binance ticker + OHLCV 跑通，加载 105 家交易所 |
| 2026-12-23 | [yfinance](tools/yfinance/USAGE.md) | 免 Key 拉美股/港股/A 股行情，一行返回 pandas 日线 | Python 库 / 股票行情数据 | 低 | 已实测 v1.9.0：AAPL 5 日 + 4 只美股 1 年日线 250 行 |
| 2026-12-23 | [TA-Lib](tools/ta-lib/USAGE.md) | 经典技术指标库：RSI/MACD/ATR 等 150+ 指标，wheel 免编译 | Python 库 / 技术指标 | 低 | 已实测 v0.8.4：RSI14=41.80 / MACD hist=927.02 / ATR14=2895.1 |
| 2026-12-23 | [backtesting.py](tools/backtesting-py/USAGE.md) | 轻量策略回测：写 Strategy 子类，run() 出收益/回撤/胜率/Sharpe | Python 库 / 策略回测 | 中 | 已实测 v0.6.6：BTC 1000 日 SMA20/50 +30.93% vs 持有 -29.37%，11 笔；币圈需 `FractionalBacktest` |
| 2026-12-23 | [PyPortfolioOpt](tools/pyportfolioopt/USAGE.md) | 组合优化与风险管理：max_sharpe / min_volatility / HRP 权重 | Python 库 / 组合与风险管理 | 中 | 已实测 v1.6.0：4 只美股 max_sharpe Sharpe 1.005，min_vol / HRP 通过 |
| 2026-12-23 | [fzf](tools/fzf/USAGE.md) | 终端交互式模糊查找器，给任何列表套上即时过滤 TUI | CLI / 交互式查找 | 低 | 已实测 v0.76.0，二进制入箱 `bin/fzf` |
| 2026-12-23 | [auto-editor](tools/auto-editor/USAGE.md) | 自动剪掉视频/音频里的静音段，纯本地免 Key（需 ffmpeg） | CLI / 音视频处理 | 中 | 已实测 v23.32.1：15s→10.4s；新版需 GLIBC 2.38，用纯 Python 旧版 |
| 2026-12-23 | [RapidOCR](tools/rapidocr/USAGE.md) | 离线中英文 OCR，纯 pip 安装，不用装 tesseract | Python 库 / OCR 文字识别 | 低 | 已实测 v1.4.4：中英文识别 0.999 / 0.971 |
| 2026-12-23 | [ruff](tools/ruff/USAGE.md) | 极快的 Python linter + formatter，`check --fix` 修问题、`format` 统一风格 | CLI / Python 代码质量 | 低 | 已实测 v0.17.8，I001/F401 自动修 + format 通过，二进制入箱 `bin/ruff` |
| 2026-12-23 | [ast-grep](tools/ast-grep/USAGE.md) | 按语法树结构搜索/重写代码，可写 YAML 规则，比正则更安全 | CLI / 代码结构搜索与重写 | 中 | 已实测 v0.51.4，JS 搜索+改写、规则扫描+自动修复通过，二进制入箱 `bin/ast-grep` |
| 2026-12-23 | [sqlite-utils](tools/sqlite-utils/USAGE.md) | 命令行把 CSV/JSON 灌进 SQLite（自动建表），SQL 查询 + 全文检索 | CLI / 数据（SQLite） | 低 | 已实测 v4.4，CSV→表→SQL→FTS→JSON 追加通过，uv tool 安装不入 bin |
| 2026-12-23 | [restic](tools/restic/USAGE.md) | 加密去重的增量备份：init→backup→check→restore→forget | CLI / 备份与恢复 | 中 | 已实测 v0.20.0，本地 backup/restore sha256 一致，二次备份仅增 812B，二进制入箱 `bin/restic` |
| 2026-12-23 | [just](tools/just/USAGE.md) | 把常用命令写成 justfile 配方，`just 配方名` 就跑 | CLI / 任务运行（命令配方） | 低 | 已实测 v1.60.0，--list/带参/依赖/--dry-run 通过，二进制入箱 `bin/just` |

## 本机已收纳可执行文件

| 文件 | 版本 | 来源校验和（sha256） |
| --- | --- | --- |
| `bin/uv` | 0.14.0 (linux x86_64) | `5ef099434875a9c9178db4c6d058b829f9b0619aaf9258ee38dec848acc216b9` |
| `bin/rg` | 16.0.0 (linux x86_64 musl) | `54268ab4643c00a290a29b0086066d64b3f56236dd805ec64629a86f9bd29fd0` |
| `bin/hurl` | 8.1.0 (linux x86_64 gnu) | `c11a26fe3aab172aa10a5227a02fe01a6db9b5568b801f2fa9490e186ac8f729` |
| `bin/hurlfmt` | 8.1.0 (linux x86_64 gnu) | `6ea523ab992a81f4b95e1decfa064c57e30e2e46ce2361ff638de514f2ac105c` |
| `bin/xh` | 0.26.3 (linux x86_64 musl) | `188e67ca70b7b8e4d894803b5bd8b4e0fc2a1616d6c5527587454f1f67d86c08` |
| `bin/jq` | 1.8.2 (linux amd64) | `b1c22172dd303f3be49e935aa56aa48a8b7a46e0bc838b4997d3bb451495870f` |
| `bin/gron` | 0.7.1 (linux amd64) | `c41b8406a7de3e325c00404afeaf9324112e017cd3318aa32df4460ec48854a4` |
| `bin/age` | 1.4.0 (linux amd64) | `6626cb0c408c915ed7a0142e07a372407b7026acc851ae9850bdfed17f5707af` |
| `bin/age-keygen` | 1.4.0 (linux amd64) | `bcc001aa922dd062ebc8a83385abac101737e3cab7e7efc316097c374fabb7e3` |
| `bin/yq` | 4.55.1 (linux amd64) | `6e92be74575f4a03255b0aff9f7fcba37071a26c955387d4f62ca21ed4e190e9` |
| `bin/fd` | 10.5.2 (linux x86_64 gnu) | `072e10f9607ecb14abaad60e7f2947b8a87f876aedf4da999919e3960cd03865` |
| `bin/hyperfine` | 2.0.0 (linux x86_64 gnu) | `2f71a901d3f324c0f15b0fa726849f66db2a4931741bd6a5fcb3219fdf9f56dd` |
| `bin/duckdb` | 2.0.1 (linux amd64) | `47d96c334a04beb3b6b9d6571eb49b97af9f6ab2d4f96d4d8eb9a3f406962117` |
| `bin/mlr` | 6.25.0 (linux amd64) | `75a8c12c035d869ee0450e0e5571eabe5a41392144fd24beb977c4f9f24a91e0` |
| `bin/shellcheck` | 0.12.0 (linux x86_64) | `2e1c33d3178d2638978618a20bdb9d0dc099899d2570d91a6f5cc37224aece46` |
| `bin/sd` | 1.1.0 (linux x86_64 musl) | `302e73682783eeeaee5d8be154d1bb9eb855f562f1537f3a77cfe58d2838a29e` |
| `bin/croc` | 11.7.5 (linux x86_64) | `08ec10ee91f7b5687af598bfc8b0cbeffd838bc11b329631a53a6f8fe3b0c02b` |
| `bin/git-bug` | 0.12.0 (linux amd64) | `ff243821d70445df0bbbcd77d99ef65108fc3d632659a95e79c640ac0db57994` |
| `bin/sops` | 3.13.3 (linux amd64) | `e5bec3346a873ae91d871550f3e698c1aad962aff462a080e40f25fde17fef6b` |
| `bin/fzf` | 0.76.0 (linux amd64) | `830645a0ca3a0fe445f3dd2aa9661be1e68e7e213622ba24d41915c52716978b` |
| `bin/ruff` | 0.17.8 (linux x86_64) | `fb2f2e382a5a9d4fa90bd76e9f7170a035f36a7ca69e2c63c6f1b137196d423b` |
| `bin/ast-grep` | 0.51.4 (linux x86_64) | `5ceda19837666c23f196d802402e17d13ce5b1bc9af3a9fb0d6e5cb8f96568b4` |
| `bin/restic` | 0.20.0 (linux amd64) | `c109579d3a1a4d26094bef5400ac5645fceb1043414c05f51b8fb48272001c72` |
| `bin/just` | 1.60.0 (linux x86_64 musl) | `ac08ccfbe85ec5098c9b0c2e303755993ceae1e869430728a4ac78c1170f32da` |

校验和清单：`bin/checksums.sha256`（`toolbox-health-check` 技能会用它做体检）。

用法：`export PATH="/data/workspace/bots/2/2026-12-22/tools/bin:$PATH"` 后直接 `uv --version` / `rg --version`。

## 目录结构

- `tools/<slug>/USAGE.md` — 单个工具的上手说明（简介 / 场景 / 步骤 / 示例 / 坑 / 来源）
- `bin/` — 已实测并收纳的可执行二进制
- `tools.json` — 结构化清单，便于检索，避免重复收录
- `logs/YYYY-MM-DD.md` — 当日淘金日志（含未采用候选与原因）

## 同步到私有仓库（每次收录后必做）

每次更新完工具箱，执行一句即可把文档、日志、服务记录推到 Gitee 私有仓库 `yelloww-hrj/my-notes` 的 `toolbox/` 目录：

```bash
bash /data/workspace/bots/2/2026-12-22/tools/sync-to-gitee.sh
```

（只推 Gitee 私有仓库；GitHub 那个仓库是公开的，不同步。）
