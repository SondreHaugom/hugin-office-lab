from openai import OpenAI
from pydantic import BaseModel
from dotenv import load_dotenv
from instruction import excel_instruction
from pathlib import Path
import os

load_dotenv()
# hent API-nøkkelen
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

markdown = Path(__file__).with_name("LLM_workspace.md")

client = OpenAI(api_key=OPENAI_API_KEY)

response_id = None



class Tabel(BaseModel):
        start: str
        overskrifter: list[str]
        rader: list[list[str]]


def function_calling():
        response = client.responses.parse(
            model="gpt-6-luna",
            instructions=excel_instruction(),
            input=[{"role": "user", "content": "Gi meg tabell med alle de store komponistene og de mest mest hørte verkene deres"}],
            text_format=Tabel
        )

        json_data = response.output_parsed
        json_text = json_data.model_dump_json(indent=4)


        with open("LLM_workspace.json", "w", encoding="utf-8") as file:
                file.write(json_text)

function_calling()
