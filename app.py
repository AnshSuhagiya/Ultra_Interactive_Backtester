import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import io

from indicators import add_indicators
from strategy import strategy_rsi_macd_sl_tp, strategy_simple_ma
from optimization import optimize_parameters

st.title("🚀 Ultra Interactive XAUUSD Backtester & Optimizer")

uploaded_files = st.file_uploader(
    "Upload CSV files",
    type="csv",
    accept_multiple_files=True
)

st.sidebar.header("RSI+MACD Optimization Range")
rsi_low_range = st.sidebar.slider("RSI Low", 10, 50, (20, 35))
rsi_high_range = st.sidebar.slider("RSI High", 50, 90, (65, 80))
sl_range = st.sidebar.slider("Stop Loss", 10, 200, (30, 70))
tp_range = st.sidebar.slider("Take Profit", 10, 200, (50, 150))

st.sidebar.header("MA Strategy Optimization Range")
short_ma_range = st.sidebar.slider("Short MA", 2, 20, (3, 10))
long_ma_range = st.sidebar.slider("Long MA", 10, 50, (15, 30))

all_results = []

for uploaded_file in uploaded_files:
    st.subheader(f"Processing: {uploaded_file.name}")

    # Check file is empty
    if uploaded_file.size == 0:
        st.error(f"{uploaded_file.name} is empty. Skipping.")
        continue

    try:
        data = pd.read_csv(io.BytesIO(uploaded_file.read()))
    except Exception as e:
        st.error(f"Error reading {uploaded_file.name}: {e}")
        continue

    # Check required column
    if 'Close' not in data.columns:
        st.error(f"{uploaded_file.name} missing 'Close' column. Skipping.")
        continue

    data = add_indicators(data)

    # Optimize RSI+MACD
    rsi_param_grid = {
        'rsi_low': list(range(rsi_low_range[0], rsi_low_range[1]+1,5)),
        'rsi_high': list(range(rsi_high_range[0], rsi_high_range[1]+1,5)),
        'sl': list(range(sl_range[0], sl_range[1]+1,10)),
        'tp': list(range(tp_range[0], tp_range[1]+1,10))
    }
    best_params_rsi, best_res_rsi = optimize_parameters(data, strategy_rsi_macd_sl_tp, rsi_param_grid)

    # Optimize MA Crossover
    ma_param_grid = {
        'short_window': list(range(short_ma_range[0], short_ma_range[1]+1)),
        'long_window': list(range(long_ma_range[0], long_ma_range[1]+1))
    }
    best_params_ma, best_res_ma = optimize_parameters(data, strategy_simple_ma, ma_param_grid)

    best_strategy = 'RSI+MACD' if best_res_rsi['final_balance'] > best_res_ma['final_balance'] else 'MA Crossover'

    all_results.append({
        'file': uploaded_file.name,
        'best_params_rsi': best_params_rsi,
        'best_params_ma': best_params_ma,
        'RSI+MACD': best_res_rsi,
        'MA': best_res_ma,
        'best_strategy': best_strategy
    })

for r in all_results:
    st.subheader(f"📊 Results for {r['file']}")
    st.write("**Best RSI+MACD Params:**", r['best_params_rsi'])
    st.write("**Best MA Params:**", r['best_params_ma'])
    st.write("**Best Strategy:**", r['best_strategy'])

    metrics_df = pd.DataFrame({
        "Strategy": ["RSI+MACD", "MA Crossover"],
        "Final Balance": [r['RSI+MACD']['final_balance'], r['MA']['final_balance']],
        "Win Rate (%)": [r['RSI+MACD']['win_rate'], r['MA']['win_rate']],
        "Max Drawdown": [r['RSI+MACD']['max_drawdown'], r['MA']['max_drawdown']],
        "Trades": [r['RSI+MACD']['trades'], r['MA']['trades']],
        "Avg Risk-Reward": [r['RSI+MACD']['avg_risk_reward'], r['MA']['avg_risk_reward']],
        "Sharpe Ratio": [r['RSI+MACD']['sharpe_ratio'], r['MA']['sharpe_ratio']],
        "CAGR": [r['RSI+MACD']['cagr'], r['MA']['cagr']]
    })
    st.dataframe(metrics_df)

    st.subheader("📈 Equity Curve Comparison")
    fig, ax = plt.subplots()
    ax.plot(r['RSI+MACD']['equity_curve'], label='RSI+MACD')
    ax.plot(r['MA']['equity_curve'], label='MA Crossover')
    ax.set_xlabel("Time")
    ax.set_ylabel("Balance")
    ax.legend()
    st.pyplot(fig)