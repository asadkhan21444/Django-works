# core/views.py
from django.shortcuts import render
from core.models import Student

def home(req):
    students = Student.objects.all()  # get all students from DB
    # students = Student.objects.filter(name__exact="khan")
    # students = Student.objects.filter(name__iexact="khan")
    # students = Student.objects.filter(name__contains="s") 
    # students = Student.objects.filter(id__in=[1, 5, 7])
    students = Student.objects.filter(marks__gt=3) 
    print("student_data",students)
    return render(req, 'core/home.html', {'student_data': students})
