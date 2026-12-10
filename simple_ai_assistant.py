from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv() # by default looks for .env file


client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)
while True:
    user_input = input("\n>>")

    if user_input.lower() in ['exit','bye','quit']:
        break

    response = client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=[
            {
                "role":"user",
                "content":user_input
            }
        ]
    )

    print(response.choices[0].message.role+": "+response.choices[0].message.content) # response from the model