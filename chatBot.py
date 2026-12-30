def bot(message):
    answer = 'bot: Hello, how can I help you ?'
    return answer

def main():
    userInput = input("Ask me anything, I am Bahrawy bot here to answer: ")
    botAnswer = bot(userInput)
    print(botAnswer)

if __name__ == '__main__':
    main()
