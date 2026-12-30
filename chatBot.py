import dotenv
import os

from openai import OpenAI


dotenv.load_dotenv()

GROQ_API_KEY = os.getenv('GROQ_API_KEY')
BASE_URL = 'https://api.groq.com/openai/v1'

client = OpenAI(
    api_key=GROQ_API_KEY,
    base_url=BASE_URL,
)

messages = []

def bot(message):
    messages.append({
        'role': 'user',
        'content' : message,
    })
    response = client.chat.completions.create(
        model="qwen/qwen3.8-27b",
        messages=messages,
        temperature=0.7,
    )

    resContent = response.choices[0].message.content
    messages.append({
        'role': 'assistant',
        'content' : resContent,
    })

    return resContent

def chat():
    while True:
        userInput = input('Ask me anything (type "q" to terminate): ').strip().lower()
        if userInput == 'q':
            print("Good Bye!")
            break
        if userInput.strip() == '':
            chat()

        botAnswer = bot(userInput)
        print(botAnswer)

def main():
    chat()

if __name__ == '__main__':
    main()
