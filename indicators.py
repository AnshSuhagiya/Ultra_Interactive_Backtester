import pandas as pd
from ta.momentum import RSIIndicator
from ta.trend import MACD

def add_indicators(df):
    df['rsi'] = RSIIndicator(df['Close'], window=14).rsi()
    macd = MACD(df['Close'])
    df['macd'] = macd.macd()
    df['macd_signal'] = macd.macd_signal()
    return df