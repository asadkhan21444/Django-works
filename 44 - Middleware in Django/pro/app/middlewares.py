
# -----------Function base view---------------

# def my_fun_middleware(get_response):
#     print("One Time Initialzation")
    
#     def my_func(request):
#         print("This is before view")
#         response =get_response(request)
#         print("This is after views")
#         return response 
#     return my_func


# # ------output--------------

# One Time Initialzation : ------------> 1 time b chaligy   
# November 18, 2025 - 02:48:23
# Django version 5.2.8, using settings 'pro.settings'
# Starting development server at http://127.0.0.1:8000/
# Quit the server with CTRL-BREAK.

# WARNING: This is a development server. Do not use it in a production setting. Use a production WSGI or ASGI server instead.
# For more information on production servers see: https://docs.djangoproject.com/en/5.2/howto/deployment/
# This is before view
#  i m user informstions views!!     # da de view.py na ragi
# This is after views
# [18/Nov/2025 02:48:27] "GET /user/ HTTP/1.1" 200 243
# This is before view
#  i m user informstions views!!         # da de view.py na ragi
# This is after views
# [18/Nov/2025 02:51:36] "GET /user/ HTTP/1.1" 200 243

# ------------------------------------------------------------------
# ##################################################################
# ------------------------------------------------------------------

# from django.shortcuts import HttpResponse,render
# def my_fun_middleware(get_response):
#     print("One Time Initialzation")
    
#     def my_func(request):
#         print("This is before view")
#         # response = HttpResponse("Response from my_fun_middelware")-----> pa de ki view na ee dirct response warky kma che olki de ky
#         response = render(request,'app/uc.html')
#         print("This is after views")
#         return response 
#     return my_func



# ------------------Class Base Views-------------------

class MyClMiddleware:
    def __init__(self,get_response):
        self.get_response = get_response
        print("One Time Initialization............")
        
        
    def __call__(self,request):
        print("This is before the view")
        response = self.get_response(request)
        print("This is after the view")
        return response
    
    
    # ---------out put-----------
#     One Time Initialization............
# November 18, 2025 - 03:22:15
# Django version 5.2.8, using settings 'pro.settings'
# Starting development server at http://127.0.0.1:8000/
# Quit the server with CTRL-BREAK.

# WARNING: This is a development server. Do not use it in a production setting. Use a production WSGI or ASGI server instead.
# For more information on production servers see: https://docs.djangoproject.com/en/5.2/howto/deployment/
# This is before the view
#  i m user informstions views!!  -> da view.py na raze de  pa de  get_response bnty
# This is after the view
# [18/Nov/2025 03:22:19] "GET /user/ HTTP/1.1" 200 243

# class MyClMiddleware:
#     def __init__(self,get_response):
#         self.get_response = get_response
#         print("One Time Initialization............")
        
        
#     def __call__(self,request):
#         print("This is before the view")
#         response = self.get_response(request)
#         print("This is after the view")
#         return response

# class MyClMiddleware1:
#     def __init__(self,get_response):
#         self.get_response = get_response
#         print("One Time Initialization MyClMiddleware1............")
        
        
#     def __call__(self,request):
#         print("This is MyClMiddleware1 before the view")
#         response = self.get_response(request)
#         print("This is MyClMiddleware1 after the view")
#         return response
    
    
  
# class MyClMiddleware2:
#     def __init__(self,get_response):
#         self.get_response = get_response
#         print("One Time Initialization MyClMiddleware2............")
        
        
#     def __call__(self,request):
#         print("This is MyClMiddleware2 before the view")
#         response = self.get_response(request)
#         print("This is MyClMiddleware2 after the view")
#         return response
    
        
    
# class MyClMiddleware3:
#     def __init__(self,get_response):
#         self.get_response = get_response
#         print("One Time Initialization MyClMiddleware3............")
        
        
#     def __call__(self,request):
#         print("This is MyClMiddleware3 before the view")
#         response = self.get_response(request)
#         print("This is MyClMiddleware3 after the view")
#         return response
    
    
# # --------------output---------------
# One Time Initialization MyClMiddleware3............
# One Time Initialization MyClMiddleware2............
# One Time Initialization MyClMiddleware1............
# One Time Initialization............
# November 18, 2025 - 03:35:09
# Django version 5.2.8, using settings 'pro.settings'
# Starting development server at http://127.0.0.1:8000/
# Quit the server with CTRL-BREAK.

# WARNING: This is a development server. Do not use it in a production setting. Use a production WSGI or ASGI server instead.
# For more information on production servers see: https://docs.djangoproject.com/en/5.2/howto/deployment/
# This is before the view
# This is MyClMiddleware1 before the view
# This is MyClMiddleware2 before the view
# This is MyClMiddleware3 before the view
#  i m user informstions views!!
# This is MyClMiddleware3 after the view
# This is MyClMiddleware2 after the view
# This is MyClMiddleware1 after the view
# This is after the view
# [18/Nov/2025 03:35:15] "GET /user/ HTTP/1.1" 200 243
# This is before the view
# This is MyClMiddleware1 before the view
# This is MyClMiddleware2 before the view
# This is MyClMiddleware3 before the view
#  i m user informstions views!!
# This is MyClMiddleware3 after the view
# This is MyClMiddleware2 after the view
# This is MyClMiddleware1 after the view
# This is after the view
# [18/Nov/2025 03:38:44] "GET /user/ HTTP/1.1" 200 243




# -----------------------------------------------------------
# ===========================================================
# ===========================================================
from django.shortcuts import HttpResponse,render

class MyprocessMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response
        
        
    def __call__(self,request):
        response = self.get_response(request)
        return response
    
    def process_view(request, *args, **kwargs):
        print("This is process View - Before View")
        # return HttpResponse(" This is before the view ")  
        
        return None
    
    # -----------output-----------------
    # This is process View - Before View
    # i im home views!!!!!!!!
    # [18/Nov/2025 04:23:45] "GET /home/ HTTP/1.1" 200 219

        
        
        
# =====================================================
# =====================================================


