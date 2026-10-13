# AskEduu

**AI Coding Learning Assistant using RAG and LLMs**

CodeMentor is a Django web application for diploma students learning programming. It answers coding questions like a patient teacher, explains the reasoning, and provides runnable code examples.

## Features

- Ask coding questions with or without uploaded notes.
- Upload PDF or TXT notes for temporary, session-scoped retrieval.
- Use relevant note passages as context through a lightweight RAG flow.
- Fall back to the Gemini model's general coding knowledge when notes are unavailable or irrelevant.
- Receive structured responses with `Explanation`, `Code Example`, and `Why It Works` sections.
- Use a responsive dark glassmorphism interface on desktop or mobile.
- Get friendly validation, API failure, and rate-limit messages.

## Stack

- Django 5.2
- HTML, CSS, and JavaScript
- OpenRouter with a configurable free model
- PyPDF for PDF extraction
- SQLite for Django session support
- In-process temporary note storage, with no notes database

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

Add a free Google AI Studio key or you can use free llms providers like openrouter and huggingface to `.env`:

```env
OPENROUTER_API_KEY=your_openrouter_key
OPENROUTER_MODEL=cohere/north-mini-code:free
```

`GEMINI_API_KEY` is also accepted for compatibility. Keep `.env` private.

## Test

```bash
python manage.py check
python manage.py test assistant
```

The test suite covers homepage rendering, TXT note upload and retrieval for the sample even-or-odd question, and empty-question validation.

## Project structure

```text
coding_assistant/
  settings.py
  urls.py
  wsgi.py
assistant/
  ai_service.py
  note_store.py
  views.py
  urls.py
  tests.py
templates/index.html
static/css/app.css
static/js/app.js
manage.py
```

## Design notes

<<<<<<< HEAD
### Example Questions You Can Ask:
- *"Explain what is a database in simple terms"*
- *"What is the OSI model?"*
- *"Summarize chapter 3 of my notes"*
- *"What tech stack should I use for a web project?"*
- *"Explain Python vs Java for beginners"*

---

## 📸 Screenshots

| Screen | Description |
|---|---|
| Home Screen | Clean chat interface with sidebar upload |
| After Upload | Success message with chunk count |
| Q&A | Teacher-style answer with context |
| Tech Advice | Technology recommendations |

---

## 🔮 Future Scope

- [ ] Voice input/output support
- [ ] Handwritten notes OCR
- [ ] Auto quiz generation from notes
- [ ] Multi-user shared knowledge base
- [ ] Mobile app version
- [ ] Offline mode with local LLM

---

## 📚 References

- Lewis et al. (2020) — RAG Paper
- LangChain Documentation — https://python.langchain.com
- Google Gemini API — https://ai.google.dev
- ChromaDB Docs — https://docs.trychroma.com
- Streamlit Docs — https://docs.streamlit.io

---

## 📝 License

This project is developed for Final year Project of Diploma

---

*Done By Vamshi *
=======
# Ai-Rag
>>>>>>> origin/main
=======
Uploaded notes are kept only in process memory for the current session, as requested. For a multi-worker production deployment, replace `assistant.note_store` with a shared cache or database-backed document store. The included `runserver` command is for development; use a production WSGI/ASGI server and HTTPS for deployment.
>>>>>>> 8d2a06d (After first Changes)
