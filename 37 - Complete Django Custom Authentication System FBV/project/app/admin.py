from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from app.models import User

class UserModelAdmin(UserAdmin):
    model = User
    # fields to display in admin list view
    list_display = ['id', 'email', 'name', 'is_active', 'is_superuser', 'is_staff', 'is_customer', 'is_seller']
    
    #  Simple field names for filtering
    list_filter = ['is_active', 'is_staff', 'is_superuser', 'is_customer', 'is_seller']
    
    # fieldsets for edit form
    fieldsets = (
        ('User Credentials', {'fields': ('email', 'password')}),
        ('Personal information', {'fields': ('name', 'city')}),
        ('Permissions', {'fields': ('is_active', 'is_staff', 'is_superuser', 'is_customer', 'is_seller')}),
    )
    
    #  add_fieldsets for create form
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('email', 'password1', 'password2', 'name', 'city'),
        }),
    )
    
    search_fields = ['email']
    ordering = ['email', 'id']
    filter_horizontal = []

# Register your models here
admin.site.register(User, UserModelAdmin)