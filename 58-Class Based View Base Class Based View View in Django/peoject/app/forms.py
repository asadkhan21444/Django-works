from django import forms

class ContactForm(forms.Form):
    name = forms.CharField(
        max_length=100,
        label="Your Name",
        widget=forms.TextInput(attrs={
            "placeholder": "Enter your name",
            "class": "form-control"
        })
    )

    email = forms.EmailField(
        required=False,
        label="Your Email",
        widget=forms.EmailInput(attrs={
            "placeholder": "Enter your email",
            "class": "form-control"
        })
    )

    message = forms.CharField(
        label="Message",
        widget=forms.Textarea(attrs={
            "placeholder": "Enter your message",
            "rows": 4,
            "class": "form-control"
        })
    )
