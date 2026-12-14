from openpyxl import Workbook
from LLM_workspace import llm_workspase



def test_excel():
    number_list = [int(linje.strip()) for linje in llm_workspase().splitlines() if linje.strip().isdigit()]

    wb = Workbook()
    ws = wb.active

    for rad, tall in enumerate(number_list, start=1):
        ws[f'A{rad}'] = tall


    # Save the file
    wb.save("sample.xlsx")

test_excel()