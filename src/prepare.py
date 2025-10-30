import pandas as pd

def load_and_prepare(path):
    df = pd.read_csv(path)

    # Ensure numeric data
    df['Close'] = pd.to_numeric(df['Close'], errors='coerce')

    # Drop rows with invalid or missing Close prices
    df.dropna(subset=['Close'], inplace=True)

    # Calculate returns
    df['Return'] = df['Close'].pct_change()

    mu = df['Return'].mean()
    sigma = df['Return'].std()

    return df, mu, sigma
