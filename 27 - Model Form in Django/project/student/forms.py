from django import forms
from student.models import Profile



# class Registration(forms.Form):
#     name =  forms.CharField(error_messages=
#                             {'required':'name is required'})
#     email = forms.EmailField(error_messages=
#                              {'required':'name is required'})
#     password = forms.CharField(error_messages=
#                                {'required':'name is required'},
#                                widget=forms.PasswordInput)  

# .............................................................................


# Model form in Django 
class Registration(forms.ModelForm):
    name = forms.CharField(max_length=100, required=False)
    confirm_password = forms.CharField()
    class Meta:  
        model = Profile
        fields = ['name', 'email', 'password']
        labels = {
                'name':'Enter your name', 
                'email':'Enter Your Email',
                }
        error_messages = {
            'email':{'required':'Email is Required'}
        }
        widgets = {
            'password':forms.PasswordInput(attrs={'class':
                                          'pwdclass'}),
     
        'name': forms.TextInput(attrs={'class':'myclass','placeholder':'Enter your name'}),
        'email':forms.TextInput(attrs={'class':'emailclass','placeholder':'Enter your eamil'})


        }