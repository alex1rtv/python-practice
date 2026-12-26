
from playwright.sync_api import sync_playwright

rows = []
number = 1

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()
    page.goto("https://quotes.toscrape.com/js/")

    while True:
        page.wait_for_selector("div.quote")

        quotes = page.locator("div.quote").all()
        
        for quote in quotes:
            author = quote.locator("small.author").inner_text()
            text = quote.locator("span.text").inner_text()
            tags = quote.locator("a.tag").all_inner_texts()
            rows.append([author, text, ", ".join(tags)])

        next_button = page.locator("li.next a")
        if next_button.count() == 0:
            break
        number += 1
        next_button.click()
        page.wait_for_url(f"**/page/{number}/")

    print(f"Total {len(rows)} rows")

    for row in rows[:2]:
        print(row)

    browser.close()









    

    browser.close()
