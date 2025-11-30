# from django.shortcuts import render
# from django.views.generic.edit import CreateView
# from .models import Student
# # Create your views here.
# from django import forms
# class StudentCreateView(CreateView):
#     template_name = 'app/student_form.html'
#     model = Student
#     fields = ['name','email','password']
#     # success_url = '/thank/'
    
    
# # ------------------- forms customization------------------------


#     def get_form_kwargs(self):
#         return super().get_form_kwargs()
#         form.fields['name'].widget=forms.TextInput(attrs={'class':'myclass'})
#         form.fields['password'].widget = forms.PasswordInput(attrs={'class':'mypass'})
#         return form



from django.shortcuts import render
from django.views.generic.edit import CreateView
from .models import Student
from django import forms

class StudentCreateView(CreateView):
    template_name = 'app/student_form.html'
    model = Student
    fields = ['name','email','password']
    # success_url = '/thank/'

    
    # ------ Form Customization Sahih Method -------
    def get_form(self):
        form = super().get_form()
        form.fields['name'].widget = forms.TextInput(attrs={'class': 'myclass'})
        form.fields['password'].widget = forms.PasswordInput(attrs={'class': 'mypass'})
        form.fields['email'].widget = forms.EmailInput(attrs={'class': 'myemail'})
        return form
