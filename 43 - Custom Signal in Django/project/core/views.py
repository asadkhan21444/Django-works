from django.shortcuts import render,HttpResponse
from core import signals
# Create your views here.
def home(request):
    signals.notification.send(sender=None,request=request,user=["Offical","Page!!"])
    return HttpResponse("this is Home page!")