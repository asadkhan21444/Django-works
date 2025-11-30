from django.shortcuts import render

# Create your views here.
def checktestcookie(req):
    response = render(req,'student/checktestcookie.html')
    return response

def delseession(req):
    response = render(req,'student/delsession.html')
    return response

def deltestcookie(req):
    response = render(req,'student/deltestcookie.html')
    return response


def flushsession(req):
    response = render(req,'student/flushsession.html')
    return response


def sessionmethod(req):
    response = render(req, 'student/sessionmethodintemplate.html')
    return response


def sessionmethod_view(req):
    response = render(req, 'student/sessionmethodinviews.html')
    return response
    
    
def setsession(req):
    response = render(req,'student/setsession.html')
    return response

def settestcookie(req):
    response = render(req, 'student/settestcookie.html')
    return response

