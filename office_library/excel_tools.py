from openpyxl import Workbook
from pathlib import Path
import json
import re



def excel_generation():

    wb = Workbook()
    ws = wb.active
    try:    
        llm_workspace = (Path(__file__).resolve().parent.parent / "LLM_workspace.json").read_text(encoding="utf-8")
        linjer = json.loads(llm_workspace)

        start = linjer["radar"]
        #columns = linjer["rader"]

        start_rad = ws[start].row
        print(start)
        #start_kolonne = ws[columns].column
        #print(start_kolonne)

        #for row, number in enumerate(linjer[3:], start=start_rad):
            #ws.cell(row=row, column=start_kolonne, value=number.strip("| "))


        
        
        #wb.save("sample.xlsx")


    except Exception as e:
        print(f"Error: {e}")


excel_generation()
