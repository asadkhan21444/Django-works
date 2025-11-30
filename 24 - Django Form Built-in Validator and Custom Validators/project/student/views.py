from django.shortcuts import render
from student.forms import Registration
# Create your views here.


def index(req):
    fm = Registration()
    return render(req, 'student/index.html',{'form':fm})
