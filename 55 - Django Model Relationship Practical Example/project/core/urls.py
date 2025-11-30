from django.urls import path
from . import views as view



urlpatterns = [
    path('',view.home,name='home'),
    path('user/',view.shows_user_data,name='user'),
    path('page/',view.shows_page_data,name='page'),
    path('post/',view.shows_post_data,name='post'),
    path('song/',view.shows_song_data,name='song'),
]
