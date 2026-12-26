
##import requests

##params = {"userId": 1}
####params = {"userId": 1, "_limit": 3}
##url = "https://jsonplaceholder.typicode.com/posts/"
##
##try:
##    response = requests.get(url, params=params)
##    headers = {"User-Agent": "Mozilla/5.0"}
##    response = requests.get(url, params=params, headers=headers, timeout=10)
##    response.raise_for_status()
##
##    print(response.url)
##    # https://jsonplaceholder.typicode.com/posts/?userId=1
##    print(response.status_code)     # 200
##    print(len(response.json()))     # 10 (posts)
##    #print(response.json())          # {userId, id(post), title, body(post)}
##except requests.Timeout:
##    print("Сервер не ответил вовремя")
##except requests.HTTPError as e:
##    print(f"Ошибка сервера: {e}")
##except requests.RequestException as e:
##    print(f"Ошибка запроса: {e}")


##Задания
##
##Тестовый API тот же: https://jsonplaceholder.typicode.com.
##
##1. Сделайте GET на /posts с параметрами userId=2 и _limit=3.
##Выведите итоговый URL (response.url) и заголовки (title) всех трёх постов,
##каждый с новой строки.    


import requests
import time


url = "https://jsonplaceholder.typicode.com"
params = {"userId": 2, "_limit": 3}
response = requests.get(f"{url}/posts", params=params, timeout=10)

print(response.url)
for post in response.json():
    print(post["title"])
print("-------------------------------------------------------")    

##2. Напишите функцию get_post(post_id), которая:
##    запрашивает /posts/{post_id} с timeout;
##    проверяет код через raise_for_status();
##    возвращает словарь поста;
##    при ошибке печатает понятное сообщение и возвращает None.
##    Проверьте её на get_post(1) и на get_post(99999).
##    Результат второго вызова должен быть понятным сообщением,
##    а не падением программы.


def get_post(post_id, retries=3):
    timeout = 10
    # timeout = 0.001
    base_url = "https://jsonplaceholder.typicode.com"
    url = f"{base_url}/posts/{post_id}"
    for attempt in range(retries):
        try:
            response = requests.get(url, timeout=timeout)
            response.raise_for_status()
            return response.json()
        except requests.Timeout:
            print("Сервер не ответил вовремя")
            print(f"Попытка {attempt + 1} из {retries}: сервер не ответил вовремя")
            time.sleep(1)
        except requests.HTTPError as e:         # 4XX or 5XX
            print(f"HTTP-ошибка: {e}")
            return None
        except requests.RequestException as e:
            print(f"Ошибка запроса: {e}")
            return None
    return None
    
# check
post = get_post(1)
if post:
    print(post)
print()    
post = get_post(99999)
if post:
    print(post)
##Ошибка сервера: 404 Client Error:
##Not Found for url: https://jsonplaceholder.typicode.com/posts/99999
print("-------------------------------------------------------")    


##3. Проверьте таймаут: сделайте запрос с timeout=0.001 (одна тысячная секунды).
##Какое исключение сработало, и поймали ли вы его отдельным except?

##Answer:  Сервер не ответил вовремя


##4. Вопрос своими словами: почему сначала нужно вызвать raise_for_status(),
##и только потом response.json()?
##Answer:
##Call raise_for_status() - to find errors, and if response got correct, the show the response



#####  GIT / GITHUB #####

## Push an existing repository from the command line
## > git remote add origin https://github.com/alex1rtv/python-practice.git
## > git branch -M main
## > git push -u origin main


Итоговая шпаргалка

Команда	                        Перевод смысла
---------------------------------------------------------------------------------------------
git remote add origin [ссылка]	«Запиши в адресную книгу этот GitHub под именем origin».
git branch -M main	        «Назови мою текущую ветку словом main».
git push -u origin main	        «Загрузи ветку main на origin и запомни эту связь на будущее».





































































