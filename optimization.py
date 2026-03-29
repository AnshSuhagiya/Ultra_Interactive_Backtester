from backtester import backtest
import numpy as np
from itertools import product

def optimize_parameters(df, strategy_func, param_grid, initial_balance=10000):
    keys, values = zip(*param_grid.items())
    best_balance = -np.inf
    best_params = None
    best_result = None

    for v in product(*values):
        params = dict(zip(keys, v))
        df_copy = df.copy()
        df_copy = strategy_func(df_copy, **params)
        res = backtest(df_copy, list(df_copy.columns)[-1], initial_balance)
        if res['final_balance'] > best_balance:
            best_balance = res['final_balance']
            best_params = params
            best_result = res
    return best_params, best_result