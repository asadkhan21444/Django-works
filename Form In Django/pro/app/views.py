from django.shortcuts import render
from app.forms import Registration, login

# Create your views here.
def registration(req):
    fm = Registration()
    return render(req, 'app/registration.html',{'form':fm})


# def Login(req):
#     fm = Login()
#     return render(req, 'app/login.html',{'form':fm})
