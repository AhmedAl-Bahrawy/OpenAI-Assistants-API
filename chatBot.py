from dotenv import load_dotenv
import os

from openai import OpenAI

load_dotenv()
GROQ_API_KEY = os.getenv('GROQ_API_KEY')
BASE_URL = 'https://api.groq.com/openai/v1'

client = OpenAI(
    api_key=GROQ_API_KEY,
    base_url=BASE_URL,
)

def bot(message):
    response = client.chat.completions.create(
        model="qwen/qwen3.8-27b",
        messages=[{
            'role': 'user',
            'content' : message,
        }],
    )

    return response.choices[0].message.content

def main():
    userInput = input("Ask me anything, I am Bahrawy bot here to answer: ")
    botAnswer = bot(userInput)
    print(botAnswer)

if __name__ == '__main__':
    main()
