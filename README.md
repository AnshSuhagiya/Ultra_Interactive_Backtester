# 🚀 Ultra Interactive XAUUSD Backtester & Optimizer

A fully interactive backtesting system for XAUUSD (Gold) with **RSI+MACD** and **MA Crossover** strategies. Designed for testing, optimizing, and visualizing trading strategies.  
This version includes **pre-forced signals for testing**, so balance moves even on small sample CSVs.

---

## 📂 Project Structure


Ultra_Interactive_Backtester/
│
├── data/
│ └── xauusd_sample.csv # Sample price data for testing
│
├── app.py # Streamlit dashboard
├── backtester.py # Backtesting engine
├── indicators.py # Indicators calculation (RSI, MACD)
├── strategy.py # Strategies (RSI+MACD + MA) – Modified for testing
├── metrics.py # Metrics calculation (Sharpe, CAGR, etc.)
├── optimization.py # Parameter optimization engine
└── requirements.txt # Python dependencies


---

## ⚡ Features

- ✅ Interactive **Streamlit dashboard**  
- ✅ Multiple strategy comparison (**RSI+MACD** vs **MA Crossover**)  
- ✅ Pre-forced signals for testing → balance moves on sample CSV  
- ✅ Metrics: **Final Balance, Win Rate, Max Drawdown, Trades, Avg Risk-Reward, Sharpe Ratio, CAGR**  
- ✅ Equity curve visualization  
- ✅ Automatic **best strategy selection**  
- ✅ Parameter optimization for RSI, MA, Stop Loss, Take Profit  

---

## 🧰 Requirements

Install all dependencies:

```bash
pip install -r requirements.txt

Python 3.10+ recommended.

## How to Run

streamlit run app.py
