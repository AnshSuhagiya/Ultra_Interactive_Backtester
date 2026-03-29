# strategy.py
def strategy_rsi_macd_sl_tp(df, rsi_low=30, rsi_high=70, sl=50, tp=100):
    """
    Modified for testing:
    - Forces BUY every 3rd row
    - Forces SELL_TP after 2 rows
    Balance will move for testing Streamlit app
    """
    signals = []
    position = 0
    entry_price = 0
    for i in range(len(df)):
        price = df['Close'][i]

        # Force BUY if no position every 3rd candle
        if position == 0 and i % 3 == 0:
            signals.append('BUY')
            position = 1
            entry_price = price

        # Force SELL_TP after 2 bars
        elif position == 1 and i % 3 == 2:
            signals.append('SELL_TP')
            position = 0

        else:
            signals.append('')

    df['signal_rsi_macd'] = signals
    return df


def strategy_simple_ma(df, short_window=2, long_window=5):
    """
    Modified for testing:
    - Forces BUY every 4th row
    - Forces SELL after 2 rows
    """
    df['ma_short'] = df['Close'].rolling(short_window).mean()
    df['ma_long'] = df['Close'].rolling(long_window).mean()
    signals = []
    position = 0
    for i in range(len(df)):
        # Force BUY every 4th row if no position
        if position == 0 and i % 4 == 0:
            signals.append('BUY')
            position = 1
        # Force SELL every 4th row after buying
        elif position == 1 and i % 4 == 2:
            signals.append('SELL')
            position = 0
        else:
            signals.append('')
    df['signal_ma'] = signals
    return df