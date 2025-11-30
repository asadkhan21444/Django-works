from django.urls import path
# from app.views import registration,login
from app.forms import Registration, Login

urlpatterns = [
    path('register/',Registration, name='registration'),
    # path('login/', Login, name='Login'),
]
