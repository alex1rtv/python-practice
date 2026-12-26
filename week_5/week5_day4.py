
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

print("--------------------------------------------------------------")

# --------------------------------------------------------------------- #


# Step 4
# Неделя 5, день 4, шаг 4: скачать один раз все курсы, пользоваться много раз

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

        
print("--------------------------------------------------------------")

# --------------------------------------------------------------------- #


#  Step 5
#  Неделя 5, день 4, шаг 5: сохраняем курсы в файл

## Программа запускается и ищет файл с курсами.
## Файла нет: скачивает с сервера и сохраняет в файл.
## Файл есть: берёт курсы из него, в интернет не ходит.
## Вместе с курсами сохраним время записи

## Функция time.time() возвращает текущее время числом: сколько секунд прошло
## с 1 января 1970 года, число легко сохранить в JSON и легко сравнивать.


import json
import time

def save_prices(prices):
    data = {"saved_at": time.time(), "prices": prices}
    with open("prices_cache.json", "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)


def load_prices():
    try:
        with open("prices_cache.json", "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return None


cache = load_prices()
if cache is None:
    print("Файла нет, создаю")
    save_prices({"apple": 10, "bread": 5})
else:
    print("Беру из файла:", cache["prices"])

print("----------------------\n")

# ---------------------------------------------------- #

CACHE_FILE = "rates_cache.json"

def save_cache(rates):
    data = {"saved_at": time.time(), "rates": rates}
    with open(CACHE_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)


def load_cache():
    try:
        with open(CACHE_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return None


# check

cache = load_cache()
if cache is None:
    rates = fetch_rates()
    if rates is None:
        raise SystemExit("Не удалось получить курсы")
    save_cache(rates)
else:
    print("Беру курсы из файла")
    rates = cache["rates"]
        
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
        print(f"Валюта {currency} не найдена")


print("------- End Step 5 -----------\n")

# ---------------------------------------------------- #

# Step 6
# Неделя 5, день 4, шаг 6 из 6: срок годности данных

# Задание: срок годности для курсов

# Проверки идут после действия, а не до него.


MAX_AGE = 24 * 60 * 60
CACHE_FILE = "rates_cache.json"

def is_fresh(cache, max_age):
    age = time.time() - cache["saved_at"]
    return age < max_age

##milk = {"name": "milk", "bought_at": time.time() - 7 * 24 * 60 * 60}
##if is_fresh(milk, MAX_AGE):
 

##Измените основной блок перед циклом.
##Скачивать курсы нужно в двух случаях:
##файла нет (cache is None);
##файл есть, но устарел.

    
# check

cache = load_cache()

if cache is not None and is_fresh(cache, MAX_AGE):
    age = int(time.time() - cache["saved_at"])
    print(f"Беру курсы из файла. Возраст данных: {age} сек.")
    rates = cache["rates"]
else:
    rates = fetch_rates()
    if rates is not None:
        save_cache(rates)
    elif cache is not None:
        print("Не удалось обновить курсы, использую старые")
        rates = cache["rates"]
    else:
        raise SystemExit("Нет интернета и нет сохранённых курсов")

# --- диалог с пользователем ---

while True:
    currency = input("Введите код валюты (q для выхода): ").strip().upper()
    if currency == "Q":
        break
    if currency == "":
        continue
    rate = rates.get(currency)
    if rate is not None:
        print(f"1 USD = {rate} {currency}")
    else:
        print(f"Валюта {currency} не найдена")






































































