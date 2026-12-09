from openai import OpenAI
from dotenv import load_dotenv
import requests
import os

load_dotenv()
# hent API-nøkkelen
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")


client = OpenAI(api_key=OPENAI_API_KEY)

response_id = None


tools = [
    {
        "type": "function",
        "name": "get_joke_from_api",
        "description": "henter vister ifra chucknorris",
        "parameters": {
            "type": "object",
            "properties": {
                "category": {
                    "type": ["string", "null"],
                    "description": "Kategori for vitsen (f.eks. 'dev', 'sport', 'movie'). Bruk null for tilfeldig vits."
                }
            },
            "required": ["category"],
            "additionalProperties": False,
        },
        "strict": True,
    },
]


def get_joke_from_api(category=None):
    url = "https://api.chucknorris.io/jokes/random"
get_joke_from_api()
