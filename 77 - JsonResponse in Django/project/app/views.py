from django.shortcuts import render,HttpResponse
from django.http import JsonResponse
from django.views import View
from app.models import Product
# Create your views here.


# def home_view(req):
#     return HttpResponse('Home Page')



# -----------------json form---------------------

def home_view(req):
    data = {
        'message':'Home Page',
        'Status': 'success '
    }
    
    return JsonResponse(data)

# -------------- change status code------------

# def home_view(req):
#     data = {
#         'message':'Home Page',
#         'Status': 'success '
#     }
    
#     return JsonResponse(data,status='201')


# ------------- without dic---------------

# def home_view(req):
#     data = ['asad','khan','batara']
    
#     return JsonResponse(data,safe=False)

# --------------how add custom header--------

# def home_view(req):
#     data = {
#         'message':'Home Page',
#         'Status': 'success '
#     }
#     response = JsonResponse(data)
#     response['X-custome header'] = 'Custome header'
#     return response


# --------- model data ba snga json ki ligy-------
from django.core.serializers import serialize


# def home_view(req):
#     products = serialize('json',Product.objects.all())
#     return JsonResponse(products,safe=False)

# def home_view(req):
#     products = list(Product.objects.values('id','name','price'))
#     return JsonResponse(products,safe=False)


# ====================class base views=================
from django.views import View



# class MyHomeView(View):
#     def get(self,*args, **kwargs):
        
#         products = list(Product.objects.values('id','name','price'))
#         return JsonResponse(products,safe=False)

class MyHomeView(View):
    def get(self, request, *args, **kwargs):
        products = list(Product.objects.values('id', 'name', 'price'))
        return JsonResponse(products, safe=False)