from django.shortcuts import render
from student.forms import StudentRegistration, TeacherRegistration
# Create your views here.
def index(req):
    if req.method == 'POST':
        form = StudentRegistration(req.POST)
        if form.is_valid():
            form.save()

    else:
        form = StudentRegistration()
    return render(req, 'student/index.html',{'form':form})

def Teacher_form(req):
    if req.method == 'POST':
        if req.method == 'POST':
            form = TeacherRegistration(req.POST)
        if form.is_valid():
            form.save()
    else:
        form = TeacherRegistration()
    return render(req, 'student/teacher.html',{'form':form})

