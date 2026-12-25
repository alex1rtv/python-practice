
import requests
import sqlite3


URL = "https://open.er-api.com/v6/latest/USD"

# get rates from internet site
def fetch_rates():
    print("Скачиваю курсы с сервера...")
    try:
        response = requests.get(URL, timeout=10)
        response.raise_for_status()
        data = response.json()
        return data["rates"]
    except requests.Timeout:
        print("Сервер не ответил вовремя")
        return None
    except requests.HTTPError as e:
        print(f"HTTP-ошибка: {e}")
        return None
    except requests.RequestException as e:
        print(f"Ошибка запроса: {e}")
        return None

rates = fetch_rates()
if rates is None:
    raise SystemExit("Не удалось получить курсы")


# create / use DB to save rates
conn = sqlite3.connect("rates.db")
cur = conn.cursor()

cur.execute("""
    CREATE TABLE IF NOT EXISTS rates (        
        currency TEXT PRIMARY KEY,
        rate REAL
    )
""")

cur.executemany(
    "INSERT OR REPLACE INTO rates (currency, rate) VALUES (?, ?)",
    list(rates.items()))
conn.commit()

cur.execute("SELECT COUNT(*) FROM rates")
count = cur.fetchone()[0]
print("Сохранено валют:", count)

cur.execute("""
            SELECT currency, rate FROM rates 
            WHERE currency IN ('EUR', 'ILS', 'RUB')
            """)
for currency, rate in cur.fetchall():
    print(f"{currency}: {rate}")
    
conn.close()































