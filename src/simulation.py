"""
=========================================================
PORTFOLIO SIMULATION MODULE
=========================================================
Handles:
- random portfolio generation (Dirichlet sampling)
- Monte Carlo simulation of portfolios
=========================================================
"""

import numpy as np
import pandas as pd
from risk import value_at_risk, conditional_value_at_risk


def simulate_random_portfolios(
    n_portfolios,
    expected_returns,
    cov_matrix,
    simple_returns,
    n_assets,
    risk_free_rate,
    alpha):
    """
    Simulate random portfolios and compute return/risk pairs.
    """

    weights = np.random.dirichlet(
        np.ones(n_assets) * 0.7,
        size=n_portfolios
    )

    results = []

    for w in weights:
        port_return = w @ expected_returns
        port_std = np.sqrt(w.T @ cov_matrix @ w)
        sharpe_ratio = (port_return - risk_free_rate)/port_std
        var_95 = value_at_risk(simple_returns, w, alpha)
        cvar_95 = conditional_value_at_risk(simple_returns, w, alpha)
        
        

        results.append([w, port_return, port_std, sharpe_ratio, var_95, var_95])

    return pd.DataFrame(
        results,
        columns=["Weights", "Returns", "Standard Deviation", "Sharpe", "VaR", "CVaR"]
    )