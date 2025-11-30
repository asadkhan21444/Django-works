from django.shortcuts import render
from django.template.response import TemplateResponse

# Create your views here.
def home(req):
    print(" i im home views!!!!!!!!")
    return render(req,'app/home.html')



def math(req):
    print("i m math page!!!!!!!!!!")
    a = 10/2
    return render(req,'app/math.html',{'a':a})


def user(req):
    print(" i m user informstions views!!")
    context = {'name':"Asad"}
    return TemplateResponse(req,'app/user.html',context)