from django.shortcuts import render

# Create your views here.
def django(req):
    return render(req,'core/django.html')

def index(req):
    return render(req, 'core/index.html')