import yfinance as yf
import pandas as pd

def fetch_and_save(ticker, start, end, path):
    df = yf.download(ticker, start=start, end=end)
    df.to_csv(path)
    return df

# Example usage:
# fetch_and_save('AAPL', '2018-01-01', '2025-01-01', 'data/AAPL.csv')
