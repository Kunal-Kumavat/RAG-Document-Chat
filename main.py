import os
from openai import OpenAI # Allow python to communicate with AI models
from dotenv import load_dotenv

# load configuration from .env file
load_dotenv() 

# create a client to communicate with AI models cloud or local ollama
client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

messages_history = []

while True:

    user_query = input("You : ")

    if user_query.lower() in ("bye", "quit"):
        print("AI : Have a good day :) bye...")
        break

    # Store user input / request
    messages_history.append(
        {
            "role":"user",
            "content":user_query
        }
    )
    print("msg ",messages_history)
    
    # Request to AI model / Send question to AI Model and Model will return AI generated response
    response=client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=messages_history
    )

    # print the response
    print("AI : ",response.choices[0].message.content)

    # Store AI output / response
    messages_history.append(
        {
            "role":"assistant",
            "content":response.choices[0].message.content
        }
    )