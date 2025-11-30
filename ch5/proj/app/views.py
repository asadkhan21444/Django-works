from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

########### 1st ################
# without using tsmplates

# def learn_django(req):
#     return HttpResponse('learn django for web devep')

###################### using tamplates ##############

def learn_django(req):
    #return render(req,template_name, context=dict_name, context_type=MIMI_TYPE,
    #             status=None, using=None)
    return render(req,'app/django.html')

def learn_api(req):
    return render(req,'app/fastapi.html')
