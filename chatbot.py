from datetime import datetime

EXIT_KEYS = {"bye", "exit", "quit", "goodbye", "see you"}

GREETINGS = {"hi", "hello", "hey", "good morning", "good evening"}
HOW_R_U = {"how are you", "how r u", "how's it going"}
NAME = {"what's your name", "your name", "who are you"}
TIME = {"what time is it", "time", "current time"}
HELP = {"help", "what can you do", "commands"}
JOKE = {"tell me a joke", "joke", "make me laugh"}


def get_response(user_input):
    text = user_input.lower().strip()

    if text in GREETINGS:
        return "Hello! How can I help you today?"

    elif text in HOW_R_U:
        return "I'm just a bot, but I'm functioning perfectly! And you?"

    elif text in NAME:
        return "I'm DecodeBot — your AI assistant for this project."

    elif text in TIME:
        return f"It's {datetime.now().strftime('%H:%M:%S')}"

    elif text in HELP:
        return "I can: greet you, tell you the time, chat with you. Try 'hello', 'time', 'joke', or 'bye'!"

    elif text in JOKE:
        return "Why did the AI cross the road? Because it was hard-coded to!"

    elif text in EXIT_KEYS:
        return "Goodbye! Have a great day! 👋"

    else:
        return f"I don't understand '{user_input}'. Try 'hello', 'help', or 'bye'."


def main():
    print("=" * 50)
    print("  DecodeBot — Rule-Based AI Chatbot")
    print("  Type 'bye' to exit")
    print("=" * 50)

    while True:
        user_input = input("\nYou: ")
        response = get_response(user_input)
        print(f"Bot: {response}")

        if user_input.lower().strip() in EXIT_KEYS:
            break


if __name__ == "__main__":
    main()
