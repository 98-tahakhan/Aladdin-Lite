import numpy as np

def run_simulation(start_price, mu, sigma, days=252, sims=1000, seed=42):
    """
    Monte Carlo simulation of stock prices assuming normal daily returns.
    """
    np.random.seed(seed)
    results = np.zeros((days, sims))

    for i in range(sims):
        daily_returns = np.random.normal(mu, sigma, days)
        price_series = [start_price]
        for r in daily_returns:
            price_series.append(price_series[-1] * (1 + r))
        results[:, i] = price_series[1:]

    return results
