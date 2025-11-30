from django.shortcuts import render

# Create your views here.
def django(req):
    return render(req, 'app1/django.html')


def index(req):
    return render(req, 'app1/index.html')