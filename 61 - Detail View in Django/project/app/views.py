from django.shortcuts import render
from django.views import View
from app.models import Student
# Create your views here.

class SingleStudent(View):
    def get(self,request,pk):
        Single_Student = Student.objects.get(pk=pk)
        
        return render(request,'app/s_student.html',{'Single_Student':Single_Student})