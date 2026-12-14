import os
from openai import OpenAI

START_SEQUENCE="\033[90m"
END_SEQUENCE="\033[0m"

client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

def log(text):
    if os.getenv("DEBUG")=="True":
        print(f"  {START_SEQUENCE}{text}{END_SEQUENCE}")