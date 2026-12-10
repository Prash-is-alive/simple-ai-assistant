from openai import OpenAI
from dotenv import load_dotenv
from tools import TOOLS, FUNCTION_NAME_TO_FUNCTION_MAP
import os, json

load_dotenv() # by default looks for .env file


client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

messages = [
    {
        "role":"system",
        "content":"be humorous"
    }
]

while True:
    user_input = input("\n>>")

    if user_input.lower() in ['exit','bye','quit']:
        break

    messages.append(
        {
            "role":"user",
            "content":user_input
        }
    )

    response = client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=messages,
        tools=TOOLS
    )
    
    msg = response.choices[0].message
    if msg.tool_calls:
        messages.append(msg)
        
        for tool_call in msg.tool_calls:
            function = FUNCTION_NAME_TO_FUNCTION_MAP[tool_call.function.name]
            function_arguments = json.loads(tool_call.function.arguments or "{}")
            result = function(**function_arguments)
            
            messages.append(
                {
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "content": str(result),
                }
            )
            
        response = client.chat.completions.create(
            model=os.getenv("MODEL"),
            messages=messages,
            tools=TOOLS
        )

    messages.append(
        {
            "role":response.choices[0].message.role,
            "content":response.choices[0].message.content
        }
    )

    print(response.choices[0].message.role+": "+response.choices[0].message.content.strip()) # response from the model