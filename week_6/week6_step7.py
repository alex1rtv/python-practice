
##import csv
##
##rows = [
##    ["Яблоко", 5],
##    ["Груша", 7],
##]
##
##with open("fruits.csv", "w", newline="", encoding="utf-8-sig") as file:
##    writer = csv.writer(file)
##    writer.writerow(["Название", "Цена"])
##    writer.writerows(rows)
##print("Готово")



import csv
import time
import requests
from bs4 import BeautifulSoup

headers = {"User-Agent": "Mozilla/5.0"}

rows = []

for page in range(1, 4):
    url = f"https://books.toscrape.com/catalogue/page-{page}.html"

    response = requests.get(url, headers=headers, timeout=10)
    response.raise_for_status()

    soup = BeautifulSoup(response.content, "html.parser")
    books = soup.select("article.product_pod")
    for book in books:
        title = book.select_one("h3 a")["title"]
        price = book.select_one(".price_color").text
        # print(f"{title} - {price}")
        rows.append([title, price])
    time.sleep(1)
    

with open("books.csv", "w", newline="", encoding="utf-8-sig") as file:
    writer = csv.writer(file)
    writer.writerow(["Название", "Цена"])
    writer.writerows(rows)
print("Oбщее количество книг: ", len(rows))



