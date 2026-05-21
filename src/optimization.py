"""
=========================================================
PORTFOLIO OPTIMIZATION MODULE
=========================================================
Handles:
- generic optimizer engine
=========================================================
"""

import numpy as np
from scipy.optimize import minimize
from risk import cvar_objective

def optimize_cvar(
    returns,
    alpha=0.05
):
    """
    Optimize portfolio weights
    by minimizing CVaR
    
    """

    n_assets = returns.shape[1]

    initial_weights = (
        np.ones(n_assets)
        / n_assets
    )

    bounds = tuple(
        (0, 1)
        for _ in range(n_assets)
    )

    constraints = (
        {
            'type': 'eq',
            'fun': lambda w: np.sum(w) - 1
        },
    )

    result = minimize(
        cvar_objective,
        x0=initial_weights,
        args=(returns, alpha),
        method='SLSQP',
        bounds=bounds,
        constraints=constraints
    )

    return result
