from django.contrib import admin
from .models import AuthorProfile, Post, Tag

@admin.register(AuthorProfile)
class AuthorProfileAdmin(admin.ModelAdmin):
    list_display = ('display_name', 'user')
    # важно для autocomplete в PostAdmin:
    search_fields = ('display_name', 'user__username', 'user__email')

@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    prepopulated_fields = {'slug': ('name',)}
    # важно для autocomplete в PostAdmin:
    search_fields = ('name',)

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'status', 'published_at')
    list_filter = ('status', 'tags')
    search_fields = ('title', 'content')
    prepopulated_fields = {'slug': ('title',)}
    # это и вызывает требование иметь search_fields у связанных админов
    autocomplete_fields = ('author', 'tags')