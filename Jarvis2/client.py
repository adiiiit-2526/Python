
from openai import OpenAI

client = OpenAI(api_key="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")

completion = client.chat.completions.create(
    model="gpt-4.1-mini",
    messages=[
        {"role": "user", "content": "Hello, Jarvis!"}
    ]
)

print(completion.choices[0].message.content)

