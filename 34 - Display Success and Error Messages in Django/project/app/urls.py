from django.urls import path
from app.views import home,registeration
urlpatterns = [
    path('home/',home,name='home'),
    path('registeration/',registeration,name='registeration'),
]
