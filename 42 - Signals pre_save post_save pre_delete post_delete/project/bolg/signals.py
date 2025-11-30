from django.contrib.auth.models import User
from django.contrib.auth.signals import user_logged_in, user_logged_out, user_login_failed
from django.dispatch import receiver

# models signal
from django.db.models.signals import pre_init, pre_save,pre_delete,post_init,post_delete,pre_migrate,post_migrate

# # ---------------- Login Success ----------------
# @receiver(user_logged_in, sender=User)
# def login_success(sender, request, user, **kwargs):
#     print("----------------------------------")
#     print("sender:", sender)
#     print("request:", request)
#     print("user:", user)
#     print("user password:", user.password)
#     print(f'kwargs:{kwargs}')

# # ---------------- Logout ----------------
# @receiver(user_logged_out, sender=User)
# def log_out(sender, request, user, **kwargs):
#     print("----------------run out------------------")
#     print("sender:", sender)
#     print("request:", request)
#     print("user:", user)
#     print("user password:", user.password)
#     print(f'kwargs:{kwargs}')

# # ---------------- Login Failed ----------------
# @receiver(user_login_failed)
# def login_failed(sender, credentials, request, **kwargs):
#     print("-------------fail---------------------")
#     print("sender:", sender)
#     print("request:", request)
#     print("credentials:", credentials)
#     print(f'kwargs:{kwargs}')


# ----------------------pre save--------------------

@receiver(pre_save, sender=User)
def at_beginner_save(sender, instance, **kwargs):
    print("----------------------------------")
    print("Pre save Signals.......")
    print("sender:", sender)
    print("instance:", instance)
    print(f'kwargs:{kwargs}')
