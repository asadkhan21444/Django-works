
######### 1st page #############

from django.shortcuts import render
from django.http import HttpResponse


# Create your views here.
def home(request):
    return HttpResponse("Home Page!")

def myfunction(request):
    return HttpResponse("Hello World!")

def learn_django(request):
    dj = ("<h1> LEARN DJANGO!</h1> \n","fdagadgagadgadfggggggggggggggggggggggggggggggggggggdafasdfasdg")
    return HttpResponse(dj)

def maths(request):
    a = 21
    b = 34
    c = a+b
    return HttpResponse(c)
