from django.shortcuts import render
from student.forms import Registration
from student.models import Profile
from django.http import HttpResponseRedirect

# Create your views here.
def index(req):
    form = Registration()
    if req.method == "POST":
        form = Registration(req.POST)
        if form.is_valid():
            nm = form.cleaned_data['name']
            em = form.cleaned_data['email']
            pw = form.cleaned_data['password']
            
            # syntax :- Save(commit= False/True)
            # Saving data into database

            user = Profile(name = nm, email = em, password = pw)
            user.save()

            return HttpResponseRedirect('/index')

            
    

    return render(req, 'student/index.html',{'form':form})