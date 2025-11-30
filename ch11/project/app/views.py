from django.shortcuts import render

# Create your views here.

def base(req):
    return render(req,'app/base.html')


def home(req):
    return render(req, 'app/home.html')