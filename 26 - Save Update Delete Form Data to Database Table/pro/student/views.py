from django.shortcuts import render
from student.forms import Registration
from django.http import HttpResponseRedirect
from student.models import Profile


def index(req):
    form = Registration()  # Initialize form for GET requests
    
    if req.method == "POST":
        form = Registration(req.POST)
        if form.is_valid():
            # Corrected: changed_data -> cleaned_data
            nm = form.cleaned_data['name']
            em = form.cleaned_data['email']
            pw = form.cleaned_data['password']


            # # 1 -save data into Database
            user = Profile(name = nm, email = em, password = pw)
            user.save()
# ---------------------------------------------------------------------
            # # 2 - update data into database
            user = Profile(id= 2,name = nm, email = em, password = pw)
            user.save()
# ---------------------------------------------------------------------
            # # delete data into database
            user = Profile(id= 1)
            user.delete()

            return HttpResponseRedirect('/index') 
    
    return render(req, 'student/index.html', {'form': form})