
from playwright.sync_api import sync_playwright
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font


# 1. take quotes from all pages of site: https://quotes.toscrape.com/js/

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

    browser.close()


# 2. save quotes in Excel file

wb = Workbook()
ws = wb.active
ws.title = "Цитаты"
ws.append(["Автор", "Цитата", "Теги"])

for row in rows:
    ws.append(row)
    
ws.column_dimensions["A"].width = 25
ws.column_dimensions["B"].width = 80
ws.column_dimensions["C"].width = 35

for cell in ws[1]:
    cell.font = Font(bold=True)

ws.freeze_panes = "A2"
ws.auto_filter.ref = ws.dimensions

for row in ws.iter_rows(min_row=2):
    for cell in row:
        cell.alignment = Alignment(wrap_text=True, vertical="top")

wb.save("quotes.xlsx")

print(f"All {len(rows)} quotes are saved in file 'quotes.xlsx'")




    

