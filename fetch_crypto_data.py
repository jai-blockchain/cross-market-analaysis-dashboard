import requests

import sqlite3

# connect to database

conn = sqlite3.connect("database/market_data.db")

cursor = conn.cursor()

# CoinGecko API URL

url = "https://api.coingecko.com/api/v3/coins/markets"

params = {

    "vs_currency": "usd",

    "order": "market_cap_desc",

    "per_page": 5,

    "page": 1,

    "sparkline": False

}

# fetch data from API

response = requests.get(url, params=params)

coins = response.json()

# insert data into table

for coin in coins:

    try:

        cursor.execute("""

INSERT INTO cryptocurrencies (

    id, symbol, name, current_price, market_cap,

    market_cap_rank, total_volume, circulating_supply,

    total_supply, ath, atl, date

)

VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)

""", (

    coin["id"],

    coin["symbol"],

    coin["name"],

    coin["current_price"],

    coin["market_cap"],

    coin["market_cap_rank"],

    coin["total_volume"],

    coin.get("circulating_supply"),

    coin.get("total_supply"),

    coin["ath"],

    coin["atl"],

    coin["last_updated"][:10]

))
    except:

        # ignore duplicates

        pass

conn.commit()

conn.close()

print("Crypto data fetched and inserted")