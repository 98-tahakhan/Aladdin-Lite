# Aladdin-Lite: Monte Carlo Stock Risk Estimator

A lightweight open-source version inspired by BlackRock's Aladdin — simulates future stock price paths using Monte Carlo simulation to estimate risk metrics like VaR, CVaR, and confidence intervals.

## 🚀 Features
- Fetch historical stock data from Yahoo Finance (`yfinance`)
- Compute daily returns and fit a normal model
- Monte Carlo simulate thousands of possible futures
- Compute Value at Risk (VaR), Conditional VaR, and Confidence Intervals
- Visualize simulated price paths and distributions
- Streamlit dashboard for interactive analysis

## 🧠 Setup

```bash
git clone https://github.com/YOUR_USERNAME/aladdin-lite.git
cd aladdin-lite
python -m venv .venv
source .venv/bin/activate    # (Windows: .venv\Scripts\activate)
pip install -r requirements.txt
