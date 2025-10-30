import yfinance as yf
import pandas as pd
import os

def fetch_and_save(ticker, start="2018-01-01", end="2025-01-01"):
    print(f">> Fetching data for {ticker} from {start} to {end} ...")
    df = yf.download(ticker, start=start, end=end)
    df.reset_index(inplace=True)
    
    os.makedirs("data", exist_ok=True)
    path = f"data/{ticker}.csv"

    # Safely overwrite the file if it exists
    try:
        df.to_csv(path, index=False)
        print(f"Data saved to {path}")
    except PermissionError:
        print(f"⚠️ File {path} is open or locked. Close it and try again.")
        return None
    
    return path
