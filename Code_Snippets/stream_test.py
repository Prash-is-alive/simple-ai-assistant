# standard lib imports
import os

# third-party imports
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv() # by default looks for .env file

client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

stream = client.chat.completions.create(
    model=os.getenv("MODEL"),
    messages=[{"role":"user","content":"Explain me how data streaming works in 500 words"}],
    stream=True,
)

full_response = ""

for chunk in stream:
    piece = chunk.choices[0].delta.content
    if piece:
        print(piece, end="", flush=True)
        full_response+=piece

print(full_response)