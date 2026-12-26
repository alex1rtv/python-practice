
import time
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup

headers = {"User-Agent": "Mozilla/5.0"}
url = "https://books.toscrape.com/"
rows = []

stars = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}

while url:
    response = requests.get(url, headers=headers, timeout=10)
    response.raise_for_status()
    soup = BeautifulSoup(response.content, "html.parser")

    books = soup.select("article.product_pod")
    for book in books:
        title = book.select_one("h3 a")["title"]
        price = float(book.select_one(".price_color").text.replace("£", ""))
        tag = book.select_one(".star-rating")
        rating = tag["class"][1]
        status = book.select_one(".instock.availability").text.strip()
        rows.append([title, price, stars[rating], status])

    next_link = soup.select_one("li.next a")
    if next_link:
        url = urljoin(url, next_link["href"])
    else:
        url = None
    
    time.sleep(0.2)

print("Oбщее количество книг: ", len(rows))

for row in rows[:3]:
    print(row)
