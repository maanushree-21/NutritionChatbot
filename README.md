#  Nutrition Expert Chatbot

An AI-powered conversational chatbot built using Python and Google's Gemini API to answer nutrition-related questions and provide practical food and healthy recipe suggestions.

##  Project Overview

The Nutrition Expert Chatbot uses Google's Gemini 2.5 Flash model to generate conversational responses to user questions about food, nutrition and healthy recipes.

The application uses a predefined system instruction to guide the chatbot towards providing practical, evidence-oriented and non-judgemental responses.

##  Features

- Interactive nutrition-related conversations.
- AI-generated food and healthy recipe suggestions.
- Gemini 2.5 Flash model integration.
- Persistent chat session during the application run.
- Environment-based API key configuration.
- Basic safety instructions for medical-related questions.

##  Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Google Gemini 2.5 Flash | AI language model |
| Google Gen AI SDK | Gemini API integration |
| python-dotenv | Environment variable management |

##  Project Structure

```text
NutritionChatbot/
│
├── nutrition_bot.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

The `.env` file and `.venv` directory are maintained locally and excluded from GitHub.

##  Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/maanushree-21/NutritionChatbot.git
```

### 2. Navigate to the project folder

```bash
cd NutritionChatbot
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Install dependencies

Windows:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

### 5. Configure the Gemini API key

Create a `.env` file in the project directory.

Add:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Get your API key from Google AI Studio:
https://aistudio.google.com/apikey

### 6. Run the chatbot

```powershell
.\.venv\Scripts\python.exe nutrition_bot.py
```

##  Example Interaction

**User:** What are some healthy vegetarian protein sources?

**Chatbot:** Ask the chatbot for practical suggestions about vegetarian protein sources, food combinations and healthy meal ideas.

## ⚠️ Disclaimer

This chatbot is intended for general informational and educational purposes. It does not provide medical diagnoses, treatment plans or personalised medical care. Consult a qualified healthcare professional or Registered Dietitian for medical and individual dietary concerns.

## Author

**Maanu Shree K**

Statistics Postgraduate | Data Science | Machine Learning | Artificial Intelligence

GitHub: https://github.com/maanushree-21

---

*This is an ongoing learning project. Future improvements may include an interactive web interface, additional nutrition-related datasets and enhanced AI capabilities.*