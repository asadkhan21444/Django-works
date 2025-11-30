"""
URL configuration for project2 project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

############ first methods ############ alis ky through
# from django.contrib import admin
# from django.urls import path
# from app2 import views as ap2
# from app3 import views as ap3
# urlpatterns = [
#     path('admin/', admin.site.urls),
#     path('', ap2.home, name='home'),
#     path('app', ap2.myapp2, name='myapp2'),
#     path('app3', ap3.myapp3, name='myapp3'),
#     path('appme3', ap3.myapp3_me, name='myapp3_me'),
# ]

#################################################

########### 2nd method put the function name #########

from django.contrib import admin
from django.urls import path
from app2 .views import home,  myapp2
from app3.views import myapp3,myapp3_me
urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),
    path('app/',myapp2, name='myapp2'),
    path('app3/',myapp3, name='myapp3'),
    path('appme3/',myapp3_me, name='myapp3_me'),
]
