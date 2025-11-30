from django.shortcuts import render
from school.models import Student,Teacher
from django.db.models import Q
# Create your views here.
def home(req):
    all_data = Student.objects.all()
    # all_data = Student.objects.filter(city="buner")    -> kam de da buner de haga 
    
    # all_data = Student.objects.exclude(city="buner") --> kma chy da buner nade haga print kai
    # all_data = Student.objects.order_by('marks') -> che km der ee khaga ba sir ki ee 
    # all_data = Student.objects.order_by('-marks')  -> che km lag ee khaga ba sir ki ee 
    # all_data = Student.objects.order_by('name') -> alphabitic order 
    # all_data = Student.objects.order_by('name')
    # all_data = Student.objects.order_by('?')
    # all_data = Student.objects.order_by('name').reverse()
    # all_data = Student.objects.order_by('name')[0:5] ---------> 0 coloum 5 print ka
    # all_data = Student.objects.values() -> de ky mongla toly value dict form ky raky 
    # all_data = Student.objects.values('name','city') name aw city ba hi bas
    # all_data = Student.objects.values_list()    -> touple ki ba values raky 
    # all_data = Student.objects.values_list('name','city',named=True)
# ------------------------------------------------------------------------------------


    # ------------------ union-------------------------------
    # ---------------common--------------------------- 
    # qs1 = Student.objects.values_list('name','city',named=True) 
    # qs2 = Teacher.objects.values_list('name','city',named=True)
    # all_data = qs2.union(qs1)
    
    
    # ---------------------union-------------------------- 
    # ---------------------- mix -------------------------
    # qs1 = Student.objects.values_list('name','city',named=True)
    # qs2 = Teacher.objects.values_list('name','city',named=True)
    # all_data = qs2.union(qs1, all=True)
    
    
    # ----------------intersection------------------------
    # qs1 = Student.objects.values_list('name','city',named=True)
    # qs2 = Teacher.objects.values_list('name','city',named=True)
    # all_data = qs2.intersection(qs1)
    
    
    # ----------------difference------------------------
    qs1 = Student.objects.values_list('name','city',named=True)
    qs2 = Teacher.objects.values_list('name','city',named=True)
    all_data = qs2.difference(qs1)
    print("all_data",all_data) 
    
    
    return render(req,'school/home.html',{'all_data':all_data})