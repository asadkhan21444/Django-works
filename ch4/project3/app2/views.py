from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def employee(req,**kwargs):
    status = kwargs.get('status')
    return HttpResponse(f"I m employee of google compnay .{status}")

