from openpyxl import Workbook
from pathlib import Path
import re



def excel_generation():

    wb = Workbook()
    ws = wb.active
    try:    
        llm_workspace = (Path(__file__).resolve().parent.parent / "LLM_workspace.md").read_text(encoding="utf-8")
        linjer = llm_workspace.strip().splitlines()
        print(linjer[:4])
        
        
        start = linjer[0].replace("START:", "").strip()

        start_rad = ws[start].row
        start_kolonne = ws[start].column

        #for row, number in enumerate(linjer[3:], start=start_rad):
            #ws.cell(row=row, column=start_kolonne, value=number.strip("| "))


        
        
        #wb.save("sample.xlsx")
    except Exception as e:
        print(f"Error: {e}")


excel_generation()
