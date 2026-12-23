# TA-Lib · 经典技术指标库（150+ 指标）

> 一句话：`talib.RSI(close, 14)` 一句话算 RSI / MACD / 布林带 / ATR 等 150+ 个经典指标，C 实现、快；0.8.x 起 `uv pip install TA-Lib` 直接装 wheel，不用再 apt 编译 C 库。

- 类别：Python 库 / 技术指标
- 收录日期：2026-12-23
- 验证状态：已实测 v0.8.4（uv 临时 venv 直接装 wheel；BTC 日线 300 根算出 RSI14=41.80 / MACD hist=927.02 / ATR14=2895.1）
- 上手难度：低

## 适用场景

- 给 K 线加技术指标特征：RSI、MACD、布林带、KDJ、ATR、EMA/SMA……
- 和 backtesting.py 搭配：策略 `init()` 里 `self.I(talib.SMA, self.data.Close, 20)`。
- 批量算指标列做信号统计 / 喂给模型。

## 上手步骤

```bash
export PATH="/data/workspace/bots/2/2026-12-22/tools/bin:$PATH"   # 用工具箱的 uv
uv venv .venv && source .venv/bin/activate
uv pip install TA-Lib numpy pandas
```

```python
import numpy as np, talib

# df: 含 Open/High/Low/Close 列的日线 DataFrame（如 ccxt/yfinance 拉下来的）
c = df['Close'].to_numpy(dtype=float)     # 必须是 float numpy 数组
h = df['High'].to_numpy(dtype=float)
l = df['Low'].to_numpy(dtype=float)

rsi = talib.RSI(c, timeperiod=14)
macd, signal, hist = talib.MACD(c, fastperiod=12, slowperiod=26, signalperiod=9)
upper, middle, lower = talib.BBANDS(c, timeperiod=20)
atr = talib.ATR(h, l, c, timeperiod=14)
print(rsi[-1], hist[-1], atr[-1])
```

## 实测记录（2026-12-23，Python 3.11 + uv venv）

BTC/USDT 日线 300 根（OKX 经 ccxt 拉取，2026-02-27 -> 2026-12-23，收 47320.1）：

```
TA-Lib OK: RSI14 last=41.80 | MACD hist last=927.02 | ATR14 last=2895.1
```

## 坑与限制

- 0.8.x 的 PyPI wheel 已自带 C 库，`uv pip install TA-Lib` 直接成功（旧教程里 `apt install ta-lib` 再编译那套已不需要）。
- 入参必须是 float numpy 数组：`.to_numpy(dtype=float)` 最稳。
- 前 N 根是 lookback 窗口，值为 NaN（如 RSI14 前 14 根、MACD 前 ~34 根）—— 算完要 `.dropna()` 或对齐长度。
- `talib.MACD` 返回 3 个值（macd / signal / hist），不是 1 个。
- 指标只是数值计算，不构成投资建议。

## 来源

- GitHub：https://github.com/TA-Lib/ta-lib-python
- PyPI：https://pypi.org/project/TA-Lib/
- 许可证：BSD-2-Clause
