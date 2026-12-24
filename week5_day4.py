
# Course Claude "Фриланс на Python"
# Week 5  Lesson 4

# imports
import requests


# ---------------------------------------------------------------- #

# Step 1

# берём настоящий сервис, который отдаёт реальные курсы валют.
# Регистрироваться и получать ключ не нужно.
# покажи, сколько стоит 1 доллар в других валютах
url = "https://open.er-api.com/v6/latest/USD"   # mozhno заменить на EUR

##{
##  "result": "success",
##  "base_code": "USD",
##  "rates": {
##    "USD": 1,
##    "EUR": 0.9,
##    "ILS": 3.7
##  }
##}

try:
    response = requests.get(url, timeout = 10)
    response.raise_for_status()
    data = response.json()
    print("Результат запроса:", data["result"])     # Результат запроса: success
    print("Курс евро:", data["rates"].get("EUR", 0))       # Курс евро: 0.936496
    print("Курс евро:", data["rates"].get("ILS", 0))
    print("Курс евро:", data["rates"].get("RUB", 0))   
except requests.RequestException as e:
    print(print(f"Ошибка запроса: {e}"))
print("--------------------------------------------------------------")

# --------------------------------------------------------------------- #


# Step 2

def get_rate(currency):
    url = "https://open.er-api.com/v6/latest/USD"
    currency = currency.strip().upper()

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()
    except requests.Timeout:
        print("Сервер не ответил вовремя")
        return None
    except requests.HTTPError as e:
        print(f"HTTP-ошибка: {e}")
        return None
    except requests.RequestException as e:
        print(f"Ошибка запроса: {e}")
        return None

    rate = data["rates"].get(currency)
    if rate is None:
        print(f"Валюта {currency} не найдена")
    return rate


# проверка
print(get_rate("eur"))
print(get_rate("ILS"))
print(get_rate("ABC"))
print(get_rate("  usd "))

##  Сохраните в Git: git status, git add ., git commit -m "Add get_rate function", git push

print("--------------------------------------------------------------")

# --------------------------------------------------------------------- #


# Step 3

while True:    
    currency = input("Введите код валюты: ").strip().upper()
    if currency == "Q":
        break
    if currency == "":
        continue
    rate = get_rate(currency)
    if rate is not None:
        print(f"1 USD = {rate} {currency}")


# ---------------------------------------------------------- #

# Step 4
# Неделя 5, день 4, шаг 4: скачать один раз, пользоваться много раз

def fetch_rates():
    print("Скачиваю курсы с сервера...")
    try:
        response = requests.get(url, timeout=10)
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


# check 

rates = fetch_rates()
if rates is None:
    raise SystemExit("Не удалось получить курсы")

while True:    
    currency = input("Введите код валюты: ").strip().upper()
    if currency == "Q":
        break
    if currency == "":
        continue
    rate = rates.get(currency)
    if rate is not None:
        print(f"1 USD = {rate} {currency}")
    else:
        print("Валюта ... не найдена")

        

























































































