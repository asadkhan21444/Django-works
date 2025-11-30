from django.shortcuts import render
from app.forms import CreatePostForm
# Create your views here.
def home(req):
    form = CreatePostForm()
    return render(req, 'app/home.html',{'form':form})