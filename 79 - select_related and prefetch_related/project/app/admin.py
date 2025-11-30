from django.contrib import admin
from app.models import Book,Author
# Register your models here.


@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ['id','name']
    
    
@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ['id','title','author','price','discount']