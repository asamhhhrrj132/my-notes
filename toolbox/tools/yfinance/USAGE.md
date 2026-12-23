# yfinance · 美股 / 港股 / A 股行情数据（免 Key）

> 一句话：`yf.download('AAPL', period='1y')` 一行拿 Yahoo Finance 的历史日线，免注册免 Key，直接返回 pandas DataFrame（v1.9.0）。

- 类别：Python 库 / 股票行情数据
- 收录日期：2026-12-23
- 验证状态：已实测 v1.9.0（uv 临时 venv；AAPL 5 日下载 + 4 只美股 1 年日线 250 行拉通）
- 上手难度：低

## 适用场景

- 拉美股 / 港股 / A 股（带后缀，如 `600519.SS`、`0700.HK`）日线、分钟线。
- 给回测 / 组合优化喂价格数据（本次 backtesting.py、PyPortfolioOpt 的实测数据都来自它）。
- 查单只股票的历史价格、股息、拆股（`yf.Ticker('AAPL').history(period='1y')`）。

## 上手步骤

```bash
export PATH="/data/workspace/bots/2/2026-12-22/tools/bin:$PATH"   # 用工具箱的 uv
uv venv .venv && source .venv/bin/activate
uv pip install yfinance
```

```python
import yfinance as yf

df = yf.download('AAPL', period='5d', interval='1d', progress=False)
print(df.tail())

# 多只一起下，取收盘价矩阵（喂给 PyPortfolioOpt）
px = yf.download(['AAPL','MSFT','GOOGL','AMZN'], period='1y', interval='1d',
                 progress=False, auto_adjust=True)['Close'].dropna()
print(px.shape)          # 实测 (250, 4)

h = yf.Ticker('AAPL').history(period='1y')    # 单只，另一种写法
```

## 实测记录（2026-12-23，Python 3.11 + uv venv）

```
yf rows: 5
2026-12-18  Adj Close 337.76  Close 337.76
2026-12-21  Adj Close 342.01  Close 342.01
2026-12-22  Adj Close NaN     Close NaN   High 345.60  Low 340.72  Open 345.02  Volume 32482204
4 tickers 1y: rows 250 (2025-12-23 -> 2026-12-21)
```

## 坑与限制

- 走 Yahoo Finance 非官方接口，**有限频 / 429 风险**：本机 `curl query1.finance.yahoo.com` 返回 429，`query2` 返回 200；yfinance 自身会处理 cookie/UA，本次正常。被限流时隔几分钟重试。
- 最新一个交易日的数据可能不全：实测 2026-12-22 那一行 `Close` / `Adj Close` 为 NaN（`download` 里 High/Low/Open 有值，`history()` 里 OHLC 全 NaN 只有 Volume）→ 用 `.dropna()` 或退到上一日。
- `yf.download` 多只股票时列是 MultiIndex（`('Close','AAPL')`），取 `df['Close']` 才是价格矩阵。
- 不需要 API Key；依赖 `curl_cffi`（uv 会自动装）。
- A 股要带交易所后缀（`600519.SS` / `000001.SZ`），港股 `0700.HK`。

## 来源

- GitHub：https://github.com/ranaroussi/yfinance
- PyPI：https://pypi.org/project/yfinance/
- 许可证：Apache-2.0
