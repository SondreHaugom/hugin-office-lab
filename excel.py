from openpyxl import Workbook
import datetime

#Eksemplet ifra dokumentasjonen
def openpyxl_example():
    wb = Workbook()

    # grab the active worksheet
    ws = wb.active

    # Data can be assigned directly to cells
    ws['A1'] = 42

    # Rows can also be appended
    ws.append([1, 2, 3])

    # Python types will automatically be converted
    
    ws['A2'] = datetime.datetime.now()

    # Save the file
    wb.save("sample.xlsx")



def formualae():

    wb = Workbook()
    ws = wb.active
    # add a simple formulas
    ws["A3"] = 10
    ws["A4"] = 20

    ws["A6"] = "=SUM(A3:A4)"
    ws["A8"] = "=AVERAGE(A3:A4)"
    ws["A10"] = "=IF(A3<A4, 'A3 is less', 'A4 is greater')"
    ws["A12"] = "=COUNT(A3:A4)"
    ws["A14"] = "=MIN(A3:A4)"
    ws["A16"] = "=MAX(A3:A4)"
    wb.save("formula.xlsx")

#formualae()



def fib():
    wb = Workbook()
    ws = wb.active

    n = 8
    a, b = 0 , 1

    for _ in range(n):
        print(a)
        ws["A1"] = a
        a, b = b, a + b

        wb.save("Fibonacci.xlsx")

fib()

