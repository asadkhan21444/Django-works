# from django.shortcuts import render
# from app.forms import Register
# # Create your views here.
# def home(req):
#     if req.method == "POST":
#         form = Register(req.POST)
#         if form.is_valid():
#             name = form.cleaned_data['name']
#             email = form.cleaned_data['email']
#             password = form.cleaned_data['password']

#             print('Name:',name)
#             print('Email:',email)
#             print('password:',password)

#         else:
#             form = Register()
#         return render(req,'app/home.html',{'form':form})


from django.shortcuts import render
from app.forms import Register

def home(req):
    if req.method == "POST":
        form = Register(req.POST)
        if form.is_valid():
            name = form.cleaned_data['name']
            email = form.cleaned_data['email']
            password = form.cleaned_data['password']

            print('Name:', name)
            print('Email:', email)
            print('Password:', password)

            # Optional: clear the form after success
            form = Register()
    else:
        form = Register()  # GET request → empty form

    return render(req, 'app/home.html', {'form': form})

