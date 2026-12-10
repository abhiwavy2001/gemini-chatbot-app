# Kerala Travel Assistant Chatbot

An AI chatbot that helps plan travel in Kerala: places, food, transport, budgets, best seasons and itineraries. Built with Python, Streamlit and the Gemini API.

🔗 **Live demo:** [https://your-app-name.streamlit.app](https://kerala-travel-guide-chatbot-abhilash.streamlit.app/)

## Screenshots

**Answering a Kerala travel question**

![Travel question answered](Images/Chat_answer.png)

**Politely declining an off-topic question**

![Off-topic question handled](Images/Chat_refusal.png)

## Features

- **Conversation memory:** the full chat history is sent with every request, because the Gemini API is stateless
- **Custom persona and rules:** a system prompt keeps the bot focused on Kerala travel and tells it to flag uncertain prices and timings
- **Off-topic handling:** politely declines questions that aren't about Kerala travel
- **Retry logic:** retries failed requests up to 3 times (timeouts and 503 errors)
- **Reset button:** clears the chat and the bot's memory
- **Object-oriented design:** the bot logic lives in a reusable `ChatBot` class, separate from the web interface
- **Secure key handling:** the API key is read from Streamlit secrets online and from a `.env` file locally, and is never committed

## Tech stack

Python · Streamlit · Gemini REST API · requests · python-dotenv · Git/GitHub

## Project structure

```
├── app.py            # Streamlit web interface
├── chatbot.py        # ChatBot class (API calls, memory, retries)
├── requirements.txt  # Dependencies
├── Images/           # README screenshots
└── .gitignore        # Keeps .env and venv out of Git
```

## How it works

1. The user types a question in the Streamlit chat box.
2. `ChatBot.ask()` adds the message to its history and sends the whole history, plus the system prompt, to the Gemini API.
3. The reply is added to the history, so the next question has full context.
4. If a request fails, it is retried up to 3 times. If all attempts fail, the unanswered message is removed from the history and a friendly error is shown.

## Run locally

1. Clone the repository:
   ```
   git clone https://github.com/abhiwavy2001/gemini-chatbot-app.git
   cd gemini-chatbot-app
   ```
2. Create and activate a virtual environment:
   ```
   python -m venv venv
   venv\Scripts\activate
   ```
   On Mac/Linux: `source venv/bin/activate`
3. Install dependencies:
   ```
   pip install -r requirements.txt
   ```
4. Get a free API key from [Google AI Studio](https://aistudio.google.com) and create a `.env` file in the project folder:
   ```
   GEMINI_API_KEY=your_key_here
   ```
5. Start the app:
   ```
   streamlit run app.py
   ```

## Deployment

Deployed on Streamlit Community Cloud. The API key is stored in the platform's secrets settings and is not part of the repository.

## Limitations

- Answers come from the model's training data, not live sources, so prices, timings and opening hours should be verified locally
- Runs on a free API tier, so responses may be slow or temporarily unavailable when the service is busy

## What I learned

- Calling LLM APIs directly with `requests` (headers, JSON bodies, status codes)
- Why LLM APIs are stateless and how to add conversation memory
- Handling timeouts and server errors with retries
- Writing system prompts with explicit rules
- Structuring code with classes, and keeping secrets out of Git
- Building and deploying a web interface with Streamlit

## Author

Abhilash Nair · [GitHub](https://github.com/abhiwavy2001)
