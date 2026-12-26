
from playwright.sync_api import sync_playwright


with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()
    page.goto("https://quotes.toscrape.com/js/")
    page.wait_for_selector("div.quote")

    quote = page.locator("div.quote").first
    tags = quote.locator("a.tag").all_inner_texts()
    print(tags)
    print(", ".join(tags))

    browser.close()
