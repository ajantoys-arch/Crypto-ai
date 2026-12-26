
import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go

st.set_page_config(
    page_title="Crypto AI Analyst",
    page_icon="₿",
    layout="wide"
)

st.title("₿ Crypto AI Analyst")
st.caption("Professional Cryptocurrency Market Intelligence")

st.info(
    "Educational demo: simulated cryptocurrency prices. "
    "Not live market data or investment predictions."
)

# Simulated educational market data
np.random.seed(42)

coins = {
    "Bitcoin": 95000,
    "Ethereum": 3200,
    "Solana": 180,
    "XRP": 2.2,
    "Dogecoin": 0.15
}

st.subheader("Market Overview")

columns = st.columns(3)

for i, (coin, price) in enumerate(coins.items()):
    change = np.random.uniform(-3, 3)
    with columns[i % 3]:
        st.metric(
            coin,
            f"${price:,.2f}",
            f"{change:+.2f}%"
        )

st.divider()

st.subheader("Simulated Price History")

selected_coin = st.selectbox(
    "Choose cryptocurrency",
    list(coins.keys())
)

base_price = coins[selected_coin]

changes = np.random.normal(0.0005, 0.015, 100)
prices = base_price * np.cumprod(1 + changes)

chart = go.Figure()

chart.add_trace(go.Scatter(
    y=prices,
    mode="lines",
    name=selected_coin
))

chart.update_layout(
    title=f"{selected_coin} - Simulated Price Chart",
    xaxis_title="Sample period",
    yaxis_title="Simulated price (USD)",
    template="plotly_dark"
)

st.plotly_chart(chart, use_container_width=True)

st.divider()

st.subheader("AI Analysis Module")

st.write(
    "Our future AI engine will study market trends, "
    "historical patterns, volatility and prediction accuracy."
)

st.warning(
    "AI predictions are uncertain. This demonstration "
    "does not generate real trading signals."
)

st.success("Crypto AI dashboard initialized successfully!")
