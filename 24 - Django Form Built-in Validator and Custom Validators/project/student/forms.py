from django import forms
from django.core import validators

# custom validators

def starts_with_s(value):
    if value[0] != 's':
        raise forms.ValidationError('Email should Start s')


class Registration(forms.Form):
    name = forms.CharField(
        # Built In validators
        validators=[
            validators.MaxLengthValidator(10),
            validators.MinLengthValidator(3)])
    email = forms.EmailField(validators=[starts_with_s])
    password = forms.CharField( widget=forms.PasswordInput)