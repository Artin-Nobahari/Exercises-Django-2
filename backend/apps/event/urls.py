from django.urls import path

from .views import *

app_name = "event"

urlpatterns = [
    path("", events, name="events"),
    path("details/", details, name="details"),
]
