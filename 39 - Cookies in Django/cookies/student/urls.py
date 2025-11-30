from django.urls import path
from . import views as v

urlpatterns = [
    path('set/',v.setcookie,name='setcookie'),
    path('get/',v.getcookie,name='getcookie'),
    path('del/',v.delcookie,name='delcookie'),
    path('setigncookie/',v.setigncookie,name='setigncookie'),
    path('getsigned/',v.getsignedcookie,name='getsignedcookie'),
    
    
]
