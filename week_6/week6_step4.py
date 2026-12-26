
from bs4 import BeautifulSoup

with open("shop.html", encoding="utf-8") as file:
    html = file.read()

soup = BeautifulSoup(html, "html.parser")
products = soup.select(".product")
# print(len(products))    #  3

for product in products:
    name = product.select_one(".name")
    #print(name.text)    ##Mouse  ##Keyboard  ##Memory
    price = product.select_one(".price")
    href = product.select_one("a")["href"]  # string
    print(" - ".join([name.text, price.text, href]))

