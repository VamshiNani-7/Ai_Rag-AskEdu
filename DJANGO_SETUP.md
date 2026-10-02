# CodeMentor setup

CodeMentor is the Django version of the project: an AI coding teacher that can answer from temporary PDF/TXT notes or from general AI knowledge.

## Run locally

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python manage.py migrate
python manage.py runserver
```

Open `http://127.0.0.1:8000/`.

Add an OpenRouter key to `.env` before asking a question. OpenRouter provides access to free and paid models through one API:

```env
OPENROUTER_API_KEY=your_openrouter_key
OPENROUTER_MODEL=cohere/north-mini-code:free
```

Never commit `.env` or an API key.

## How it works

- PDF and TXT uploads are extracted into text and stored temporarily in process memory for the current session.
- A lightweight term-ranking retriever selects relevant note passages for each question.
- Relevant passages are sent to Gemini with a teacher-style prompt.
- If no relevant notes exist, the question is sent without note context and Gemini answers from general knowledge.
- Answers always request an explanation, runnable code example, and a short explanation of why the code works.

## Test

```bash
python manage.py test assistant
```

The included tests cover the homepage, TXT note retrieval for “Write a Python program to check whether a number is even or odd”, and empty-question validation.