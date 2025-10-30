import numpy as np

def compute_metrics(sim_results, start_price):
    """
    Compute risk metrics from simulation results.
    """
    ending_prices = sim_results[-1, :]
    expected_price = np.mean(ending_prices)
    ci_5, ci_95 = np.percentile(ending_prices, [5, 95])
    var_95 = start_price - ci_5
    cvar_95 = start_price - np.mean(ending_prices[ending_prices <= ci_5])

    return {
        "Expected Price": expected_price,
        "CI (5%)": ci_5,
        "CI (95%)": ci_95,
        "VaR 95%": var_95,
        "CVaR 95%": cvar_95
    }
