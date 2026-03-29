from metrics import sharpe_ratio, cagr

def backtest(df, signal_column, initial_balance=10000):
    balance = initial_balance
    position = 0
    entry_price = 0
    wins = 0
    trades = 0
    equity_curve = []
    profit_list = []

    for i in range(len(df)):
        signal = df[signal_column][i]
        price = df['Close'][i]

        if position == 0 and signal == 'BUY':
            position = 1
            entry_price = price
            trades += 1

        elif position == 1 and signal in ['SELL','SELL_SL','SELL_TP']:
            profit = price - entry_price
            balance += profit
            profit_list.append(profit)
            position = 0
            trades += 1
            if profit > 0:
                wins += 1

        equity_curve.append(balance + (price - entry_price if position == 1 else 0))

    win_rate = (wins / trades * 100) if trades > 0 else 0
    drawdown = max(max(equity_curve) - min(equity_curve), 0)
    avg_rr = (sum([p for p in profit_list if p>0])/abs(sum([p for p in profit_list if p<0]))) if any(p<0 for p in profit_list) else 0
    sharpe = sharpe_ratio(equity_curve)
    cagr_val = cagr(equity_curve)

    return {
        'final_balance': balance,
        'win_rate': win_rate,
        'max_drawdown': drawdown,
        'trades': trades,
        'avg_risk_reward': avg_rr,
        'equity_curve': equity_curve,
        'sharpe_ratio': sharpe,
        'cagr': cagr_val
    }