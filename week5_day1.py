
import requests

url = "https://jsonplaceholder.typicode.com/posts/1"
# wrong_url = "https://jsonplaceholder.typicode.com/posts/99999"
response = requests.get(url)  # 404 {] {}

print(response.status_code)     ## 200
print(response.text)
print(response.json())
print("title: ", response.json()["title"])


##{
##  "userId": 1,
##  "id": 1,
##  "title": "sunt aut facere repellat provident occaecati excepturi optio
##            reprehenderit",
##  "body": "quia et suscipit\nsuscipit recusandae consequuntur expedita et
##          cum\nreprehenderit molestiae ut ut quas totam\nnostrum rerum est autem
##          sunt rem eveniet architecto"
##}
##{'userId': 1, 'id': 1, 'title': 'sunt aut facere repellat provident occaecati
##excepturi optio reprehenderit', 'body': 'quia et suscipit\nsuscipit recusandae
##consequuntur expedita et cum\nreprehenderit molestiae ut ut quas totam\nnostrum
##rerum est autem sunt rem eveniet architecto'}

