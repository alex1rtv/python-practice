
##import requests
##
##url = "https://quotes.toscrape.com/api/quotes"
##params = {"page": 1}
##
##response = requests.get(url, params=params, timeout=10)
##response.raise_for_status()
##data = response.json()
##
##for quote in data["quotes"]:
##    print(quote["author"]["name"])
##
##print(data["has_next"])

##Albert Einstein
##J.K. Rowling
##Albert Einstein
##Jane Austen
##Marilyn Monroe
##Albert Einstein
##André Gide
##Thomas A. Edison
##Eleanor Roosevelt
##Steve Martin
##True


##{
##    "has_next": true,
##    "page": 1,
##    "quotes": [
##        {
##            "author": {
##                "goodreads_link": "/author/show/9810.Albert_Einstein",
##                "name": "Albert Einstein",
##                "slug": "Albert-Einstein"


# HW

import requests
import time


page = 1
total = 0            
url = "https://quotes.toscrape.com/api/quotes"
authors = set()

while True:
    params = {"page": page}
    response = requests.get(url, params=params, timeout=10)
    response.raise_for_status()
    data = response.json()
    total += len(data["quotes"])
    
    for quote in data["quotes"]:
        authors.add(quote["author"]["name"])

    if not data["has_next"]:
        break
    page += 1
    time.sleep(1)

print("Всего цитат: ", total)
print("Авторов:", len(authors))
for author in sorted(authors):
    print(author)






































