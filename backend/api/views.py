from django.shortcuts import render
from django.http import JsonResponse
import json

# Create your views here.

def api_home(request, *args, **kwargs):
    return JsonResponse({"message": "Hello World"}, status=200)
