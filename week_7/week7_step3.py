
from playwright.sync_api import sync_playwright

total = 0
number = 1

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://quotes.toscrape.com/js/")

    while True:
        page.wait_for_selector("div.quote")

        quotes = page.locator("div.quote").all()
        total += len(quotes)
        
        for quote in quotes:
            author = quote.locator("small.author").inner_text()
            text = quote.locator("span.text").inner_text()
            # print(f"{author}: {text}")
        #print("page: ", number)

        next_button = page.locator("li.next a")
        if next_button.count() == 0:
            break
        number += 1
        next_button.click()
        page.wait_for_url(f"**/page/{number}/")
        
    print(f"Total {total} quotes")

    browser.close()
