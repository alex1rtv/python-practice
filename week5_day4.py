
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


















