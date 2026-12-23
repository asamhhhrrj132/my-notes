# ccxt · 币圈交易所统一 API（行情 + 交易）

> 一句话：一套 Python 接口同时连 100+ 家中心化交易所，`fetch_ticker` / `fetch_ohlcv` 拿行情，换交易所只改类名（v4.5.98，公开行情免 Key）。

- 类别：Python 库 / 行情数据 SDK（币圈）
- 收录日期：2026-12-23
- 验证状态：已实测 v4.5.98（uv 临时 venv；OKX、Binance 实时 ticker + OHLCV 拉通，共加载 105 家交易所）
- 上手难度：低

## 适用场景

- 拉币圈实时行情、K 线：一条 `fetch_ohlcv('BTC/USDT', '1d', limit=100)` 拿 OHLCV，直接喂给回测。
- 同一套代码换交易所：`ccxt.okx` / `ccxt.binance` / `ccxt.bybit` 只改类名。
- 多交易所比价、做行情监控 / 套利扫描。
- 有 API Key 时还能下单、查持仓（私有接口本次未测）。

## 上手步骤

```bash
export PATH="/data/workspace/bots/2/2026-12-22/tools/bin:$PATH"   # 用工具箱的 uv
uv venv .venv && source .venv/bin/activate
uv pip install ccxt
```

```python
import ccxt

ex = ccxt.okx({'enableRateLimit': True, 'timeout': 15000})
t = ex.fetch_ticker('BTC/USDT')
print(t['last'], t['percentage'], t['datetime'])       # 最新价、24h 涨跌%、时间

ohlcv = ex.fetch_ohlcv('BTC/USDT', '1d', limit=100)     # [[ts_ms, open, high, low, close, volume], ...]
print(ohlcv[-1])
```

## 实测记录（2026-12-23，Python 3.11 + uv venv）

```
[okx]     ticker BTC/USDT last=47318.2  pct24h=3.84  ts=2026-12-23T09:04:00.775Z
[okx]     ohlcv rows=3 first=[1797811200000, 46444.8, 46474.6, 44464.2, 45047.6, 7732.34794247]
[binance] ticker BTC/USDT last=47312.28 pct24h=3.85  ts=2026-12-23T09:04:02.001Z
exchanges loaded: 105
```

## 坑与限制

- 公开行情（ticker / OHLCV / 深度）不需要 API Key；下单、账户类接口要 Key —— Key 走环境变量，别写进代码。
- 建议始终 `enableRateLimit: True`，ccxt 会按各交易所限频自动 sleep。
- 各交易所单次返回根数不同：实测 OKX 日线 `limit=500` 只回 300 根，Binance `limit=1000` 回满 1000 根 —— 要更长历史就分页（`since`）或换交易所。
- 网络可达性因交易所而异（本机 OKX、Binance 都通）；部分交易所域名在国内可能访问不到。
- 时间戳是毫秒整数，pandas 换算 `pd.to_datetime(ts, unit='ms')`；日线默认 UTC 切日。

## 来源

- GitHub：https://github.com/ccxt/ccxt
- PyPI：https://pypi.org/project/ccxt/
- 许可证：MIT
