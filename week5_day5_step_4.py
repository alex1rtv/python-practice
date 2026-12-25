
# Неделя 5, день 5, шаг 4 из 4: история курсов
# Цель шага: хранить не только последний курс, а все скачанные значения с датой,
#            чтобы потом спрашивать «какой был минимум, максимум и среднее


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

def init_db(conn):
    '''создаёт обе таблицы'''
    cur = conn.cursor()
    
    # create table rates
    cur.execute("""
        CREATE TABLE IF NOT EXISTS rates (        
            currency TEXT PRIMARY KEY,
            rate REAL )
    """)

    # create table history
    cur.execute("""
        create table if not exists history (
            id integer primary key autoincrement,
            currency text,
            rate real,
            saved_at text default current_timestamp 
        )
    """)
    
def save_rates(conn, rates):
    cur = conn.cursor()    
    cur.executemany(
        "INSERT OR REPLACE INTO rates (currency, rate) VALUES (?, ?)",
        list(rates.items()))
    conn.commit()


def save_history(conn, rates):
    cur = conn.cursor()
    cur.executemany(
        "insert into history (currency, rate) values (?, ?)",
        list(rates.items())
    )
    conn.commit()


def get_rate(conn, currency):
    cur = conn.cursor()
    cur.execute("SELECT rate FROM rates WHERE currency = ?", (currency,))
    row = cur.fetchone()
    if row is None:
        return None
    return row[0]


def get_stats(conn, currency):
    '''возвращает кортеж (минимум, максимум, среднее) по валюте / None'''
    cur = conn.cursor()
    cur.execute(
        """SELECT MIN(rate), MAX(rate), AVG(rate)
           FROM history WHERE currency = ?""",
        (currency,)
    )
    result = cur.fetchone()
    if result[0] is None:
        return None
    return result


def get_last(conn, currency, n):
    cur = conn.cursor()
    cur.execute("""
            SELECT saved_at, rate FROM history WHERE currency = ?
            ORDER BY id DESC LIMIT ?""",
            (currency,n),
    )
    return cur.fetchall()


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


def delete_history(conn, currency):
    cur = conn.cursor()
    cur.execute("DELETE FROM history WHERE currency = ?", (currency,))
    conn.commit()
    return cur.rowcount
    
   
# main program

rates = fetch_rates()
if rates is None:
    raise SystemExit("Не удалось получить курсы")

# create / use DB to save rates
conn = sqlite3.connect("rates.db")

init_db(conn)                   # crate 2 tables: rates, history
save_rates(conn, rates)     # into table "rates"
save_history(conn, rates)   # into table "history"

eur_rates = get_last(conn, "EUR", 3)
if eur_rates:
    print(eur_rates)
else:
    print(f"Валюта EUR не найдена")


delete_history(conn, "TST")
save_history(conn, {"TST": 1.0})
save_history(conn, {"TST": 2.0})
save_history(conn, {"TST": 3.0})
print(get_stats(conn, "TST"))
print(get_last(conn, "TST", 2))
print(get_stats(conn, "ABC"))
print(delete_history(conn, "TST"))


# close connection to DB
conn.close()


# ------------------------------------------------ #


##while True:    
##    currency = input("Введите код валюты: ").strip().upper()
##    if currency == "Q":
##        break
##    if currency == "":
##        continue
##    rate = get_rate(conn, currency)
##    if rate is not None:
##        print(f"1 USD = {rate} {currency}")
##    else:
##        print(f"Валюта {currency} не найдена")




































