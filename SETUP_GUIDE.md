# CodeMentor setup guide

## Requirements

- Python 3.10 or newer
- Internet access for the Gemini API
- A free Google AI Studio API key

## Installation

Linux and macOS:

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

Windows PowerShell:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
```

Open `.env` and set:

```env
GOOGLE_API_KEY=your_key_here
```

You can also use `GEMINI_API_KEY`. Never commit the file containing the real key.

## Start the application

```bash
python manage.py migrate
python manage.py runserver
```

Visit `http://127.0.0.1:8000/`.

## Use the assistant

1. Ask a coding question directly, or upload PDF/TXT notes in the left panel.
2. When relevant note passages match the question, they are included in the AI prompt.
3. When no passage matches, the assistant answers from general coding knowledge.
4. The response is written in teacher mode with an explanation, code example, and reasoning.

The sample button demonstrates: `Write a Python program to check whether a number is even or odd`.

## Verification

```bash
python manage.py check
python manage.py test assistant
```

## Troubleshooting

- **API key message:** confirm `.env` is in the repository root and contains a real key.
- **Unsupported upload:** use a text-based PDF or a UTF-8 TXT file smaller than 5 MB.
- **Port in use:** run `python manage.py runserver 127.0.0.1:8001`.
- **Scanned PDF:** OCR is not enabled; use a PDF with selectable text.
