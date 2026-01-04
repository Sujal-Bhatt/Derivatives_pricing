## Derivatives Pricing Dashboard

An interactive Streamlit application for pricing and analyzing European options using
analytical and simulation-based methods.  
The project integrates option pricing, risk sensitivities (Greeks), hedging intuition,
and implied volatility analysis into a single dashboard.

---

## Project Overview

This dashboard allows users to explore how option prices and risks behave under
different market conditions. It compares analytical pricing with numerical simulation,
visualizes key risk measures, and demonstrates fundamental derivatives concepts
used in practice by traders and risk managers.

---

## Purpose of the Project

This project was built to develop a practical understanding of derivatives pricing
and risk management by connecting theory with hands-on implementation.

The emphasis is on **intuition, structure, and correctness**, rather than
production-level complexity.

---

## Concepts Implemented

- Black–Scholes option pricing
- Monte Carlo simulation under geometric Brownian motion
- Option Greeks (Delta, Gamma, Vega, Theta)
- Delta hedging intuition and hedging error
- Implied volatility estimation
- Volatility smile visualization
- Scenario-based stress testing

---

## Dashboard Features

### Pricing
- European Call and Put option pricing
- Model comparison: Black–Scholes vs Monte Carlo
- Real-time price updates via interactive controls

### Greeks
- Delta, Gamma, Vega, and Theta computation
- Delta vs underlying price visualization
- Intuition behind option risk sensitivities

### Simulation
- Monte Carlo simulation of terminal stock prices
- Terminal price distribution visualization
- One-step delta hedging P&L intuition

### Volatility
- Implied volatility calculation from observed market prices
- Volatility smile visualization across strikes

---

## Models Used

### Black–Scholes Model
- Closed-form analytical pricing model for European options
- Assumes lognormal asset prices, constant volatility, and constant risk-free rate
- Serves as a benchmark pricing model

### Monte Carlo Simulation
- Simulates terminal prices using geometric Brownian motion
- Estimates option value via discounted expected payoff
- Demonstrates numerical pricing techniques for derivatives

### Greeks
- **Delta** – Sensitivity of option price to the underlying  
- **Gamma** – Rate of change of delta  
- **Vega** – Sensitivity to volatility  
- **Theta** – Time decay of option value  

### Implied Volatility
- Volatility inferred by numerically inverting the Black–Scholes model
- Computed using a bisection method
- Used to illustrate volatility smile behavior

---

## Scenario Analysis

The dashboard supports basic stress scenarios:
- **Market Crash (-20%)** – Spot price shock
- **Volatility Spike (+50%)** – Volatility shock

These scenarios help visualize how option prices and risks respond to market stress.

---

## Repository Structure

derivatives-pricing-dashboard/
│
├── app.py # Complete Streamlit application
├── README.md # Project documentation
├── requirements.txt # Python dependencies
└── notebook/
└── derivatives_pricing.ipynb

---


## How to Run the Application

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Technology Stack

- Python
- NumPy
- SciPy
- Matplotlib
- Streamlit

## Disclaimer

This project is for educational purposes only.

The models implemented are simplified representations of financial concepts and are
not intended for real-world trading or risk management decisions.

Nothing in this project constitutes financial, investment, or trading advice.
Users should not rely on this project for making financial or investment decisions.
