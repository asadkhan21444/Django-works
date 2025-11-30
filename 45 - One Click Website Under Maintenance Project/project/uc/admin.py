from django.contrib import admin
from uc.models import UnderConstraction
# Register your models here.

@admin.register(UnderConstraction)

class UnderConstractionAdmin(admin.ModelAdmin):
    list_display =('id','uc_note','uc_duration','is_under_constraction','update_at')
    
    fields = ('uc_note','uc_duration','is_under_constraction')