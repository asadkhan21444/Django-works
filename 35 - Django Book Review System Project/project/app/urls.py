from django.urls import path
from . import views


urlpatterns = [
    path('', views.book_list, name='book-list'),  
    path('bc/', views.book_create, name='book-create'),
    path('bd/<int:pk>/',views.book_details,name='book-details'),
    path('book/<int:pk>/edit/', views.book_update,name='book-update'),
    path('book/<int:pk>/delete/',views.book_delete,name='book-delete'),
]
