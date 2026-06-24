import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

print("Endpoint:", os.getenv("AZURE_ENDPOINT"))
print("Deployment:", os.getenv("AZURE_DEPLOYMENT"))

client = OpenAI(
    base_url=os.getenv("AZURE_ENDPOINT"),
    api_key=os.getenv("AZURE_API_KEY")
)

response = client.chat.completions.create(
    model=os.getenv("AZURE_DEPLOYMENT"),
    messages=[
        {
            "role": "user",
            "content": "Say hello."
        }
    ]
)

print(response.choices[0].message.content)