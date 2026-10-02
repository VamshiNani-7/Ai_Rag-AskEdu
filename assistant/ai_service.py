import json
import os
from pathlib import Path
from urllib import error, request

from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parents[1] / ".env")

DEFAULT_MODEL = "cohere/north-mini-code:free"
OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"

GREETING_RESPONSES = {
    "hi", "hello", "hey", "hi there", "hello there", "good morning", "good afternoon", "good evening"
}


def _openrouter_request(model, prompt):
    api_key = os.getenv("OPENROUTER_API_KEY")
    if not api_key:
        raise RuntimeError("Add OPENROUTER_API_KEY to your .env file.")

    payload = json.dumps({
        "model": model,
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0.3,
    }).encode("utf-8")
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
        "HTTP-Referer": "http://127.0.0.1:8000",
        "X-Title": "CodeMentor AI Coding Learning Assistant",
    }
    http_request = request.Request(OPENROUTER_URL, data=payload, headers=headers, method="POST")
    with request.urlopen(http_request, timeout=60) as response:
        return json.loads(response.read().decode("utf-8"))


def generate_answer(question, retrieved_notes=""):
    if question.strip().lower() in GREETING_RESPONSES:
        return {
            "ok": True,
            "answer": "Hi! I’m your coding learning assistant.\n\nTry asking:\n- Explain Python loops simply\n- Write a Python program for even or odd\n- Debug this code: `paste your code here`\n- What is the difference between a list and a tuple?",
        }

    context = retrieved_notes or "No relevant content was found in the uploaded notes. Use your general coding knowledge."
    prompt = f"""You are an encouraging coding teacher for diploma students.
Answer the student's coding question accurately using simple language.

Student question:
{question}

Relevant notes:
{context}

Rules:
- Explain the idea step by step before showing code.
- Give a complete, runnable code example in the language requested. If no language is requested, use Python.
- Explain the important lines after the code.
- Include a short 'Try it' example or expected output when useful.
- Never invent facts from the notes. If notes are irrelevant, clearly say you are answering from general knowledge.
- Format the response with these headings exactly: ## Explanation, ## Code Example, ## Why It Works.
"""

    try:
        model = os.getenv("OPENROUTER_MODEL", DEFAULT_MODEL).strip()
        if "=" in model:
            model = model.rsplit("=", 1)[-1].strip()
        try:
            response = _openrouter_request(model, prompt)
        except error.HTTPError as exc:
            # Free model slugs can be retired; retry with the current default.
            if exc.code != 404 or model == DEFAULT_MODEL:
                raise
            response = _openrouter_request(DEFAULT_MODEL, prompt)
        text = response["choices"][0]["message"]["content"].strip()
        if not text:
            return {"ok": False, "message": "The AI returned an empty response. Please try again."}
        return {"ok": True, "answer": text}
    except Exception as exc:
        message = str(exc).lower()
        if "api key" in message or "openrouter_api_key" in message or (isinstance(exc, error.HTTPError) and exc.code == 401):
            return {"ok": False, "message": "Add a valid OPENROUTER_API_KEY to the .env file, then restart the server."}
        if "quota" in message or "rate" in message or "429" in message:
            return {"ok": False, "message": "OpenRouter is temporarily rate-limited. Please wait a moment and try again."}
        if "503" in message or "unavailable" in message or "high demand" in message:
            return {"ok": False, "message": "The selected OpenRouter model is temporarily busy. Please try again shortly."}
        if isinstance(exc, error.HTTPError) and exc.code == 400:
            return {"ok": False, "message": "The configured OpenRouter model is invalid. Check OPENROUTER_MODEL in .env."}
        return {"ok": False, "message": "The AI service is unavailable right now. Check your OpenRouter settings and try again."}
