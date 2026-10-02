import json

from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.http import require_GET, require_POST

from .ai_service import generate_answer
from .note_store import clear_notes as remove_notes
from .note_store import extract_text, get_notes, retrieve, save_notes


@require_GET
def index(request):
    notes = get_notes(request)
    return render(request, "index.html", {"notes": notes})


@require_POST
def upload_notes(request):
    uploaded_file = request.FILES.get("notes")
    if not uploaded_file:
        return JsonResponse({"ok": False, "message": "Choose a PDF or TXT file first."}, status=400)

    try:
        text = extract_text(uploaded_file)
        save_notes(request, uploaded_file.name, text)
    except ValueError as exc:
        return JsonResponse({"ok": False, "message": str(exc)}, status=400)
    return JsonResponse({"ok": True, "filename": uploaded_file.name, "characters": len(text)})


@require_POST
def clear_notes(request):
    remove_notes(request)
    return JsonResponse({"ok": True})


@require_POST
def ask(request):
    try:
        payload = json.loads(request.body or "{}")
    except json.JSONDecodeError:
        return JsonResponse({"ok": False, "message": "Invalid request."}, status=400)

    question = str(payload.get("question", "")).strip()
    if not question:
        return JsonResponse({"ok": False, "message": "Ask a coding question first."}, status=400)
    if len(question) > 4000:
        return JsonResponse({"ok": False, "message": "Please keep questions under 4,000 characters."}, status=400)

    retrieved_notes = retrieve(request, question)
    result = generate_answer(question, retrieved_notes)
    if not result["ok"]:
        return JsonResponse(result, status=503)
    return JsonResponse({"ok": True, "answer": result["answer"], "used_notes": bool(retrieved_notes)})
