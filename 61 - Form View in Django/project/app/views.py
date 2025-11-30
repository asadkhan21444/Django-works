from django.shortcuts import render,HttpResponse
from django.views.generic.edit import FormView
from django.contrib import messages
from app.models import Student

# Create your views here.


from app.forms import StudentForm,FormStudent
class StudentForm(FormView):
    template_name = 'app/contact.html'
    form_class = StudentForm
    success_url = '/thank/'
    # initial = {'name':'Enter Your name','email':'Enter Your name','msg':'Enter the msg'}
    def form_valid(self, form):
        print(form)
        print(form.cleaned_data['name'])
        print(form.cleaned_data['email'])
        print(form.cleaned_data['msg'])
        return super().form_valid(form)
        # return HttpResponse("Thank You for Submiiting!!!!!!!!!!!!!!!!!!!!!")
    
    
    # ---------------invalid form dapara-----------
    
    def form_invalid(self, form):
        messages.error=['there was in error your form submission']
        
        return super().form_valid(form)

class StudentFormView(FormView):
    template_name = 'app/register.html'
    form_class = FormStudent
    success_url = '/register/'
    def form_valid(self, form):
        name = form.cleaned_data['name']
        roll = form.cleaned_data['roll']
        course = form.cleaned_data['course']
        student = Student(
            name = name,
            roll = roll,
            course = course
        )
        student.save()
        return HttpResponse("Thank You for Submiiting!!!!!!!!!!!!!!!!!!!!!")
    
    
    # ---------------invalid form dapara-----------
    
    def form_invalid(self, form):
        messages.error=['there was in error your form submission']
        
        return super().form_valid(form)