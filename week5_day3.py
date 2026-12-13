
import requests
import os
from dotenv import load_dotenv


data = {"title": "Привет", "body": "Мой первый пост", "userId": 1}
response = requests.post(
    "https://jsonplaceholder.typicode.com/posts",
    json=data,
    timeout=10
)
print(response.status_code)     # 201
print(response.json())
# {'title': 'Привет', 'body': 'Мой первый пост', 'userId': 1, 'id': 101}

## Task 1:
##Создайте файл, запустите код и пришлите мне, что вывелось в терминале.
##Потом измените title и body на свои слова, запустите ещё раз и убедитесь,
##что в ответе ваши новые слова.
##Ответьте одной фразой: чем POST отличается от GET?


def create_post(title, body, user_id):
    url = "https://jsonplaceholder.typicode.com/posts"
    data = {"title": title, "body": body, "userId": user_id}

    try:
        response = requests.post(url, json=data, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.Timeout:
        print("Сервер не ответил вовремя")
    except requests.HTTPError as e:
        print(f"HTTP-ошибка: {e}")
    except requests.RequestException as e:
        print(f"Ошибка запроса: {e}")
    return None

# проверка
result = create_post("Мой заголовок", "Мой текст", 1)
if result:
    print("Создано, id =", result["id"])
    print(result)
else:
    print("Не удалось создать пост")

##Создано, id = 101
##{'title': 'Мой заголовок', 'body': 'Мой текст', 'userId': 1, 'id': 101}

    
###############   Step 3   ########################

load_dotenv()
api_key = os.getenv("API_KEY")
if api_key is None:
    print("Ключ API_KEY не найден в файле .env")
else:
    print("Ключ найден, длина:", len(api_key))      # Ключ найден, длина: 7

headers = {"Authorization": f"Bearer {api_key}"}

try:
    response = requests.get("https://httpbin.org/headers", headers=headers, timeout=10)
    response.raise_for_status()
    data = response.json()
    print(data, end="\n")
    print("Сервер получил заголовок:", data["headers"]["Authorization"])
except requests.RequestException as e:
    print(f"Ошибка запроса: {e}")

##{'headers': {'Accept': '*/*', 'Accept-Encoding': 'gzip, deflate',
##             'Authorization': 'Bearer test123', 'Host': 'httpbin.org',
##             'User-Agent': 'python-requests/2.32.3'}}
##Сервер получил заголовок: Bearer test123


d = {"name": "Anna", "age": 25}

r1 = requests.post("https://httpbin.org/post", data=d, timeout=10)
r2 = requests.post("https://httpbin.org/post", json=d, timeout=10)

print("data=:")
print("  form:", r1.json()["form"])
print("  json:", r1.json()["json"])

print("json=:")
print("  form:", r2.json()["form"])
print("  json:", r2.json()["json"])

##->
##data=:
##  form: {'age': '25', 'name': 'Anna'}
##  json: None
##json=:
##  form: {}
##  json: {'age': 25, 'name': 'Anna'}


#################################################

## HW

##Создайте файл day3_final.py и напишите функцию send_message(text), которая:
##Читает ключ API_KEY из .env. Если ключа нет, программа завершается с понятным сообщением
##(raise SystemExit(...)).
##Отправляет POST на https://httpbin.org/post с телом {"text": text} через json=
##и с заголовком Authorization: Bearer <ключ>.
##Использует timeout=10 и raise_for_status().
##Возвращает словарь ответа, а при ошибке печатает сообщение и возвращает None.
##Не повторяет запрос при таймауте (вы знаете, почему).
##
##Под функцией вызовите её с текстом «Привет, сервер» и выведите из ответа:
##то, что сервер получил в теле: result["json"];
##то, что сервер получил в заголовке: result["headers"]["Authorization"].

def send_message(text):
    load_dotenv()
    api_key = os.getenv("API_KEYY")
    if api_key is None:
        raise SystemExit("api key is not found")

    headers = {"Authorization": f"Bearer {api_key}"}
    data = {"text": text}

    try:
        response = requests.post(
            "https://httpbin.org/post",
            json=data,
            headers=headers,
            timeout=10,
        )
        response.raise_for_status()
        return response.json()
    except requests.Timeout:
        print("Сервер не ответил вовремя")
    except requests.HTTPError as e:
        print(f"HTTP-ошибка: {e}")
    except requests.RequestException as e:
        print(f"Ошибка запроса: {e}")
    return None

    
# check
result = send_message("Привет, сервер")
if result:
    print(result["json"])                       # {'text': 'Привет, сервер'}
    print(result["headers"]["Authorization"])   # Bearer test123


 
    
