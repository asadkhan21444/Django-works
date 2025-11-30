from django.db import models

# Create your models here.
class UnderConstraction(models.Model):
    is_under_constraction = models.BooleanField(default=False)
    uc_note = models.TextField(blank=True,null=True,help_text="Note for Under constraction mode.")
    uc_duration = models.DateTimeField(blank=True, null=True,help_text="End date in time for underconstractions!")
    update_at = models.DateTimeField(auto_now = True)
    
    def __str__(self):
        return f"Under Constraction: {self.is_under_constraction}"