from django.shortcuts import render
from app.forms import ProfileForm
from app.models import Profile
# Create your views here.
def home(req):
    form = ProfileForm()
    return render(req,'app/home.html',{'form':form})