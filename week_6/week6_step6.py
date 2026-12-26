
import time

import requests
from bs4 import BeautifulSoup

headers = {"User-Agent": "Mozilla/5.0"}
total = 0

for page in range(1, 4):
    url = f"https://books.toscrape.com/catalogue/page-{page}.html"

    response = requests.get(url, headers=headers, timeout=10)
    response.raise_for_status()

    soup = BeautifulSoup(response.content, "html.parser")
    books = soup.select("article.product_pod")
    for book in books:
        title = book.select_one("h3 a")["title"]
        price = book.select_one(".price_color").text
        print(f"{title} - {price}")    
        # print(f"Страница {page}: {len(books)} книг")
    total += len(books)
    time.sleep(1)
    
print("Oбщее количество книг: ", total)
