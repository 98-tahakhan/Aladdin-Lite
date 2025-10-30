# 📈 Aladdin-Lite: Monte Carlo Stock Risk Estimator

> A lightweight, open-source version inspired by BlackRock’s Aladdin — built using **Python, Streamlit, and Monte Carlo Simulation** to estimate stock risk and forecast future price distributions.

---

## 🚀 Demo

Run it locally:
```bash
streamlit run app.py

🎯 Features

🧠 Monte Carlo Simulation for stock price forecasting

📊 Risk metrics including VaR, CVaR, and expected return

🌐 Interactive Streamlit Dashboard

📅 Adjustable simulation days and number of runs

🪙 Fetches real-time historical data using yfinance

📈 Visualizes price paths and probability distributions

Project Structure
Aladdin-Lite/
│
├── app.py                        # Streamlit & CLI entry point
├── data/                         # Saved stock data
├── src/
│   ├── fetch_data.py             # Fetch stock data from Yahoo Finance
│   ├── prepare.py                # Prepare returns, compute mean & std
│   ├── montecarlo_simulator.py   # Run Monte Carlo simulations
│   ├── risk_metrics.py           # Calculate risk metrics (VaR, CVaR, etc.)
│   └── visualize.py              # Plot graphs and distributions
│
└── requirements.txt              # Dependencies list

📦 Installation

Clone the repository:

git clone https://github.com/<your-username>/Aladdin-Lite.git
cd Aladdin-Lite


Install dependencies:

pip install -r requirements.txt


Run the app:

streamlit run app.py

📘 Example

Example CLI usage:

python app.py --ticker AAPL --start 2018-01-01 --end 2025-01-01 --days 252 --sims 1000

📊 Outputs

Risk Metrics Table
Shows Expected Return, Volatility, VaR, and CVaR.
Simulated Price Paths
Monte Carlo generated stock price trajectories.
Distribution Plot
Probability distribution of simulated final prices.

🛠️ Tech Stack

Python 3.10+
Streamlit
Pandas, NumPy, Matplotlib
yfinance
argparse

🧠 Future Improvements

Add portfolio-level risk simulation
Integrate machine learning-based volatility estimation
Deploy online via Hugging Face Spaces

👨‍💻 Author

Taha Khan
💼 Computer Science Student | Aspiring AI Engineer

🌟 Star the Repo

If you like this project, please ⭐ the repo — it helps others discover it!