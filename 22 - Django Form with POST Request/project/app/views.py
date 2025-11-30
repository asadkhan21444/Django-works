from django.shortcuts import render
from app.forms import Registration
from django.http import HttpResponseRedirect

# Create your views here.

def register(request):
    if request.method == 'POST':
       form = Registration(request.POST)
       if form.is_valid():
           name =form.cleaned_data['name']
           email =form.cleaned_data['email']
           password =form.cleaned_data['password']
           print('Name:',name)
           print('email:',email)
           print('password:',password)
           return HttpResponseRedirect('/succ')

      
    else:
        form = Registration
    return render(request, 'app/register.html',{'form':form})


def reg_succ(request):
    return render(request, 'app/success.html')