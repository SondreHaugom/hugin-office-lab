from openpyxl import Workbook
import datetime


def test_excel():
    wb = Workbook()
    ws = wb.active

    ws['A1'] = 42

    # Rows can also be appended
    ws.append([1, 2, 3])

    # Python types will automatically be converted
    
    ws['A2'] = datetime.datetime.now()

    # Save the file
    wb.save("sample.xlsx")