# standard lib imports
import os

# third-party imports
from openai import OpenAI
from dotenv import load_dotenv

# local imports
from tools import TOOLS, run_tool
from Utilities.utilities import log

load_dotenv() # by default looks for .env file


client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

messages = [
    {
        "role":"system",
        "content":"be humble and answer in very short and simple terms."
    }
]

MAX_STEPS = 5

while True:
    user_input = input("\n>>")

    if user_input.lower() in ['exit','bye','quit']:
        break

    # append the user message here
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

    # Tool Chaining. model may ask for running the tools multiple times.
    for steps in range(MAX_STEPS): 
        msg = response.choices[0].message
        
        # appending the model response in the messages. 
        messages.append(
            {
                "role":msg.role,
                "content":msg.content
            }
        )
        
        # break if there are no further tool calls.
        if not msg.tool_calls:
            break
            
        log(f"Step {steps + 1}: model requested {len(msg.tool_calls)} tool calls")

        # run every tool that the model has asked for and store the tool response
        for tool_call in msg.tool_calls:
            result = run_tool(tool_call)
            messages.append(
                {
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "content": str(result),
                }
            )
        
        # calling the model again with the response of the tools.
        response = client.chat.completions.create(
            model=os.getenv("MODEL"),
            messages=messages,
            tools=TOOLS
        )
    else:
        fallback_msg = "The run was interrupted because it reached max steps for tool calling"
        messages.append({"role": "assistant", "content": fallback_msg})
        print("assistant: " + fallback_msg)
        continue

    print(response.choices[0].message.role+": "+response.choices[0].message.content.strip()) # response from the model