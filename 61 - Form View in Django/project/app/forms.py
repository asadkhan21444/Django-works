from django import forms

from app.models import Student

class StudentForm(forms.Form):
    name = forms.CharField(max_length=200)
    email = forms.EmailField()
    msg = forms.CharField(widget=forms.Textarea)
    
    
class FormStudent(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['name','roll','course']
    
    
    