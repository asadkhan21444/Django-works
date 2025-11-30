from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse



def asad(req,**kwargs):
    status = kwargs.get('status')
    return HttpResponse(F"THI IS APP NUMBER 5")

