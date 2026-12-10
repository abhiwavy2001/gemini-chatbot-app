import os
import time
import requests
from dotenv import load_dotenv


class ChatBot:
    def __init__(self, api_key, model, system_prompt):
        self.model = model
        self.system_prompt = system_prompt
        self.url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
        self.headers = {
            "x-goog-api-key": api_key,
            "Content-Type": "application/json"
        }
        self.history = []

    def reset(self):
        self.history = []

    def ask(self, user_message):
        self.history.append({"role": "user", "parts": [{"text": user_message}]})

        body = {
            "system_instruction": {"parts": [{"text": self.system_prompt}]},
            "contents": self.history
        }

        for attempt in range(1, 4):
            try:
                response = requests.post(self.url, headers=self.headers, json=body, timeout=30)
                response.raise_for_status()
                data = response.json()
                answer = data["candidates"][0]["content"]["parts"][0]["text"]
                self.history.append({"role": "model", "parts": [{"text": answer}]})
                return answer
            except requests.exceptions.RequestException as e:
                print(f"Attempt {attempt} failed:", e)
                if attempt < 3:
                    time.sleep(5)

        self.history.pop()
        return None


if __name__ == "__main__":
    load_dotenv()
    key = os.getenv("GEMINI_API_KEY")

    bot = ChatBot(
        api_key=key,
        model="gemini-3.5-flash-lite",
        system_prompt="You are a Kerala Travel Assistant. Keep answers under 100 words."
    )

    print("Chatbot started. Type 'quit' to exit, 'reset' to clear memory.")

    while True:
        user_input = input("You: ")

        if user_input.strip() == "":
            continue

        if user_input.lower() in ["quit", "exit", "bye"]:
            print("Bot: Goodbye!")
            break

        if user_input.lower() == "reset":
            bot.reset()
            print("Bot: Memory cleared.")
            continue

        answer = bot.ask(user_input)
        print("Bot:", answer if answer else "Sorry, please try again.")
        print()