from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.


def myapp3(request):
    return HttpResponse("My App 3")


def myapp3_me(request):
    return HttpResponse ("this is my app and me")