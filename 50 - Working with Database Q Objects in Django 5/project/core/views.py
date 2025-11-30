from django.shortcuts import render
from core.models import Student
from django.db.models import Q

def home(req):
    # students = Student.objects.all()
    # students = Student.objects.filter(Q(id=2) & Q(roll=2)),
    # students = Student.objects.filter(Q(id=2) | Q(roll=2)),
    # students = Student.objects.filter(~Q(id=2)),  #---> da km id che 2 da haga nor tool print ka
    
    
    
    
    
    
    # ----------------Working with Database Limit QuerySet in Django----------------------
    
    
    students = Student.objects.all()[:5]         # da 1 na 5 pure data mila v gi
    students = Student.objects.all()[5:10]         # da  6 na 10 pure data mila v gi
    students = Student.objects.all()[3:10:3]         # da 3  na 10  pure mix 3 gape data mila v gi
    students = Student.objects.all()[5:10]         # da  na 10 pure data mila v gi
    context = {
        'student':students
    }
    return render(req, 'core/home.html', context)
