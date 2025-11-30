
from django.shortcuts import render
from django.http import HttpResponse

def students(req, **kwargs):
    status = kwargs.get('status')
    return HttpResponse(f"Im student of computer scince!!!!!    {status}")

