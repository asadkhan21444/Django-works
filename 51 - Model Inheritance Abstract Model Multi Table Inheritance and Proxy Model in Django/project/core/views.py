from django.shortcuts import render
from core.models import Student

# Create your views here.
def home(req):
    students = Student.objects.all()
    
    context = {   
        'student_data': students,
    }
    
    return render(req,'core/home.html',context)