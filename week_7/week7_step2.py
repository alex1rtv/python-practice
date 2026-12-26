
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://quotes.toscrape.com/js/")
    page.wait_for_selector("div.quote")

    quotes = page.locator("div.quote").all()
    for quote in quotes:
        author = quote.locator("small.author").inner_text()
        text = quote.locator("span.text").inner_text()
        print(f"{author}: {text}")
    print(f"Total {len(quotes)} quotes")
    browser.close()
