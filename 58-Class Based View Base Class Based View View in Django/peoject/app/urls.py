from django.urls import path
from app import views

urlpatterns = [
    # path('', views.homefunviews, name='home'),
    # path('about/', views.aboutfuncview, name='about'),
    # path('news/<str:template_name>/', views.newsfuncview, name='news'),

    # path('contact/', views.contactfuncview, name='contact'),

    # path('fun1/', views.myfunviews1, name='fun1'),
    # path('fun2/', views.myfunviews2, name='fun2'),
    
    # ----------------- Class Base View---------------------
    path('cl1/', views.MyClassView1.as_view(), name='MyClassView1'),
    path('cl2/', views.MyClassView2.as_view(), name='MyClassView2'),
    path('cl3/', views.HomeClassView.as_view(), name='HomeClassView'),
    path('cl4/', views.AboutClassView.as_view(), name='AboutClassView'),
    path('cl5/', views.NewsClassView.as_view(), name='NewsClassView'),
    
]
