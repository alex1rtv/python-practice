
import requests
from bs4 import BeautifulSoup


url = "https://books.toscrape.com/"
headers = {"User-Agent": "Mozilla/5.0"}

response = requests.get(url, headers=headers, timeout=10)
response.raise_for_status()

soup = BeautifulSoup(response.content, "html.parser")
books = soup.select("article.product_pod")

for book in books:
    # link = book.select_one("h3 a")
    # print(link)
    # print(link["title"])
    title = book.select_one("h3 a")["title"]
    price = book.select_one(".price_color").text
    print(f"{title} - {price}")
print(f"{len(books)} книг найдено.")



















































































