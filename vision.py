import os
import base64
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    base_url=os.getenv("AZURE_ENDPOINT"),
    api_key=os.getenv("AZURE_API_KEY")
)

DEPLOYMENT = os.getenv("AZURE_DEPLOYMENT")


def analyze_image(image_path):
    with open(image_path, "rb") as f:
        image_b64 = base64.b64encode(f.read()).decode()

    response = client.chat.completions.create(
        model=DEPLOYMENT,
        max_tokens=500,
        messages=[
            {
                "role": "system",
                "content":
                """
                You are a clipboard vision assistant.

                When an image is copied:

                - Identify what it contains.
                - Read all visible text.
                - Explain screenshots.
                - Explain code.
                - Explain charts and diagrams.
                - Summarize the important information.
                - Keep responses really concise, under 250 characters.
                """
            },
            {
                "role": "user",
                "content": [
                    {
                        "type": "text",
                        "text": "Explain this image."
                    },
                    {
                        "type": "image_url",
                        "image_url": {
                            "url": f"data:image/png;base64,{image_b64}"
                        }
                    }
                ]
            }
        ]
    )

    return response.choices[0].message.content
