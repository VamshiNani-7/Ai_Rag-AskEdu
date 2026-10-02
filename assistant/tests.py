from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase
from django.urls import reverse

from .note_store import retrieve


class AssistantFlowTests(TestCase):
    def test_homepage_loads(self):
        response = self.client.get(reverse("index"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "CodeMentor")

    def test_txt_notes_are_retrievable_for_even_odd_question(self):
        notes = SimpleUploadedFile(
            "python-basics.txt",
            b"Use the modulo operator to check whether a number is even or odd.",
            content_type="text/plain",
        )
        response = self.client.post(reverse("upload_notes"), {"notes": notes})
        self.assertEqual(response.status_code, 200)
        context = retrieve(response.wsgi_request, "Write a Python program for even or odd")
        self.assertIn("modulo operator", context)

    def test_empty_question_is_rejected(self):
        response = self.client.post(
            reverse("ask"),
            data=b'{"question":""}',
            content_type="application/json",
        )
        self.assertEqual(response.status_code, 400)
        self.assertJSONEqual(response.content, {"ok": False, "message": "Ask a coding question first."})

    def test_greeting_returns_short_suggestions(self):
        response = self.client.post(
            reverse("ask"),
            data=b'{"question":"hi"}',
            content_type="application/json",
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Try asking")
        self.assertNotContains(response, "## Explanation")
