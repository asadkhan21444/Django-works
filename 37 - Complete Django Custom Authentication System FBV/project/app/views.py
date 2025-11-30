from django.shortcuts import render, redirect
from app.forms import ResgistrationFrom
from django.contrib import messages
from django.conf import settings
from django.utils.http import urlsafe_base64_encode, urlsafe_base64_decode
from django.utils.encoding import force_bytes, force_str
from django.contrib.auth.tokens import default_token_generator
from app.utils import send_activation_email
from app.models import User
from django.urls import reverse


def home(req):
    return render(req, 'app/home.html')


def login_view(req):
    if req.method == "POST":
        return redirect('customer_dashboard')

    return render(req, 'app/login.html')


def register_view(req):
    if req.method == "POST":
        form = ResgistrationFrom(req.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data["password"])
            user.is_active = False
            user.save()

            # Generate UID & token
            uidb64 = urlsafe_base64_encode(force_bytes(user.pk))
            token = default_token_generator.make_token(user)

            # Generate activation URL
            activation_url = req.build_absolute_uri(
                reverse('activate', kwargs={'uidb64': uidb64, 'token': token})
            )

            # Send email
            send_activation_email(user.email, activation_url)

            messages.success(req, 'Registration successful! Please check your email to activate your account.')
            return redirect('login')

    else:
        form = ResgistrationFrom()

    return render(req, 'app/register.html', {'form': form})


def activate_account(req, uidb64, token):
    try:
        uid = force_str(urlsafe_base64_decode(uidb64))
        user = User.objects.get(pk=uid)

        if user.is_active:
            messages.warning(req, "Your account is already activated!")
            return redirect('login')

        # Validate token
        if default_token_generator.check_token(user, token):
            user.is_active = True
            user.save()
            messages.success(req, "Your account has been activated successfully!")
            return redirect('login')
        else:
            messages.error(req, "The activation link is invalid or expired.")
            return redirect('login')

    except (TypeError, ValueError, OverflowError, User.DoesNotExist):
        messages.error(req, "Invalid activation link.")
        return redirect('login')


def password_reset_request_view(req):
    return render(req, 'app/password_reset.html')


def password_reset_confirm_view(req, uidb64, token):
    return render(req, 'app/password_reset_confirm.html')
