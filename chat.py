from openai import OpenAI
from dotenv import load_dotenv
from function_caling import function_calling
import requests
import os

load_dotenv()
# hent API-nøkkelen
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")


client = OpenAI(api_key=OPENAI_API_KEY)

response_id = None


tools = []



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


chat_with_gpt()