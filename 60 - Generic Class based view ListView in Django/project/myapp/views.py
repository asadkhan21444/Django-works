from django.shortcuts import render
from django.views import View
from myapp.models import Student
# Create your views here.



#  ---------------- Base class base views-------------------------
class AllStudentView(View):
    def get(self,request):
        all_student = Student.objects.all()
        return render(request,'myapp/all_student.html',{'all_student':all_student})
    


# -------------------------Generic ---------------------------
from django.views.generic.list import ListView

class StudentListViews(ListView):
    model = Student
    
class StudentListViews1(ListView):
    model = Student
    template_name_suffix = '_all'  # --> bal templates ba juere da student_All pa nom bnty
    
    
    ordering = ["name"] #-> using da de dapra de chy sumra name de ha toll order ky raly
    ordering = ["course"] #-> using da de dapra de chy sumra course de ha toll order ky raly
    
    
class StudentListViews2(ListView):
    model = Student
    template_name = 'myapp/totalstudent.html'
    context_object_name = 'students'
     
    def get_queryset(self):
        return Student.objects.filter(course="java")
        # return Student.objects.order_by("name")
        # return Student.objects.only("name")
  
    def get_context_data(self, *args,**kwargs):
        context = super().get_context_data(*args,**kwargs)
        context ['django_student'] = Student.objects.filter(course="Django")  
        return context
    
    def get_template_names(self):
        if self.request.COOKIES.get('user') == 'asad':
            template_name = 'myapp/asad.html'
            
        else:
            template_name = self.template_name
        return[template_name]