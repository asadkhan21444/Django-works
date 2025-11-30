from django.dispatch import Signal, receiver

#  Create signal
notification = Signal() 

#  Receiver function
@receiver(notification)
def show_notification(sender, **kwargs):
    print("-------------------------------")
    print("Notification received!")
    print("Sender:", sender)
    print("Kwargs:", kwargs)
