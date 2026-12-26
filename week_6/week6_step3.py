
from bs4 import BeautifulSoup

with open("shop.html", encoding="utf-8") as file:
    html = file.read()
soup = BeautifulSoup(html, "html.parser")
name = soup.select_one(".product.sale .name")
price = soup.select_one(".product.sale .price")
print(name.text)        #  Keyboard
print(price.text)


