import io
import re
import threading
from collections import Counter

from pypdf import PdfReader

_MAX_FILE_BYTES = 5 * 1024 * 1024
_MAX_CONTEXT_CHARS = 6000
_store = {}
_lock = threading.Lock()


def session_key(request):
    if not request.session.session_key:
        request.session.create()
    return request.session.session_key


def extract_text(uploaded_file):
    if uploaded_file.size > _MAX_FILE_BYTES:
        raise ValueError("Please upload a file smaller than 5 MB.")

    content = uploaded_file.read()
    suffix = uploaded_file.name.lower().rsplit(".", 1)[-1] if "." in uploaded_file.name else ""
    if suffix == "txt":
        text = content.decode("utf-8", errors="replace")
    elif suffix == "pdf":
        reader = PdfReader(io.BytesIO(content))
        text = "\n".join(page.extract_text() or "" for page in reader.pages)
    else:
        raise ValueError("Only PDF and TXT files are supported.")

    text = re.sub(r"\s+", " ", text).strip()
    if not text:
        raise ValueError("No readable text was found in that file.")
    return text


def save_notes(request, filename, text):
    chunks = [text[index:index + 900] for index in range(0, len(text), 750)]
    with _lock:
        _store[session_key(request)] = {"filename": filename, "chunks": chunks}


def get_notes(request):
    return _store.get(session_key(request))


def clear_notes(request):
    with _lock:
        _store.pop(session_key(request), None)


def retrieve(request, question, limit=5):
    notes = get_notes(request)
    if not notes:
        return ""

    question_terms = set(re.findall(r"[a-zA-Z0-9_+#.-]{2,}", question.lower()))
    ranked = []
    for chunk in notes["chunks"]:
        terms = re.findall(r"[a-zA-Z0-9_+#.-]{2,}", chunk.lower())
        overlap = sum((Counter(terms) & Counter(question_terms)).values())
        if overlap:
            ranked.append((overlap, chunk))

    ranked.sort(key=lambda item: item[0], reverse=True)
    return "\n\n".join(chunk for _, chunk in ranked[:limit])[:_MAX_CONTEXT_CHARS]
