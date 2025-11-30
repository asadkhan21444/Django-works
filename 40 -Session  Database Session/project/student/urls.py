from django.urls import path
from . import views as v

urlpatterns = [
    path("check/",v.checktestcookie,name='checktestcookie'),
    path("delseession/",v.delseession,name='delseession'),
    path("deltest/",v.deltestcookie,name='deltestcookie'),
    path("flush/",v.flushsession,name='flushsession'),
    path("sessionmethod/",v.sessionmethod_view,name='sessionmethod_view'),
    path("setsession/",v.setsession,name='setsession'),
    path("settestcookie/",v.settestcookie,name='settestcookie'),
  
]
