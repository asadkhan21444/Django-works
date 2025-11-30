from django.urls import path
from app.views import register,reg_succ

urlpatterns = [
    path('register/',register, name='register'),
    path('succ/', reg_succ, name='reg_succ'),
]
