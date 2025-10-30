import argparse
import streamlit as st
import pandas as pd
from src.fetch_data import fetch_and_save
from src.prepare import load_and_prepare
from src.montecarlo_simulator import run_simulation
from src.risk_metrics import compute_metrics
from src.visualize import plot_simulation, plot_distribution

def main_cli():
    parser = argparse.ArgumentParser()
    parser.add_argument("--ticker", required=True)
    parser.add_argument("--start", default="2018-01-01")
    parser.add_argument("--end", default="2025-01-01")
    parser.add_argument("--days", type=int, default=252)
    parser.add_argument("--sims", type=int, default=1000)
    args = parser.parse_args()

    df = fetch_and_save(args.ticker, args.start, args.end)
    df, mu, sigma = load_and_prepare(f"data/{args.ticker}.csv")

    start_price = df["Close"].iloc[-1]
    results = run_simulation(start_price, mu, sigma, days=args.days, sims=args.sims)
    metrics = compute_metrics(results, start_price)

    print("\n--- Risk Report ---")
    for k, v in metrics.items():
        print(f"{k}: {v:.2f}")

    plot_simulation(results, start_price, args.ticker)
    plot_distribution(results, args.ticker)

def main_streamlit():
    st.title("📈 Aladdin-Lite: Monte Carlo Stock Risk Estimator")
    ticker = st.text_input("Enter Stock Ticker", "AAPL")
    start_date = st.date_input("Start Date", pd.to_datetime("2018-01-01"))
    end_date = st.date_input("End Date", pd.to_datetime("2025-01-01"))
    sims = st.slider("Number of Simulations", 100, 5000, 1000)
    days = st.slider("Days to Simulate", 50, 1000, 252)

    if st.button("Run Simulation"):
        with st.spinner("Fetching and Simulating..."):
            df = fetch_and_save(ticker, str(start_date), str(end_date))
            df, mu, sigma = load_and_prepare(f"data/{ticker}.csv")
            start_price = df["Close"].iloc[-1]
            results = run_simulation(start_price, mu, sigma, days=days, sims=sims)
            metrics = compute_metrics(results, start_price)

            st.subheader("Risk Metrics")
            st.write(metrics)
            st.subheader("Simulated Paths")
            sim_fig = plot_simulation(results, start_price, ticker)
            st.pyplot(sim_fig)

            st.subheader("Distribution")
            dist_fig = plot_distribution(results)
            st.pyplot(dist_fig)

if __name__ == "__main__":
    import sys
    # Detect if the file is being run with Streamlit
    if any("streamlit" in arg.lower() for arg in sys.argv[0:1]):
        main_streamlit()
    else:
        # If you run: python app.py --ticker AAPL
        # It will go here
        if len(sys.argv) > 1:
            main_cli()
        else:
            # Default to streamlit mode when using "streamlit run app.py"
            main_streamlit()

