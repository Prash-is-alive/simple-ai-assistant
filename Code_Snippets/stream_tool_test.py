# standard lib imports
import os
from types import SimpleNamespace

# third-party imports
from openai import OpenAI
from dotenv import load_dotenv

from tools import TOOLS

load_dotenv() # by default looks for .env file

client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

stream = client.chat.completions.create(
    model=os.getenv("MODEL"),
    messages=[{"role":"user","content":"Tell me the weather of pune and weather of delhi"}],
    tools = TOOLS,
    stream=True,
)

calls = {} # key => index , value => tool_call

for chunk in stream:
    if not chunk.choices:
        continue

    delta = chunk.choices[0].delta
    
    for tc in (delta.tool_calls or []):
            obj = calls.setdefault(
                tc.index,
                SimpleNamespace(id=None, function=SimpleNamespace(name="", arguments=""))
            )
            
            if tc.id:
                obj.id = tc.id
            
            if tc.function:
                if tc.function.name:
                    obj.function.name += tc.function.name
                if tc.function.arguments:
                    obj.function.arguments += tc.function.arguments

calls_list = []
for key in sorted(calls):
    calls_list.append(calls[key])

print(calls_list)