from django.shortcuts import render
from django.contrib import messages

# Create your views here.
def home(req):
    # 1 : Methods
    
    # messages.add_message(req, messages.SUCCESS,
    #                      'Your Account has been Created !!')
    # messages.add_message(req, messages.INFO,
    #                      'This is Info!!')
    # messages.add_message(req, messages.WARNING,
    #                      'This is Warning !!')
    # messages.add_message(req, messages.ERROR,
    #                      'This is Error !!')
    # /////////////////////////////////////////////
    
    
    # #  2 Methods
    
    messages.success(req,'this is success')
    messages.info(req,'this is info')
    messages.warning(req,'this is warning')
    messages.error(req,'this is error')
    messages.debug(req,'this is debug')
    print(messages.get_level(req)) # debug level de time ky 20 de zka chy kala 20 bea na hkre mnga set ko
    messages.set_level(req, messages.DEBUG)
    messages.debug(req,'this is debug')
    print(messages.get_level(req))# 10 che kla mnga da level set ko no bea debug vlue show kai

    
    
    
    # .............................................
    
    # 
    
    
    
    return render(req,'app/home.html')


def registeration(req):
    return render(req,'app/registeration.html')