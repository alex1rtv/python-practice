
import time
import requests
from urllib.parse import urljoin
from openpyxl.styles import Font
from openpyxl import Workbook
from bs4 import BeautifulSoup


headers = {"User-Agent": "Mozilla/5.0"}
url = "https://books.toscrape.com/"
rows = []
stars = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}

while url:
    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
    except requests.RequestException as error:
        print(f"Ошибка на {url}: {error}")
        break
    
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


# main
if not rows:
    print("Нет данных, файл не сохранён")
    raise SystemExit

print("Oбщее количество книг: ", len(rows))

# save to excel file
wb = Workbook()
ws = wb.active
ws.title = "Books"
ws.append(["Название", "Цена", "Рейтинг", "Наличие"])

for row in rows:
    ws.append(row)
    
ws.column_dimensions["A"].width = 30

for cell in ws["B"][1:]:
    cell.number_format = "0.00"

for cell in ws[1]:
    cell.font = Font(bold=True)

ws.freeze_panes = "A2"
ws.auto_filter.ref = ws.dimensions

wb.save("books.xlsx")



















    
