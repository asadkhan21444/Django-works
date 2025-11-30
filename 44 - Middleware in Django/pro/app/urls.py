from django.urls import path
from . import views as v

urlpatterns = [
    path("home/",v.home,name="home"),
    path("math/",v.math,name="math"),
    path("user/",v.user,name="user"),
]
