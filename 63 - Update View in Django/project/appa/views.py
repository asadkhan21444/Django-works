from django.shortcuts import render
from django.views.generic.edit import UpdateView
from .models import Student
from django import forms
from . forms import StudentForm
# Create your views here.

class StudentUpdateView(UpdateView):
    model = Student 
    
    fields = ['name','email','password']