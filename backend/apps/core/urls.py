from django.urls import path

from .views import *

app_name = "core"

urlpatterns = [
    path("", home, name="home"),
    path("about-us", about_us, name="about_us"),
    path("contact-us", contact_us, name="contact_us"),
]
