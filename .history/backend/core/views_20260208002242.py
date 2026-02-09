from django.shortcuts import render

# Create your views here.
from django.http import JsonResponse


def test_api(request):
    return JsonResponse({
        "status": "OK",
        "message": "API Django fonctionne"
    })
