
from django.urls import path
from app1.views import students

urlpatterns = [
    path('stu/',students, {'status':'OK YOUR STUDENT OF CS!!!!!!!!!'})
]
