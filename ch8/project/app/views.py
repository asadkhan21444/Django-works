from django.shortcuts import render

# Create your views here.

# ------------Static- lecture --------------

def index(req):
    return render(req, 'app/index.html',{'name':'Django'})