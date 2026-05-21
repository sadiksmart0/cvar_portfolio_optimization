"""
=========================================================
RISK ANALYSIS MODULE
=========================================================
Handles:
- portfolio return series construction
- Value at Risk (VaR) computation
- Conditional Value at Risk (CVaR) computation
- downside risk optimization objectives
- tail-risk analysis
=========================================================
"""

import numpy as np
from scipy.optimize import minimize


def portfolio_returns(weights, returns):
    """
    Compute portfolio return series.

    """

    return returns @ weights


def value_at_risk(
    returns,
    weights,
    alpha=0.05
):
    """
    Compute portfolio Value at Risk (VaR).

    """

    portfolio_ret = portfolio_returns(
        weights,
        returns
    )

    losses = -portfolio_ret

    return np.quantile(
        losses,
        1 - alpha
    )


def conditional_value_at_risk(
    returns,
    weights,
    alpha=0.05
):
    """
    Compute Conditional Value at Risk (CVaR).

    """

    portfolio_ret = portfolio_returns(
        weights,
        returns
    )

    losses = -portfolio_ret

    var_threshold = np.quantile(
        losses,
        1 - alpha
    )

    tail_losses = losses[
        losses >= var_threshold
    ]

    return np.mean(tail_losses)


def cvar_objective(
    weights,
    returns,
    alpha=0.05
):
    """
    Objective function for CVaR minimization.

    """

    return conditional_value_at_risk(
        returns,
        weights,
        alpha
    )


