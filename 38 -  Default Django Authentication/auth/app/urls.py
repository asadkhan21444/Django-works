from django.urls import path
from . import views as view

urlpatterns = [
    path("register/",view.register_view,name='register'),
    path("login/",view.login_view,name='login'),
    path("dashboard/",view.dashboard_view,name='dashboard'),
    path("logout/",view.logout_view,name='logout'),
    
]
