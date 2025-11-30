from django.urls import path
from app.views import  about  ,index, home 

urlpatterns = [
  
    path('about/',about, name='about'),
    path('index/',index,name='index'),
    path('home/',home,name='home'),
   
]
