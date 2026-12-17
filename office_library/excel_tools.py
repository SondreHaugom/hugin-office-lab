from openpyxl import Workbook
from pathlib import Path
import re



def excel_generation():
    llm_workspace = (Path(__file__).resolve().parent.parent / "LLM_workspace.md").read_text(encoding="utf-8")

    try:
        number_list = [int(n) for n in re.findall(r"\d+", llm_workspace)]
    except Exception as e:
        print(e)

    
    wb = Workbook()
    ws = wb.active

    try:
        for table_row in llm_workspace.strip().splitlines()[:1]:
            collumn_headers = table_row.strip('|').split('|')
            ws.append(collumn_headers)
    
        for table_row in llm_workspace.strip().splitlines()[2:]:
            cells = [cell.strip() for cell in table_row.strip('|').split('|')]
            ws.append((cells))

    
        for row, number in enumerate(number_list, start=1):
            ws[f'A{row}'] = number

        wb.save("sample.xlsx")
    except Exception as e:
        print(f"Error: {e}")
excel_generation()
