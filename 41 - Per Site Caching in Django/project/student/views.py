from django.shortcuts import render

# Create your views here.
def caching(req):
    return render(req,'student/caching.html')
