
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

# functions to work with SQLite

def save_rates(conn, rates):
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS rates (        
            currency TEXT PRIMARY KEY,
            rate REAL )
    """)
    cur.executemany(
        "INSERT OR REPLACE INTO rates (currency, rate) VALUES (?, ?)",
        list(rates.items()))
    conn.commit()

def get_rate(conn, currency):
    cur = conn.cursor()
    cur.execute("SELECT rate FROM rates WHERE currency = ?", (currency,))
    row = cur.fetchone()
    if row is None:
        return None
    return row[0]

def update_rate(conn, currency, new_rate):
    cur = conn.cursor()
    cur.execute("UPDATE rates SET rate = ? WHERE currency = ?",
                (new_rate, currency))
    conn.commit()
    return cur.rowcount

def delete_rate(conn, currency):
    cur = conn.cursor()
    cur.execute("DELETE FROM rates WHERE currency = ?", (currency,))
    conn.commit()
    return cur.rowcount


# main program

rates = fetch_rates()
if rates is None:
    raise SystemExit("Не удалось получить курсы")

# create / use DB to save rates
conn = sqlite3.connect("rates.db")
save_rates(conn, rates)

while True:    
    currency = input("Введите код валюты: ").strip().upper()
    if currency == "Q":
        break
    if currency == "":
        continue
    rate = get_rate(conn, currency)
    if rate is not None:
        print(f"1 USD = {rate} {currency}")
    else:
        print(f"Валюта {currency} не найдена")


# checks
count = update_rate(conn, "EUR", 1.0)
print("Обновлено строк:", count)

print(f"EUR rate: {get_rate(conn, 'EUR')}")

count = update_rate(conn, "ABC", 1.0)
print("Обновлено строк:", count)

count = delete_rate(conn, "EUR")
print("Удалено строк:", count)

print(f"EUR rate: {get_rate(conn, 'EUR')}")

# close connection to DB
conn.close()

































