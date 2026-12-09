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


def get_joke_from_api():
    url = "https://api.chucknorris.io/jokes/random"
    response = requests.get(url)
    if response.status_code == 200:
        joke_data = response.json()
        print(f"Her er vitsen: {joke_data["value"]}")
    else:
        return "Kunne ikke hente data ifra API!"
#get_joke_from_api()





def function_calling():
    response = client.responses.create(
        model="gpt-6-luna",
        input=[
            {
                "role": "user", "content": "Kan du fortelle meg en vitts?"
            },
        ],
        tools=tools,
    )
    print(response.output[0].to_json())
