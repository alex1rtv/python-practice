
##from openpyxl import Workbook
##
##wb = Workbook()
##ws = wb.active
##ws.title = "Фрукты"
##
##ws.append(["Название", "Цена"])
##
##text = "$5.50"
##price = float(text.replace("$", ""))
##ws.append(["Яблоко", price])
##
##ws.column_dimensions["A"].width = 30
##
##wb.save("fruits.xlsx")
##print("Готово")


import csv
import time
import requests
from bs4 import BeautifulSoup
from openpyxl import Workbook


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
        price = float(book.select_one(".price_color").text.replace("£", ""))
        rows.append([title, price])
    time.sleep(1)
    

wb = Workbook()
ws = wb.active
ws.title = "Books"
ws.append(["Название", "Цена"])

for row in rows:
    ws.append(row)
    
ws.column_dimensions["A"].width = 30

for cell in ws["B"][1:]:
    cell.number_format = "0.00"
    
wb.save("books.xlsx")

print("Oбщее количество книг: ", len(rows))




