from openpyxl import Workbook
from LLM_workspace import llm_workspase
import datetime


def test_excel():
    number_list = [int(linje.strip()) for linje in llm_workspase().splitlines() if linje.strip().isdigit()]

    wb = Workbook()
    ws = wb.active

    ws['A1'] = number_list[0]
    ws['A2'] = number_list[1]
    ws['A3'] = number_list[2]
    ws['A4'] = number_list[3]
    ws['A5'] = number_list[4]
    ws['A6'] = number_list[5]


    # Save the file
    wb.save("sample.xlsx")

test_excel()