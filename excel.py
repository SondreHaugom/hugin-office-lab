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



def Formualae():

    wb = Workbook()
    ws = wb.active
    # add a simple formula
    ws["A1"] = "=SUM(1, 1)"
    
    ws["A3"] = 10
    ws["A4"] = 20

    ws["A5"] = "=SUM(A3:A4)"
    ws["A7"] = "=A3-A4"
    ws["A9"] = "=PRODUCT(A3:A4)"
    ws["A11"] = "=QUOTIENT(A3:A4)"
    wb.save("formula.xlsx")



Formualae()


