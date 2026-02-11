import yfinance as yf
import sqlite3
import pandas as pd

# connect to database

conn = sqlite3.connect("database/market_data.db")

tickers = {

    "^GSPC": "S&P500",

    "^IXIC": "NASDAQ",

    "^NSEI": "NIFTY"

}

for ticker, name in tickers.items():

    df = yf.download(ticker, start="2020-01-01", end="2025-09-01")

    # clean dataframe

    df = df.reset_index()

    df = df[["Date", "Open", "High", "Low", "Close", "Volume"]]

    df["ticker"] = ticker

    # rename columns to match SQL table

    df.columns = ["date", "open", "high", "low", "close", "volume", "ticker"]

    # convert date properly

    df["date"] = pd.to_datetime(df["date"]).dt.date

    # insert directly into SQL

    df.to_sql("stock_prices", conn, if_exists="append", index=False)

conn.close()

print("Stock prices inserted successfully")