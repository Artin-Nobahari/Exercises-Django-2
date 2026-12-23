from django.urls import path

from .views import *

app_name = "order"

urlpatterns = [
    path("", orders, name="orders"),
    path("details/", details, name="details"),
]
