from django.shortcuts import render


# Create your views here.
def orders(request):
    return render(request, "event/orders.html")


def details(request):
    return render(request, "event/details.html")
