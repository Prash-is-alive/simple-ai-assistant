from openai import OpenAI

client = OpenAI(
    base_url="http://127.0.0.1:11434/v1",
    api_key="dummay_key"
)

response = client.chat.completions.create(
    model="deepseek-r1:7b",
    messages=[
        {
            "role":"user",
            "content":"Hello world!"
        }
    ]
)

#print(response)

print(response.choices[0].message.content)