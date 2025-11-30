from django.shortcuts import render
from core.models import Page, Post, Song
from django.contrib.auth.models import User 
# Create your views here.


def home(req):
    
    return render(req,'core/home.html')
    


def shows_user_data(req):
    data1 =  User.objects.all()
    data2 =  User.objects.filter(email="aliyanhassankhan2@gmail.com")
    data2 =  User.objects.filter(page__pcat='online platform')
    data2 =  User.objects.filter()
    return render(req,'core/user.html',{'data1':data1,'data2':data2})

def shows_page_data(req):
    return render(req,'core/page.html')

def shows_post_data(req):
    return render(req,'core/post.html')

def shows_song_data(req):
    return render(req,'core/song.html')