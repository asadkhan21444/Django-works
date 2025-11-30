from django.shortcuts import render

# Create your views here.
def base(req):
    return render(req,'core/base.html')


def home(req):
    return render(req, 'core/home.html')