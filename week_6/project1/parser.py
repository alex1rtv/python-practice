
import time
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup

headers = {"User-Agent": "Mozilla/5.0"}
url = "https://books.toscrape.com/"
rows = []

while url:
##    print(url)
    response = requests.get(url, headers=headers, timeout=10)
    response.raise_for_status()
    soup = BeautifulSoup(response.content, "html.parser")

    books = soup.select("article.product_pod")
    for book in books:
        title = book.select_one("h3 a")["title"]
        price = float(book.select_one(".price_color").text.replace("£", ""))
        rows.append([title, price])        

    next_link = soup.select_one("li.next a")
##    print("next: ", next_link)
    if next_link:
        url = urljoin(url, next_link["href"])
##        print("page: ", next_link["href"])
##        print(url)
##        print()
    else:
        url = None

    time.sleep(1)

print("Oбщее количество книг: ", len(rows))

