from django import forms
from appa.models import Student

class StudentForm(forms.ModelForm):
    class Meta:
        model =  Student
        fields = ['id','name','email','password']
        widgets = {
            'name':forms.TextInput(attrs={'class':'myclass'}),
            'password':forms.PasswordInput(attrs={'class':'mycalss'})
        }
        
