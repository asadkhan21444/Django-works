from django.shortcuts import render

# Create your views here.
def under(req):
    return render(req, 'us/under.html')