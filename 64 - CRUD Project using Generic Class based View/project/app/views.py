from django.shortcuts import render
from django.views.generic import ListView,DeleteView,CreateView,UpdateView,DetailView
from app.models import Student
# Create your views here.
class StudentCreateView(CreateView):
    model = Student
    fields = ['name','email','password']
    success_url = '/student/'
    
    
    
class StudentListView(ListView):
    model = Student
    context_object_name = 'students'