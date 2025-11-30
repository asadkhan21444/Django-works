from django.shortcuts import render

# Create your views here.

def about(req):
    return render(req,'about.html')


def home(req):
    return render(req,'home.html')

def index(req):
    return render(req,'index.html')

