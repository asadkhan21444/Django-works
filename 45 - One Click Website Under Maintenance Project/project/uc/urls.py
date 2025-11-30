from django.urls import path
from . import views as v

urlpatterns = [
    path("us/",v.under,name="name"),
]
