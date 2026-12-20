from django.urls import path

from .views import *


app_name = "payment"

urlpatterns = [
    path("gateway/", gateway, name="gateway"),
    path("zarinpal/", zarinpal, name="zarinpal"),
    path("verify/", verify, name="verify"),
]
