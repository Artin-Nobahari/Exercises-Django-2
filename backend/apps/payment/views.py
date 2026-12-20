from django.shortcuts import render
from django.shortcuts import redirect
from django.conf import settings
from django.utils.translation import gettext_lazy as _
from django.http import HttpResponse

from .payment import PaymentGateway

# Create your views here.


def gateway(request):
    if request.method == "POST":
        gateway = request.POST.get("gateway")

        if gateway == "zarinpal":
            zarinpal(request)
            

    return render(request, "payment/gateway.html")


def zarinpal(request):
    gateway = PaymentGateway.ZarinPal(
        settings.PAYMENT_GATEWAYS["zarinpal"]["merchant_id"],
        mode="sandbox",
    )
    payment = gateway.request_payment(
        amount=1000,
        description="purchasing from the website",
        callback_url=''
    )

    return HttpResponse(payment)


def verify(request):
    return render(request, 'payment/verify.html')