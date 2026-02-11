import streamlit as st

import sqlite3

import pandas as pd

from datetime import date

# -------------------------------

# Database Connection

# -------------------------------

conn = sqlite3.connect("database/market_data.db", check_same_thread=False)

st.set_page_config(layout="wide")

st.title("📊 Cross Market Analysis Dashboard")

# -------------------------------

# Sidebar Navigation

# -------------------------------

page = st.sidebar.radio(

    "Navigation",

    ["Market Overview", "SQL Query Runner", "Top 5 Crypto Analysis"]

)

# ===============================

# PAGE 1 - MARKET OVERVIEW

# ===============================

if page == "Market Overview":

    st.header("📅 Filters & Data Exploration")

    start_date = st.date_input("Start Date", date(2024, 1, 1))

    end_date = st.date_input("End Date", date.today())

    # ---- Bitcoin Average ----

    btc_query = f"""

        SELECT AVG(price_usd) as avg_price

        FROM crypto_prices

        WHERE coin_id='bitcoin'

        AND date BETWEEN '{start_date}' AND '{end_date}'

    """

    btc_avg = pd.read_sql_query(btc_query, conn)

    # ---- Oil Average ----

    oil_query = f"""

        SELECT AVG(price_usd) as avg_price

        FROM oil_prices

        WHERE date BETWEEN '{start_date}' AND '{end_date}'

    """

    oil_avg = pd.read_sql_query(oil_query, conn)

    # ---- S&P 500 Average ----

    sp_query = f"""

        SELECT AVG(close) as avg_price

        FROM stock_prices

        WHERE ticker='^GSPC'

        AND date BETWEEN '{start_date}' AND '{end_date}'

    """

    sp_avg = pd.read_sql_query(sp_query, conn)

    # ---- NIFTY Average ----

    nifty_query = f"""

        SELECT AVG(close) as avg_price

        FROM stock_prices

        WHERE ticker='^NSEI'

        AND date BETWEEN '{start_date}' AND '{end_date}'

    """

    nifty_avg = pd.read_sql_query(nifty_query, conn)

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Bitcoin Avg", round(btc_avg.iloc[0][0] or 0, 2))

    col2.metric("Oil Avg", round(oil_avg.iloc[0][0] or 0, 2))

    col3.metric("S&P 500 Avg", round(sp_avg.iloc[0][0] or 0, 2))

    col4.metric("NIFTY Avg", round(nifty_avg.iloc[0][0] or 0, 2))

    # ---- Daily Market Snapshot ----

    st.subheader("📌 Daily Market Snapshot")

    snapshot_query = f"""

        SELECT 

            c.date,

            c.price_usd as bitcoin_price,

            o.price_usd as oil_price,

            s.close as sp500_close,

            n.close as nifty_close

        FROM crypto_prices c

        LEFT JOIN oil_prices o ON c.date = o.date

        LEFT JOIN stock_prices s ON c.date = s.date AND s.ticker='^GSPC'

        LEFT JOIN stock_prices n ON c.date = n.date AND n.ticker='^NSEI'

        WHERE c.coin_id='bitcoin'

        AND c.date BETWEEN '{start_date}' AND '{end_date}'

        ORDER BY c.date DESC

        LIMIT 10

    """

    snapshot_df = pd.read_sql_query(snapshot_query, conn)

    st.dataframe(snapshot_df)

# ===============================

# PAGE 2 - SQL QUERY RUNNER

# ===============================

elif page == "SQL Query Runner":

    st.header("🧮 SQL Query Runner")

    queries = {

        "Top 3 Cryptos by Market Cap":

            "SELECT name, market_cap FROM cryptocurrencies ORDER BY market_cap DESC LIMIT 3",

        "Bitcoin Highest Price (1 Year)":

            """SELECT MAX(price_usd) 

               FROM crypto_prices 

               WHERE coin_id='bitcoin'""",

        "Ethereum Avg Price (1 Year)":

            """SELECT AVG(price_usd) 

               FROM crypto_prices 

               WHERE coin_id='ethereum'"""

    }

    selected_query = st.selectbox("Select Query", list(queries.keys()))

    if st.button("Run Query"):

        result = pd.read_sql_query(queries[selected_query], conn)

        st.success("Query Executed Successfully!")

        st.dataframe(result)

# ===============================

# PAGE 3 - TOP 5 CRYPTO ANALYSIS

# ===============================

elif page == "Top 5 Crypto Analysis":

    st.header("🔥 Top Crypto Analysis")

    crypto_list_query = """

        SELECT DISTINCT coin_id 

        FROM crypto_prices

        LIMIT 5

    """

    crypto_list = pd.read_sql_query(crypto_list_query, conn)

    selected_crypto = st.selectbox("Select Cryptocurrency", crypto_list["coin_id"])

    start_date = st.date_input("Start Date", date(2024, 1, 1))

    end_date = st.date_input("End Date", date.today())

    trend_query = f"""

        SELECT date, price_usd

        FROM crypto_prices

        WHERE coin_id='{selected_crypto}'

        AND date BETWEEN '{start_date}' AND '{end_date}'

        ORDER BY date

    """

    trend_df = pd.read_sql_query(trend_query, conn)

    if not trend_df.empty:

        trend_df["date"] = pd.to_datetime(trend_df["date"])

        trend_df.set_index("date", inplace=True)

        st.line_chart(trend_df["price_usd"])

        st.dataframe(trend_df)

    else:

        st.warning("No data available for selected range.")

# -------------------------------

conn.close()