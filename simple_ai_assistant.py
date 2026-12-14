# standard lib imports
import os
from types import SimpleNamespace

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

def get_response_with_tool_calls_list(messages):
    full_response = ""
    calls = {}

    stream = client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=messages,
        tools=TOOLS,
        stream=True,
    )

    try:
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
            
            piece = delta.content
            if piece:
                print(piece, end="", flush=True)
                full_response+=piece
    except KeyboardInterrupt:
        log("Interuppted!")
        calls = {}

    calls_list = []
    for key in sorted(calls):
        calls_list.append(calls[key])
        
    return full_response,calls_list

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
    
    full_response, calls_list = get_response_with_tool_calls_list(messages)

    # Tool Chaining. model may ask for running the tools multiple times.
    for steps in range(MAX_STEPS):
        
        # appending the model response in the messages. 
        messages.append(
            {
                "role":"assistant",
                "content":full_response,
            }
        )
        
        # break if there are no further tool calls.
        if not calls_list:
            break
            
        log(f"Step {steps + 1}: model requested {len(calls_list)} tool calls")

        # run every tool that the model has asked for and store the tool response
        for tool_call in calls_list:
            result = run_tool(tool_call)
            messages.append(
                {
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "content": str(result),
                }
            )
        
        # calling the model again with the response of the tools.
        full_response, calls_list = get_response_with_tool_calls_list(messages)

    else:
        fallback_msg = "The run was interrupted because it reached max steps for tool calling"
        messages.append({"role": "assistant", "content": fallback_msg})
        print("assistant: " + fallback_msg)
        continue