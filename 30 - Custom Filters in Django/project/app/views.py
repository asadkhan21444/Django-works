from django.shortcuts import render

# Create your views here.
def index(req):
    context = {'data':'Hello I m django developer. And I aslo Create Website in Django'}
    return render(req,'app/index.html',context)