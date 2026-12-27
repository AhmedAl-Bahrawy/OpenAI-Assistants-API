
import os

from dotenv import load_dotenv
from openai import OpenAI


def main() -> None:
    load_dotenv()

    api_key = os.environ.get("COHERE_API_KEY")
    if not api_key:
        raise SystemExit("Missing COHERE_API_KEY. Set it in .env.")

    client = OpenAI(
        api_key=api_key,
        base_url="https://api.cohere.ai/compatibility/v1",
    )

    response = client.chat.completions.create(
        model="command-a-plus-05-2026",
        messages=[
            {
                "role": "user",
                "content": "What are you built on ?"
            }
        ],
        max_tokens=256,
        temperature=0.7,
    )

    print(response.choices[0].message.content)


if __name__ == "__main__":
    main()
