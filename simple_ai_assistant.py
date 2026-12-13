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
    
        # run every tool that the model has asked for and store the tool response
        for tool_call in msg.tool_calls:
            try:
                function = FUNCTION_NAME_TO_FUNCTION_MAP[tool_call.function.name]
                function_arguments = json.loads(tool_call.function.arguments or "{}")
                result = function(**function_arguments)
            except Exception as e:
                result = f"Error running the function: {tool_call.function.name}: {e}"
            
            #storing the tool response here.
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