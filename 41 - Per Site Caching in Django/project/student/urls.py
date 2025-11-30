from django.urls import path

from . import views as v

urlpatterns = [
    path("caching/",v.caching,name="caching"),
]
