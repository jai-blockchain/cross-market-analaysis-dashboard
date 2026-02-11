import sqlite3

# connect to database

conn = sqlite3.connect("database/market_data.db")

cursor = conn.cursor()

print("Connected to database successfully")



# will ask the in pdf que find top 3 cryptocurrencies by marketcap rank

cursor.execute("""

SELECT id, symbol, name, market_cap_rank

FROM cryptocurrencies

ORDER BY market_cap_rank

LIMIT 3

""")

rows = cursor.fetchall()

print("\nTop 3 Cryptocurrencies:")

for row in rows:

    print(row)


    #q2) find the highest daily price of bitcoin

    cursor.execute("""

SELECT MAX(price_usd)

FROM crypto_prices


WHERE coin_id = 'bitcoin'

""")

result = cursor.fetchone()

print("\nHighest Bitcoin Price:", result[0])



#q3)  coins that are within 10% of their all time high (ATH)

cursor.execute("""

SELECT coin_id, AVG(price_usd) AS avg_price

FROM crypto_prices

GROUP BY coin_id

ORDER BY avg_price DESC

LIMIT 1

""")

row = cursor.fetchone()

print("\nCoin with highest average price:", row)



# q4) avg market cap rank of coins with high trading vloums?


cursor.execute("""

SELECT AVG(market_cap_rank)

FROM cryptocurrencies

WHERE market_cap_rank <= 10

""")

result = cursor.fetchone()

print("\nAverage market cap rank (Top 10 coins):", result[0])



#part B (OIL QUERIES):
#q1) Highest oil price in last 5 years

cursor.execute("""

SELECT MAX(price_usd)

FROM oil_prices

WHERE date >= '2020-01-01'

""")

print("\nHighest Oil Price (last 5 years):", cursor.fetchone()[0])

#q2) Avg oil parice per year

cursor.execute("""

SELECT SUBSTR(date, 1, 4) AS year, AVG(price_usd)

FROM oil_prices

GROUP BY year

ORDER BY year

""")

rows = cursor.fetchall()

print("\nAverage Oil Price Per Year:")

for row in rows:

    print(row)


    #PART C (STOCK QUERIES)
    #Q1) Highest closing price for NASDAQ?


    cursor.execute("""

SELECT MAX(close)

FROM stock_prices

WHERE ticker = '^IXIC'

""")

print("\nHighest NASDAQ Close:", cursor.fetchone()[0])

#q2) TOP 5 most volatile days (high-low) for s&p 500?

cursor.execute("""

SELECT date, (high - low) AS volatility

FROM stock_prices

WHERE ticker = '^GSPC'

ORDER BY volatility DESC

LIMIT 5

""")

rows = cursor.fetchall()

print("\nTop 5 Volatile Days (S&P 500):")

for row in rows:

    print(row)


    #PART D ( JOINED QUERIES)
    #Q1) COMPARE BTC AND OIL AVG PRICE IN 2024?

    cursor.execute("""

SELECT 

    AVG(c.price_usd) AS avg_btc_price,

    AVG(o.price_usd) AS avg_oil_price

FROM crypto_prices c

JOIN oil_prices o

ON c.date = o.date

WHERE c.coin_id = 'bitcoin'

AND c.date BETWEEN '2024-01-01' AND '2024-12-31'

""")

result = cursor.fetchone()

print("\nBitcoin vs Oil (2024 Avg):", result)

conn.close()