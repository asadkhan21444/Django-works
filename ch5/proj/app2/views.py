from django.shortcuts import render

# Create your views here.

def index(req):
    return render(req,'app2/index.html')


def home(req):
    return render(req,'app2/count.html')