from django.shortcuts import render


########## render ################ 

# Create your views here.
# # 1 tareqa
# def home(req):
#     languge = {'cname':'python'}
#     return render(req,'app/home.html',context=languge)

# # 2nd tareqa
# def home(req):
#     languge = {'cname':'java'}
#     return render(req,'app/home.html',{'cname':'java'})

# # 3rd treaqa
def home(req):
    languge = {'cname':'c++'}
    return render(req,'app/home.html', languge)


# 4 treqa

def index(req):
    set = 223
    languge = {'pname':'DJANGO',
               'version':'5.1',
               'set':'sets'
               }
    
    return render(req,'app/index.html',languge)