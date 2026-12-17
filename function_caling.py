from openai import OpenAI
from dotenv import load_dotenv
from .instruction import excel_instruction
from pathlib import Path
import os

load_dotenv()
# hent API-nøkkelen
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

markdown = Path(__file__).with_name("LLM_workspace.md")

client = OpenAI(api_key=OPENAI_API_KEY)

response_id = None


def function_calling():
        response = client.responses.create(
            model="gpt-6-luna",
            instructions= excel_instruction(),
            input=[{"role": "user", "content": "gi meg tallene 1 til 100 og en tabell med 10 kolonner og 10 rader med tilfeldige tall mellom 1 og 100"}],
        )

        markdown.write_text(response.output_text, encoding="utf-8")

function_calling()
