from django.urls import path
from student.views import home,profile

urlpatterns = [
    path('',home, name="home"),
    # path('pro/<my_id>',profile, name="profile"),
    # path('pro/<int:my_id>',profile, name="profile"),
    path('pro/<int:my_class>/<int:my_id',profile,name="profile"),
]


