from django.shortcuts import render
from student.models import Profile
# Create your views here.
def all_data(req):
    all_students = Profile.objects.all()
    print(all_students)
    return render(req, 'student/all.html',{'students': all_students})

#  for single students

def single_data(req):
    # single_students = Profile.objects.get(pk=1)
    single_students = Profile.objects.get(id=1)   # also write id
    single_students = Profile.objects.get(name="khan")   # da kam nom data gure dase ba mila v gi
    print(single_students)
    return render(req, 'student/single.html',{'student': single_students})