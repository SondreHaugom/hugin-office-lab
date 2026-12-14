from openai import OpenAI
from dotenv import load_dotenv
import json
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
    params = {"category": category} if category else None
    response = requests.get(url, params=params)
    if response.status_code == 200:
        return response.json()["value"]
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

    for item in response.output:
        if item.type == "function_call" and item.name == "get_joke_from_api":
            args = json.loads(item.arguments)
            joke = get_joke_from_api(**args)
            print(joke)
        

function_calling()
