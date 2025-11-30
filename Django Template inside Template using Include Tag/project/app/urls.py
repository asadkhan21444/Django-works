from django.urls import path

from app.views import home, about , index


urlpatterns = [
    path('about/',about, name='about'),
    path('home/',home, name='home'),
    path('index/',index, name='index'),
]
