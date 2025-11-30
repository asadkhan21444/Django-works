from django.shortcuts import render
from core.models import Student

# Create your views here.
def home(req):
    student_data = Student.objects.get(pk=1)
    print('student_data:',student_data)
        
    return render(req,'core/home.html',{'student':student_data})