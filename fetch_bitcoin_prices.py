import requests

import sqlite3

from datetime import datetime

# Connect to database

conn = sqlite3.connect("database/market_data.db")

cursor = conn.cursor()

# Coins to fetch

coins = ["bitcoin", "ethereum"]

# Parameters

params = {

    "vs_currency": "usd",

    "days": 365

}

for coin in coins:

    print(f"Fetching data for {coin}...")

    url = f"https://api.coingecko.com/api/v3/coins/{coin}/market_chart"

    response = requests.get(url, params=params)

    data = response.json()

    prices = data["prices"]

    for item in prices:

        timestamp = item[0] / 1000

        price = item[1]

        date = datetime.fromtimestamp(timestamp).date()

        cursor.execute("""

        INSERT OR IGNORE INTO crypto_prices (coin_id, date, price_usd)

        VALUES (?, ?, ?)

        """, (coin, date, price))

    print(f"{coin} daily prices inserted successfully!")

conn.commit()

conn.close()

print("All crypto prices inserted successfully!")