from django.urls import path, include
from django.http import JsonResponse


def health(request):
    return JsonResponse({"status": "ok", "service": "ms2-stock"})


urlpatterns = [
    path("health/", health),
    path("", include("inventory.urls")),
]
