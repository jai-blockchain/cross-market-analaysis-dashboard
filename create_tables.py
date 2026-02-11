import sqlite3

# connect to database (this opens market_data.db)
conn = sqlite3.connect("database/market_data.db")

# cursor is used to run SQL commands
cursor = conn.cursor()

# 1. cryptocurrencies table
cursor.execute("DROP TABLE IF EXISTS cryptocurrencies")

cursor.execute("""

CREATE TABLE cryptocurrencies (

    id TEXT PRIMARY KEY,

    symbol TEXT,

    name TEXT,

    current_price REAL,

    market_cap INTEGER,

    market_cap_rank INTEGER,

    total_volume INTEGER,

    circulating_supply REAL,

    total_supply REAL,

    ath REAL,

    atl REAL,

    date DATE

)

""")

# 2. crypto_prices table
cursor.execute("""
CREATE TABLE IF NOT EXISTS crypto_prices (
    coin_id TEXT,
    date DATE,
    price_usd REAL
)
""")

# 3. oil_prices table
cursor.execute("""
CREATE TABLE IF NOT EXISTS oil_prices (
    date DATE PRIMARY KEY,
    price_usd REAL
)
""")

# 4. stock_prices table
cursor.execute("""
CREATE TABLE IF NOT EXISTS stock_prices (
    date DATE,
    open REAL,
    high REAL,
    low REAL,
    close REAL,
    volume INTEGER,
    ticker TEXT
)
""")

# save changes
conn.commit()

# close connection
conn.close()

print("All tables created successfully")