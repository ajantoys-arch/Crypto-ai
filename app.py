
import streamlit as st
import pandas as pd
import requests
from datetime import datetime, timezone

st.set_page_config(
    page_title="Crypto AI Analyst",
    page_icon="₿",
    layout="wide"
)

API_URL = "https://api.coinpaprika.com/v1/tickers"

st.title("₿ Crypto AI Analyst")
st.caption("Global Cryptocurrency Market Intelligence")

st.info(
    "Educational market research dashboard. "
    "Prices are market-data estimates and may be delayed. "
    "No investment recommendations."
)

@st.cache_data(ttl=600)
def get_market_data():
    response = requests.get(
        API_URL,
        params={"quotes": "USD"},
        timeout=30
    )
    response.raise_for_status()
    return response.json()

try:
    with st.spinner("Loading cryptocurrency market data..."):
        data = get_market_data()

    coins = []

    for coin in data:
        usd = coin.get("quotes", {}).get("USD", {})

        if not usd or not coin.get("rank"):
            continue

        coins.append({
            "Rank": coin.get("rank"),
            "Name": coin.get("name"),
            "Symbol": coin.get("symbol"),
            "Price USD": usd.get("price"),
            "24h Change %": usd.get("percent_change_24h"),
            "24h Volume USD": usd.get("volume_24h"),
            "Market Cap USD": usd.get("market_cap"),
            "Last Updated": coin.get("last_updated")
        })

    df = pd.DataFrame(coins)

    df = df.sort_values("Rank").head(100)

    st.success(f"Loaded {len(df)} cryptocurrency records")

    st.caption(
        "Source: CoinPaprika API | "
        "Data retrieval time: " +
        datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    )

    st.subheader("Global Market Overview")

    col1, col2, col3 = st.columns(3)

    col1.metric("Cryptocurrencies loaded", len(df))

    col2.metric(
        "Average 24h change",
        f"{df['24h Change %'].mean():.2f}%"
    )

    col3.metric(
        "Total displayed market cap",
        f"${df['Market Cap USD'].sum():,.0f}"
    )

    st.divider()

    st.subheader("Top 100 Cryptocurrencies")

    search = st.text_input("Search by name or symbol")

    if search:
        display = df[
            df["Name"].str.contains(search, case=False, na=False) |
            df["Symbol"].str.contains(search, case=False, na=False)
        ]
    else:
        display = df

    st.dataframe(
        display,
        use_container_width=True,
        hide_index=True,
        column_config={
            "Price USD": st.column_config.NumberColumn(
                format="$%.6f"
            ),
            "24h Change %": st.column_config.NumberColumn(
                format="%.2f%%"
            ),
            "24h Volume USD": st.column_config.NumberColumn(
                format="$%.0f"
            ),
            "Market Cap USD": st.column_config.NumberColumn(
                format="$%.0f"
            )
        }
    )

    st.divider()

    st.subheader("Cryptocurrency Data Explorer")

    selected = st.selectbox(
        "Select cryptocurrency",
        df["Name"].tolist()
    )

    coin = df[df["Name"] == selected].iloc[0]

    a, b, c = st.columns(3)

    a.metric("Price", f"${coin['Price USD']:,.6f}")

    b.metric(
        "24-hour change",
        f"{coin['24h Change %']:.2f}%"
    )

    c.metric(
        "24-hour volume",
        f"${coin['24h Volume USD']:,.0f}"
    )

    st.subheader("Research Notes")

    st.write(
        "This dashboard provides descriptive market information. "
        "Price changes and trading volume do not predict future returns."
    )

    st.caption(
        "Market data provided by CoinPaprika. "
        "Personal-use API integration."
    )

    st.caption(
        "Refresh interval: approximately 10 minutes. "
        "Use the refresh button to request updated data."
    )

    if st.button("Refresh market data"):
        get_market_data.clear()
        st.rerun()

except requests.RequestException as error:
    st.error("Unable to retrieve market data.")
    st.caption(f"Connection information: {error}")

except Exception as error:
    st.error("Something went wrong while processing market data.")
    st.caption(str(error))
