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
                    "type": "string",
                    "description": "Kategori av vitsen, for eksempel 'animal', 'career', 'celebrity', 'dev', 'explicit', 'fashion', 'food', 'history', 'money', 'movie', 'music', 'political', 'religion', 'science', 'sport', 'travel'."
                }
            },
        },
    },
]


def get_joke_from_api():
    url = "https://api.chucknorris.io/jokes/random"
    response = requests.get(url)
    if response.status_code == 200:
        joke_data = response.json()
        print(joke_data["value"])
        return joke_data["value"]
    else:
        return "Kunne ikke hente data ifra api-et."


get_joke_from_api()



def chat_with_gpt():
    while True:
        global response_id
        user_input = input("You: ")
        if user_input == "q":
            print("Takk for praten!")
            break
        
        try:
            response = client.responses.create(
                model= "gpt-6-luna",
                input= user_input,
                stream= True,
                previous_response_id= response_id,
            )
            for event in response:
                if event.type == "response.output_text.delta":
                    print(event.delta, end="", flush=True)
                elif event.type == "response.completed":
                    response_id = event.response.id
                elif event.type == "response.incomplete":
                    response_id = event.response.id
                elif event.type == "error":
                    print(f"Error: {event.error.message}")
            print("\n")

        except Exception as e:
            print(f"Error: {e} ")


#chat_with_gpt()