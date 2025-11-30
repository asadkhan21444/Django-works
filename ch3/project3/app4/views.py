from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

def learn_django(req):
    return HttpResponse("<h1> Learn Django</h1>"    )


def learn_python(req,**kwargs):
    status =kwargs.get('status')
    return HttpResponse(f"LREAN PYTHON {status}!!!!!")


def learn_java(req,**kwargs):
    status =kwargs.get('status')
    return HttpResponse(f"LREAN  JAVA   {status}!!!!!")