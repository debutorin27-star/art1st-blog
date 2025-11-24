from django.contrib import admin
from .models import Post, Tag, Comment, Subscription


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug')
    prepopulated_fields = {'slug': ('name',)}  # ← ВАЖНО: одна запятая внутри скобок


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'is_published', 'published_at')
    list_filter = ('is_published', 'tags')
    search_fields = ('title', 'content')
    prepopulated_fields = {'slug': ('title',)}  # ← тоже одна запятая


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('post', 'user', 'created_at', 'is_approved')
    list_filter = ('is_approved',)


@admin.register(Subscription)
class SubscriptionAdmin(admin.ModelAdmin):
    list_display = ('user', 'is_active', 'subscribed_at')
