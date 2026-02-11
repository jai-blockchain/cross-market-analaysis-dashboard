import pandas as pd

import sqlite3

# connect to database

conn = sqlite3.connect("database/market_data.db")

cursor = conn.cursor()

# oil prices CSV URL

url = "https://raw.githubusercontent.com/datasets/oil-prices/main/data/wti-daily.csv"

# read CSV

df = pd.read_csv(url)

# rename columns for clarity

df.columns = ["date", "price_usd"]

# insert data row by row

for index, row in df.iterrows():

    cursor.execute("""

    INSERT OR IGNORE INTO oil_prices (date, price_usd)

    VALUES (?, ?)

    """, (row["date"], row["price_usd"]))

conn.commit()

conn.close()

print("Oil prices inserted successfully")