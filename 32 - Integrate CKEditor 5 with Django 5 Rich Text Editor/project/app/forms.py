from django import forms
from app.models import Post
from django_ckeditor_5.widgets import CKEditor5Widget

class CreatePostForm(forms.ModelForm):

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["content"].required = False
    class Meta:
        model = Post
        fields = ['title','content']
       
    # method 1   
#         widgets = {
#             "content": CKEditor5Widget(
#                 attrs={"class": "django_ckeditor_5"}, config_name="comment"
#             )
#         }
# ...............................................

#     method 2


        content = CKEditor5Widget(attrs={"class": "django_ckeditor_5"}, config_name="extends")