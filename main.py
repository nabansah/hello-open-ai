
import os
from openai import OpenAI
import openai
# import anthropic

# load your key from environment instead of hardcoding it
client = openai.OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

print("Hello, World!")

response = client.chat.completions.create(
    model="gpt-3.5-turbo",
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Write name of best 5 poems by Tagore."}
    ]
)

# anthropic client
# response = client.messages.create(
#     model="claude-2",
#     max_tokens=1000,
#     messages=[
#         {"role": "system", "content": "You are a helpful assistant."},
#         {"role": "user", "content": "Write a haiku."}
#     ]
# )

# access the text from the first choice; ChatCompletion objects have a "choices" list
# attribute access avoids subscription errors
answer = response.choices[0].message.content

print(answer)


