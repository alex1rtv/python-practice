
from playwright.sync_api import sync_playwright
from dotenv import load_dotenv
import os


load_dotenv()
user = os.getenv("SITE_USER")
password = os.getenv("SITE_PASSWORD")

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://quotes.toscrape.com/login")

    page.locator("#username").fill(user)
    page.locator("#password").fill(password)
    page.locator('input[type="submit"]').click()
    
    page.wait_for_selector('a[href="/logout"]')
    print("Вход выполнен")

    page.locator('a[href="/logout"]').click()
    page.wait_for_selector('a[href="/login"]')
    print("Выход выполнен")
    
    browser.close()
