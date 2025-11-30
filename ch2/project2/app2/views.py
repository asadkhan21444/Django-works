from django.shortcuts import render
from django .http import HttpResponse
# Create your views here.

def home(request):
    return HttpResponse("Home page")

def myapp2(request):
    return HttpResponse("This is App2")