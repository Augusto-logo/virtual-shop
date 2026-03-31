from django.http import JsonResponse
from django.urls import path


def health_django(_request):
    return JsonResponse({"status": "ok"})

urlpatterns = [
    path("health-django/", health_django),
]
