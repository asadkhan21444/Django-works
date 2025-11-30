from django.contrib import admin
from core.models import Page, Post, Song


@admin.register(Page)
class PageAdmin(admin.ModelAdmin):
    list_display = ["user", "pname", "pcat", "ppushlish"]


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ["user", "title", "postcat", "post_pushlish"]


@admin.register(Song)
class SongAdmin(admin.ModelAdmin):
    list_display = ["song_title", "duration", "written_by"]
