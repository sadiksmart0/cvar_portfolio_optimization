# CVaR Portfolio Optimization

A quantitative finance project implementing portfolio risk management and downside risk optimization using Value at Risk (VaR) and Conditional Value at Risk (CVaR).

This project focuses on tail-risk analysis and portfolio protection by optimizing portfolio allocations to minimize extreme downside losses under historical market conditions.

The project is structured as a modular quantitative research repository following professional Python engineering and financial risk modeling practices.

---

## Project Overview

Traditional Modern Portfolio Theory (MPT) measures risk using portfolio variance and volatility.

However, volatility does not fully capture extreme downside events and tail-risk exposure.

This project explores:

- Portfolio loss distributions
- Value at Risk (VaR)
- Conditional Value at Risk (CVaR)
- Tail-risk minimization
- Downside portfolio optimization
- Historical risk estimation

Using historical market data, the system:

- Downloads financial market data
- Computes portfolio return series
- Measures portfolio downside risk
- Estimates VaR and CVaR thresholds
- Optimizes portfolio allocations using CVaR minimization
- Visualizes portfolio loss distributions and tail-risk exposure

---

## Features

- Historical market data retrieval with `yfinance`
- Portfolio return computation
- Value at Risk (VaR) estimation
- Conditional Value at Risk (CVaR) estimation
- CVaR portfolio optimization
- Tail-risk minimization
- Profit & Loss (P&L) distribution analysis
- VaR and CVaR visualization
- Professional modular code structure

---

## Technologies Used

- Python
- NumPy
- Pandas
- Matplotlib
- SciPy
- yFinance

---

## Mathematical Concepts

This project implements several important quantitative finance and risk management concepts.

### Portfolio Returns

\[
R_p = w^T r
\]

Where:

- \(w\) = portfolio weights
- \(r\) = asset return vector

---

### Value at Risk (VaR)

VaR estimates the maximum expected portfolio loss at a given confidence level.

\[
VaR_{\alpha}(L) = Quantile_{\alpha}(L)
\]

---

### Conditional Value at Risk (CVaR)

CVaR measures the expected loss beyond the VaR threshold.

\[
CVaR_{\alpha}(L) = E[L \mid L \geq VaR_{\alpha}]
\]

---

### Optimization Objective

- Minimize Conditional Value at Risk (CVaR)
- Reduce tail-risk exposure
- Improve downside protection

---

## Project Structure

```text
cvar_portfolio_optimization/
│
├── notebooks/
│   └── CVaR_Portfolio_Optimization.ipynb
│
├── src/
│   ├── __init__.py
│   ├── data.py
│   ├── metrics.py
│   ├── optimization.py
│   ├── risk.py
│   └── visualization.py
│
├── pyproject.toml
├── requirements.txt
└── README.md
```

---

## Example Visualization

The project visualizes:

- Portfolio profit & loss distributions
- Value at Risk threshold
- Conditional Value at Risk threshold
- Tail-risk exposure
- Portfolio downside-risk behavior

---

## Installation

Clone the repository:

```bash
git clone https://github.com/sadiksmart0/cvar_portfolio_optimization.git
```

Move into the project directory:

```bash
cd cvar_portfolio_optimization
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Install the package in editable mode:

```bash
pip install -e .
```

---

## Running the Notebook

Launch Jupyter Notebook:

```bash
jupyter notebook
```

Open:

```text
notebooks/CVaR_Portfolio_Optimization.ipynb
```

---

## Future Improvements

Potential future enhancements include:

- Monte Carlo CVaR simulation
- Parametric VaR models
- Historical simulation stress testing
- Expected Shortfall optimization
- GARCH volatility forecasting
- Regime-switching risk models
- Black-Litterman portfolio integration
- Portfolio drawdown optimization
- Streamlit dashboard deployment

---

## Key Learning Outcomes

This project demonstrates:

- Quantitative risk management
- Tail-risk modeling
- Portfolio optimization techniques
- Historical simulation methods
- Numerical optimization using SciPy
- Financial data analysis
- Scientific Python programming
- Modular software engineering practices

---

## Author

Abubakar Muktar

Master's in Data Science & Analytics  
Background in Computer Science, Quantitative Finance, and Portfolio Optimization

---

## License

This project is licensed under the MIT License.