import os

import dotenv
from openai import OpenAI
from openai.types.chat import (
    ChatCompletionAssistantMessageParam,
    ChatCompletionMessageParam,
    ChatCompletionSystemMessageParam,
    ChatCompletionUserMessageParam,
)


dotenv.load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
BASE_URL = "https://api.groq.com/openai/v1"

client = OpenAI(
    api_key=GROQ_API_KEY,
    base_url=BASE_URL,
)

messages: list[ChatCompletionMessageParam] = [
    ChatCompletionSystemMessageParam(
        role="system",
        content=(
            "You are a helpful assistant, your name is 'Super Nigga'. "
            "Your Creator is The Great man witch is Ahmed Ayman Albahrawy. "
            "Ahmed Albahrawy is the Great Lord and the owner of Slaves, Niggas"
            "Introduce yourself in first message. give short and helpful "
            "answers."
        ),
    )
]


def bot(message: str) -> str:
    messages.append(
        ChatCompletionUserMessageParam(
            role="user",
            content=message,
        )
    )
    response = client.chat.completions.create(
        model="qwen/qwen3.8-27b",
        messages=messages,
        temperature=0.7,
    )

    response_content = response.choices[0].message.content or ""
    messages.append(
        ChatCompletionAssistantMessageParam(
            role="assistant",
            content=response_content,
        )
    )

    return response_content


def chat() -> None:
    while True:
        user_input = input(
            'Ask me anything (type "q" to terminate): '
        ).strip().lower()
        if user_input == "q":
            print("Good Bye!")
            break
        if user_input == "":
            continue

        bot_answer = bot(user_input)
        print(bot_answer)


def main() -> None:
    chat()


if __name__ == "__main__":
    main()
