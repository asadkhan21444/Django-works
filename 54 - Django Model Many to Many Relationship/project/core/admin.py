from django.contrib import admin
from core.models import Songs

@admin.register(Songs)
class SongsAdmin(admin.ModelAdmin):
    list_display = ["title"]        # Displays title in admin list view
   