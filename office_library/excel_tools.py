from openpyxl import Workbook
from LLM_workspace import llm_workspase



def excel_generation():
    number_list = [int(linje.strip()) for linje in llm_workspase().splitlines() if linje.strip().isdigit()]

    wb = Workbook()
    ws = wb.active

    for row, number in enumerate(number_list, start=1):
        ws[f'A{row}'] = number


    # Save the file
    wb.save("sample.xlsx")

excel_generation()