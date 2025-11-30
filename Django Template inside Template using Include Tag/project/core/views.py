from django.shortcuts import render

# Create your views here.
def django(req):
    return render(req, 'django.html',{'name':'Django with Asad'})

def python(req):
    return render(req, 'python.html')