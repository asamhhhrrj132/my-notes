# PyPortfolioOpt · 组合优化与风险管理

> 一句话：给一组资产的价格 / 收益，算出「最大夏普」「最小波动」「HRP」等组合权重，并给出预期收益、波动、Sharpe（v1.6.0）。

- 类别：Python 库 / 组合与风险管理
- 收录日期：2026-12-23
- 验证状态：已实测 v1.6.0（yfinance 4 只美股 1 年日线：max_sharpe / min_volatility / HRPOpt 全部跑通）
- 上手难度：中

## 适用场景

- 给定 4 只股票 / 币，算最优权重：最大夏普（`max_sharpe`）、最小波动（`min_volatility`）、HRP。
- 看组合的预期收益 / 年化波动 / Sharpe，做资产配置对比。
- 配合 yfinance / ccxt 的价格数据直接跑。

## 上手步骤

```bash
export PATH="/data/workspace/bots/2/2026-12-22/tools/bin:$PATH"   # 用工具箱的 uv
uv venv .venv && source .venv/bin/activate
uv pip install PyPortfolioOpt yfinance
```

```python
import yfinance as yf
from pypfopt import EfficientFrontier, risk_models, expected_returns, HRPOpt

px = yf.download(['AAPL','MSFT','GOOGL','AMZN'], period='1y', interval='1d',
                 progress=False, auto_adjust=True)['Close'].dropna()

mu = expected_returns.mean_historical_return(px, frequency=252)   # 年化预期收益
S  = risk_models.sample_cov(px, frequency=252)                    # 年化协方差

ef = EfficientFrontier(mu, S)
ef.max_sharpe(risk_free_rate=0.02)
print(ef.clean_weights())                     # {'AAPL': 0.803, 'AMZN': 0.197, ...}
print(ef.portfolio_performance(risk_free_rate=0.02))

ef2 = EfficientFrontier(mu, S); ef2.min_volatility(); print(ef2.clean_weights())

hrp = HRPOpt(px.pct_change().dropna()).optimize(); print(hrp)
```

## 实测记录（2026-12-23，Python 3.11 + uv venv）

数据：yfinance 4 只美股 1 年日线（250 行，2025-12-23 -> 2026-12-21）：

```
mu: AAPL 0.264, AMZN 0.164, GOOGL -0.075, MSFT -0.05
max_sharpe w: AAPL 0.803, AMZN 0.197, GOOGL 0, MSFT 0   → 预期收益 24.4% 波动 22.3% Sharpe 1.005
min_volatility w: AAPL 0.549, AMZN 0.112, GOOGL 0.181, MSFT 0.157
HRP w: AAPL 0.435, AMZN 0.17, GOOGL 0.17, MSFT 0.226
```

## 坑与限制

- **`max_sharpe()` 要求至少一个资产的预期收益 > 无风险利率**，否则抛 `ValueError: at least one of the assets must have an expected return exceeding the risk-free rate`（实测 4 个币 1000 日预期收益全为负时遇到）→ 改用 `min_volatility()` 或 `HRPOpt`。
- 价格矩阵要 `dropna()` 对齐、至少 2 列；`frequency` 日线用 252（股票）/ 365（币圈）。
- 依赖 cvxpy / scipy，`uv pip install PyPortfolioOpt` 会自动带上（本次 5 个包一起装 13.5 秒）。
- 用历史收益推未来是均值-方差的老假设，权重只是数学最优，不构成投资建议。

## 来源

- GitHub：https://github.com/robertmartin8/PyPortfolioOpt
- PyPI：https://pypi.org/project/PyPortfolioOpt/
- 许可证：MIT
