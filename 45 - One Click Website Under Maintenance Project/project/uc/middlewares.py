from django.shortcuts import render
from uc.models import UnderConstraction
from decouple import config

class UnderConstructionMiddlewares:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):

        # Staff users ko block na karo (Admin panel access ke liye)
        if request.user.is_staff:
            return self.get_response(request)
        
        uc_key =config("MAINENANCE_BYPASS_KEY")
        if 'u' in request.GET and request.GET['u'] ==  uc_key:
            request.session['bypass_maintenance'] = True
        if request.session.get('bypass_maintenance'):
            return self.get_response(request)

        try:
            uc = UnderConstraction.objects.first()
            if uc and uc.is_under_constraction:
                context = {
                    "uc_note":uc.uc_note,
                    "uc_duration": uc.uc_duration
                }
                return render(request, 'uc/under.html',context)

        except Exception as e:
            print("Middleware Error:", e)

        return self.get_response(request)
