from django.shortcuts import render, HttpResponse
from app.forms import ContactForm
from django.views import View

# Function Based Views

def myfunviews1(request):
    return HttpResponse("Hello Function Base View")


# CLASS BASE VIEWS
class MyClassView1(View):
    def get(self,request):
        return HttpResponse("Hello Class Base View")
        
# -------------------------------------------------
def myfunviews2(request):
    return HttpResponse("<h1>Hello Function Base View</h1>")


# CLASS BASE VIEWS
class MyClassView2(View):
    def get(self,request):
        return HttpResponse("<h1>Hello Function Base View</h1>")


# --------------------------------------
def homefunviews(request):
    return render(request, 'app/home.html')


# CLASS BASE VIEWS
class HomeClassView(View):
    def get(self,request):
        return render(request, 'app/home.html')
# ---------------------------------------------------


def aboutfuncview(request):
    context = {'msg': 'Welcome to web Function Based View'}
    return render(request, 'app/about.html', context)


class AboutClassView(View):
    def get(self,request):
        
        context = {'msg': 'Welcome to web Function Based View'}
        return render(request, 'app/about.html', context)

# ------------------------------------------------
def newsfuncview(request, template_name):
    context = {'info': 'Visit my website'}
    return render(request, template_name, context)

class NewsClassView(View):
    template_name = ''
    def get(self,request):
        context = {'info': 'Visit my website'}
        return render(request, self.template_name,context)



# -------------------------------------------------------

def contactfuncview(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            print(form.cleaned_data['name'])
            return HttpResponse('Thank You for Visiting!!')
    else:
        form = ContactForm()

    return render(request, 'app/contact.html', {'form': form})
