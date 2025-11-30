from django.contrib import admin
from student.models import Profile, Result
# Register your models here.

# 1 - methods
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('name','roll','city')
admin.site.register(Profile,ProfileAdmin)


# 2 - methods ----> da duro method out ba same ee

@admin.register(Result)
class ResultAdmin(admin.ModelAdmin):
    list_display = ('stu_class','marks')


