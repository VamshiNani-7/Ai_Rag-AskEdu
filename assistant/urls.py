from django.urls import path

from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("ask/", views.ask, name="ask"),
    path("upload/", views.upload_notes, name="upload_notes"),
    path("clear-notes/", views.clear_notes, name="clear_notes"),
]
