from django.urls import path
from . import views as View

urlpatterns = [
    path('', View.home, name='home'),
    path('login/', View.login_view, name='login'),
    path('register/', View.register_view, name='register'),
    path('activate/<str:uidb64>/<str:token>/',View.activate_account,name='activate'),
    # Actual reset link with token
    path('password_reset/', View.password_reset_request_view, name='password_reset'),

    path('password_reset_confirm/<uidb64>/<token>/',
         View.password_reset_confirm_view,
         name='password_reset_confirm'),
]
