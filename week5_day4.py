
# Course Claude "Фриланс на Python"
# Week 5  Lesson 4

# imports
import requests


# ---------------------------------------------------------------- #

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
    print("Курс евро:", data["rates"]["EUR"])       # Курс евро: 0.936496
    print("Курс шекеля:", data["rates"]["ILS"])
    print("Курс рубля:", data["rates"]["RUB"])    
except requests.RequestException as e:
    print(print(f"Ошибка запроса: {e}"))
























