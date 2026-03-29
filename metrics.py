import numpy as np

def sharpe_ratio(equity_curve, risk_free=0.0):
    returns = np.diff(equity_curve) / equity_curve[:-1]
    if returns.std() == 0:
        return 0
    return (np.mean(returns) - risk_free) / np.std(returns) * np.sqrt(252)

def cagr(equity_curve):
    n_years = len(equity_curve) / 252
    if equity_curve[0] == 0:
        return 0
    return (equity_curve[-1]/equity_curve[0])**(1/n_years) - 1