from django.shortcuts import render

# Create your views here.
def home(req):
    # context = {'cord_items':3}
    # return render(req,'app/home.html',context)
    return render(req,'app/home.html')

def product(req):
    # context = {'cord_items':3}
    # return render(req,'app/product.html',context)
    return render(req,'app/product.html')


def contact(req):
    # context = {'cord_items':3}
    # return render(req,'app/contact.html',context)
    return render(req,'app/contact.html')

