import numpy as np
import streamlit as st
import matplotlib.pyplot as plt
from scipy.stats import norm

st.set_page_config(page_title="Derivatives Pricing Dashboard")


# Models

def bs_price(S, K, T, r, sigma, option="Call"):
    d1 = (np.log(S / K) + (r + 0.5 * sigma**2) * T) / (sigma * np.sqrt(T))
    d2 = d1 - sigma * np.sqrt(T)

    if option == "Call":
        return S * norm.cdf(d1) - K * np.exp(-r * T) * norm.cdf(d2)
    else:
        return K * np.exp(-r * T) * norm.cdf(-d2) - S * norm.cdf(-d1)

def greeks(S, K, T, r, sigma, option="Call"):
    d1 = (np.log(S / K) + (r + 0.5 * sigma**2) * T) / (sigma * np.sqrt(T))
    d2 = d1 - sigma * np.sqrt(T)

    delta = norm.cdf(d1) if option == "Call" else norm.cdf(d1) - 1
    gamma = norm.pdf(d1) / (S * sigma * np.sqrt(T))
    vega  = S * norm.pdf(d1) * np.sqrt(T)
    theta = (-S * norm.pdf(d1) * sigma / (2 * np.sqrt(T))
             - r * K * np.exp(-r * T) * norm.cdf(d2 if option=="Call" else -d2))
    return delta, gamma, vega, theta

@st.cache_data
def monte_carlo(S, K, T, r, sigma, sims=30000, option="Call"):
    Z = np.random.normal(0, 1, sims)
    ST = S * np.exp((r - 0.5 * sigma**2) * T + sigma * np.sqrt(T) * Z)

    if option == "Call":
        payoff = np.maximum(ST - K, 0)
    else:
        payoff = np.maximum(K - ST, 0)

    price = np.exp(-r * T) * payoff.mean()
    return price, ST

def implied_vol(price_mkt, S, K, T, r, option):
    low, high = 0.001, 3.0
    for _ in range(100):
        mid = (low + high) / 2
        p = bs_price(S, K, T, r, mid, option)
        if p > price_mkt:
            high = mid
        else:
            low = mid
    return mid


# Sidebar Inputs

st.sidebar.header("⚙ Inputs")

option = st.sidebar.radio("Option Type", ["Call", "Put"])
model  = st.sidebar.radio("Pricing Model", ["Black–Scholes", "Monte Carlo"])

scenario = st.sidebar.selectbox(
    "Scenario",
    ["Normal", "Market Crash (-20%)", "Volatility Spike (+50%)"]
)

S = st.sidebar.slider("Stock Price", 50.0, 150.0, 100.0)
K = st.sidebar.slider("Strike Price", 50.0, 150.0, 100.0)
T = st.sidebar.slider("Time to Expiry (Years)", 0.1, 2.0, 1.0)
r = st.sidebar.slider("Risk-Free Rate", 0.0, 0.1, 0.05)
sigma = st.sidebar.slider("Volatility", 0.05, 1.0, 0.2)

# Scenario adjustments

if scenario == "Market Crash (-20%)":
    S *= 0.8
if scenario == "Volatility Spike (+50%)":
    sigma *= 1.5


# Pricing

bs = bs_price(S, K, T, r, sigma, option)
mc, ST = monte_carlo(S, K, T, r, sigma, option=option)

price = bs if model == "Black–Scholes" else mc
delta, gamma, vega, theta = greeks(S, K, T, r, sigma, option)


# Layout Tabs

st.title("Derivatives Pricing Dashboard")

tab1, tab2, tab3, tab4 = st.tabs(
    ["Pricing", "Greeks", "Simulation", "Volatility"]
)

# ---------------- TAB 1 ----------------
with tab1:
    c1, c2, c3 = st.columns(3)
    c1.metric("Option Price", f"{price:.2f}")
    c2.metric("Black–Scholes", f"{bs:.2f}")
    c3.metric("Monte Carlo", f"{mc:.2f}")

# ---------------- TAB 2 ----------------   "Delta Vs Stock price" 
with tab2:    
    g1, g2, g3, g4 = st.columns(4)
    g1.metric("Delta", f"{delta:.3f}")
    g2.metric("Gamma", f"{gamma:.4f}")
    g3.metric("Vega", f"{vega:.2f}")
    g4.metric("Theta", f"{theta:.2f}")

    prices = np.linspace(0.7*S, 1.3*S, 100)
    deltas = [greeks(p, K, T, r, sigma, option)[0] for p in prices]

    fig, ax = plt.subplots()
    ax.plot(prices, deltas)
    ax.set_title("Delta vs Stock Price")
    ax.set_xlabel("Stock Price")
    ax.set_ylabel("Delta")
    st.pyplot(fig)
    plt.close(fig)

# ---------------- TAB 3 ---------------- "Monte Carlo Price Distribution"
with tab3:
    fig, ax = plt.subplots()
    ax.hist(ST, bins=50)
    ax.axvline(K, linestyle="--")
    ax.set_title("Monte Carlo Price Distribution")
    ax.set_xlabel("Terminal Stock Price")
    ax.set_ylabel("Frequency")

    st.pyplot(fig)
    plt.close(fig)

    # Delta Hedging (1-step intuition)
    hedge_pnl = delta * (ST - S) - (np.maximum(ST-K,0) if option=="Call" else np.maximum(K-ST,0))
    st.metric("Avg Hedging P&L", f"{hedge_pnl.mean():.2f}")

# ---------------- TAB 4 ---------------- "Implied Volatility"
with tab4:
    mkt_price = st.slider("Observed Market Price", 0.0, 30.0, float(bs))
    iv = implied_vol(mkt_price, S, K, T, r, option)
    st.metric("Implied Volatility", f"{iv:.2%}")

    strikes = np.linspace(0.8*K, 1.2*K, 10)
    ivs = [implied_vol(mkt_price, S, k, T, r, option) for k in strikes]

    fig, ax = plt.subplots()
    ax.plot(strikes, ivs, marker="o")
    ax.set_title("Volatility Smile")
    ax.set_xlabel("Strike")
    ax.set_ylabel("Implied Volatility")
    st.pyplot(fig)
    plt.close(fig)
