
import sqlite3

##conn = sqlite3.connect("shop.db")
##cur = conn.cursor()
##
##cur.execute("""
##    CREATE TABLE IF NOT EXISTS products (
##        id INTEGER PRIMARY KEY AUTOINCREMENT,
##        name TEXT,
##        price REAL
##    )
##""")
##
##cur.execute("INSERT INTO products (name, price) VALUES (?, ?)", ("apple", 10.5))
##cur.execute("INSERT INTO products (name, price) VALUES (?, ?)", ("bread", 5))
###conn.commit()
##
##cur.execute("SELECT id, name, price FROM products")
##rows = cur.fetchall()
##for row in rows:
##    print(row)
##
##conn.close()


##########

## import sqlite3

conn = sqlite3.connect("rates.db")
cur = conn.cursor()

cur.execute("""
    CREATE TABLE IF NOT EXISTS rates (
        currency TEXT PRIMARY KEY,
        rate REAL
    )
""")

data = [("EUR", 0.93), ("ILS", 3.3), ("RUB", 82.5)]

for currency, rate in data:
    cur.execute(
        "INSERT OR REPLACE INTO rates (currency, rate) VALUES (?, ?)",
        (currency, rate),
    )

conn.commit()

cur.execute("SELECT currency, rate FROM rates")
rows = cur.fetchall()

for currency, rate in rows:
    print(f"{currency}: {rate}")

conn.close()
