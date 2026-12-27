"""Return and volatility of a weighted portfolio from monthly returns (sample data)."""
from statistics import mean, stdev

returns = {  # illustrative, not market data
    "Equity": [0.031, -0.022, 0.018, 0.040, -0.015, 0.027],
    "Debt":   [0.006, 0.005, 0.007, 0.004, 0.006, 0.005],
    "Gold":   [-0.010, 0.025, 0.004, -0.008, 0.019, 0.002],
}
weights = {"Equity": 0.6, "Debt": 0.3, "Gold": 0.1}

portfolio = [sum(weights[a] * returns[a][i] for a in weights) for i in range(6)]
print(f"Annualised return     {mean(portfolio)*12:.2%}")
print(f"Annualised volatility {stdev(portfolio)*12**0.5:.2%}")
