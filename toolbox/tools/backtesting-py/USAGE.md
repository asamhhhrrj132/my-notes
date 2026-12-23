# backtesting.py · 轻量 Python 策略回测框架

> 一句话：写一个 `Strategy` 子类（`init` 里算指标、`next` 里写买卖），`Backtest(df, ...).run()` 直接出收益率、回撤、胜率、Sharpe 的完整回测报告（v0.6.6）。

- 类别：Python 库 / 策略回测
- 收录日期：2026-12-23
- 验证状态：已实测 v0.6.6（Binance BTC/USDT 1000 日 SMA20/50 回测：+30.93% vs 买入持有 -29.37%，11 笔，胜率 54.55%，最大回撤 -29.92%，Sharpe 0.33）
- 上手难度：中

## 适用场景

- 验证一个简单的日线 / 小时线策略（均线交叉、RSI 超买超卖、突破……），看收益 / 回撤 / 胜率。
- 和 TA-Lib 搭配：`self.I(talib.SMA, self.data.Close, 20)` 直接当指标用。
- 快速对比「策略 vs 买入持有」。

## 上手步骤

```bash
export PATH="/data/workspace/bots/2/2026-12-22/tools/bin:$PATH"   # 用工具箱的 uv
uv venv .venv && source .venv/bin/activate
uv pip install backtesting TA-Lib pandas
```

```python
import pandas as pd, talib
from backtesting import Strategy
from backtesting.lib import FractionalBacktest   # 币圈用这个（见坑）

# 数据列名必须首字母大写：Open / High / Low / Close / Volume；索引是 DatetimeIndex
df = pd.read_csv('btc_daily.csv', parse_dates=['date'], index_col='date')
df.columns = ['Open', 'High', 'Low', 'Close', 'Volume']

class SmaCross(Strategy):
    def init(self):
        self.s1 = self.I(talib.SMA, self.data.Close, 20)
        self.s2 = self.I(talib.SMA, self.data.Close, 50)
    def next(self):
        if self.s1[-1] > self.s2[-1] and not self.position:
            self.buy(size=0.95)
        elif self.s1[-1] < self.s2[-1] and self.position:
            self.position.close()

stats = FractionalBacktest(df, SmaCross, cash=10000, commission=0.001,
                           finalize_trades=True).run()
for k in ['Return [%]', 'Buy & Hold Return [%]', '# Trades', 'Win Rate [%]',
          'Max. Drawdown [%]', 'Sharpe Ratio']:
    print(k, stats[k])
```

## 实测记录（2026-12-23，Python 3.11 + uv venv）

数据：Binance BTC/USDT 日线 1000 根（2024-03-29 -> 2026-12-23，经 ccxt 拉取）；策略 SMA20/50 交叉，cash=10000，手续费 0.1%：

```
Start: 2024-03-29   End: 2026-12-23
Return [%]:              30.93
Buy & Hold Return [%]:  -29.37
# Trades:                11
Win Rate [%]:            54.55
Max. Drawdown [%]:      -29.92
Sharpe Ratio:            0.33
```

## 坑与限制

- **币圈一定要用 `backtesting.lib.FractionalBacktest`**：基线 `Backtest` 的按比例下单会被换成「整数个单位」—— BTC 单价 4.7 万 > 本金 1 万时算出来是 0 个单位，成交 0 笔并反复警告 `Broker canceled the relative-sized order due to insufficient margin`。换 `FractionalBacktest` 后同一份数据 11 笔成交。
- 数据列名**必须首字母大写** `Open/High/Low/Close/Volume`，小写列直接 ValueError。
- `finalize_trades=True` 才会把期末未平仓的仓位结算掉，否则未平仓不计入统计。
- 许可证 **AGPL-3.0**：自己用 / 内部用没问题，对外分发或商用要留意。
- 以单标的、事件驱动为主；多标的组合 / 大规模向量化回测看 vectorbt 更合适（本次未测）。
- 回测收益不代表实盘，不构成投资建议。

## 来源

- GitHub：https://github.com/kernc/backtesting.py
- PyPI：https://pypi.org/project/backtesting/
- 许可证：AGPL-3.0
