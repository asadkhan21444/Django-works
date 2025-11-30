from django.urls import path
from student.views import index,Teacher_form

urlpatterns = [

    path('index/', index, name='index'),
    path('Teacher_form/',Teacher_form, name='Teacher_form'),
]
