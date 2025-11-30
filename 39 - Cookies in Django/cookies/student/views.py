from django.shortcuts import render
from datetime import datetime, timedelta, timezone

# Create your views here.

def setcookie(request):
    response = render(request, 'student/setcookies.html')
    # response.set_cookie('token', 'a2312323213123')
    response.set_cookie('pay_id', 'a2312323213123',
                        expires=datetime.now(timezone.utc) + timedelta(days=2))
    return response


def getcookie(request):
    pay_id = request.COOKIES.get('pay_id')
    return render(request, 'student/getcookies.html', {'pay_id': pay_id})


def delcookie(request):
    response = render(request, 'student/delcookies.html')
    response.delete_cookie('pay_id')
    return response


# ---------------- SIGNED COOKIES -------------------

def setigncookie(request):
    response = render(request, 'student/setsignedcookies.html')
    response.set_signed_cookie('token', 't124214', salt='tk')
    return response   # ← IMPORTANT (this was missing!)


def getsignedcookie(request):
    try:
        token = request.get_signed_cookie('token', salt='tk')
    except:
        token = "Invalid or Tampered Cookie"

    return render(request, 'student/getsigned.html', {'token': token})
