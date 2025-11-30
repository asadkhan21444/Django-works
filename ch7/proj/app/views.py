from django.shortcuts import render
import datetime
# Create your views here.
# def home(req):
#     return render(req,'app/home.html')
# ////////////////////////////////////////
# def index(req):
#     return render(req, 'app/index.html')
# ........................................


#  variable in Django 

# .......Example 1

# def home(req):
#     return render(req,'app/home.html',context={'name':'Django'})

# ........................................................
# # ...................Example 2
# def home(req):
#     name = 'Django',
#     duration = '2 months',
#     seats = 12
#     course_detials = {'na':name,'du':duration,'se':seats}
#     return render(req,'app/home.html', course_detials)

# .........................................................

# ..............Example of Filters - 3

# def home(req):
#     return render (req,'app/home.html', context= {'name':'Django','desc':'Django is best web frameworks'})


# .......................................................

# # .................Date_time................

# def home(req):
#     d = datetime.datetime.now()

#     return render(req,'app/home.html',{'dt':d})
# ............................................................

# ................float................. 

# def home(req):
   
#     return render(req,'app/home.html',{'p1':233333.3,
#                                        'p2':434.3,
#                                        'p3':13.4,
#                                        'p4':34.4
#                                        })

# ................................................


# ..................floating format
# def home(req):
#     return render(req,'app/home.html',{'p1':233333.3,
#                                        'p2':434.3,
#                                        'p3':13.4,
#                                        'p4':34.4
#                                        })

# ..................................................

#  ........................ If Tag -1


# def home(req):
#     return render(req,'app/home.html',{'name':True}) 

# #  ........................ If Tag -2


# def home(req):
#     return render(req,'app/home.html',{'name':'Django'})
# 
#  
#  ........................ If Tag -3  AND


# def home(req):
#     return render(req,'app/home.html',{'name':'Django', 'seat': 10}) 


#  ........................ If Tag - 4 OR


# def home(req):
#     return render(req,'app/home.html',{'name':'Django','seat':12}) 


# #  ........................ If Tag -5 NOT


# def home(req):
#     return render(req,'app/home.html',{'name':'Django'}) 


# .......................................................
# /////////////////////// condition /////////////////////

# def home(req):
#     return render(req,'app/home.html',{'name':'Django'}) 

# .................................................

# # /.................FOR LOOP TAG.................

# def home(req):
#     students = {'names':['asad','khan','saad','arif']}
#     return render(req,'app/home.html',context=students)

# ..................................................

# ............COMPLEX DATA EXAMPLE....................

def home(req):
    stu = {
        'stu1':{'name':'asad','roll':101},
        'stu2':{'name':'khan','roll':102},
        'stu3':{'name':'saad','roll':103},
        'stu4':{'name':'waqas','roll':104}
       }

    
    students = {'student':stu}
    return render(req,'app/home.html',context=students)