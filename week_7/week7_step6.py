
from openpyxl import Workbook
from openpyxl.styles import Alignment

wb = Workbook()
ws = wb.active
ws.append(["Фрукт", "Описание"])
ws.append(["Яблоко", "Очень длинное описание яблока, которое не помещается в одну строку"])

ws.column_dimensions["B"].width = 30

for row in ws.iter_rows(min_row=2):
    for cell in row:
        cell.alignment = Alignment(wrap_text=True, vertical="top")

wb.save("wrap_demo.xlsx")

##  Фрукт	Описание
##  Яблоко	Очень длинное описание яблока,
##              которое не помещается в одну строку
