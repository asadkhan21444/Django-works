from django.shortcuts import render

# Create your views here.
def seller_dashboard(req):
    return render(req,'core/dashboard.html')