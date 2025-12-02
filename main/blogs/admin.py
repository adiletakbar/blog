from django.contrib import admin

from django.contrib import admin
from .models import Post, Comment, Like

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'author', 'created', 'updated')
    list_filter = ('created', 'author')
    search_fields = ('title', 'content', 'author__username')

@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('id', 'post', 'author', 'created', 'updated')
    list_filter = ('created', 'author')
    search_fields = ('content', 'author__username', 'post__title')

@admin.register(Like)
class LikeAdmin(admin.ModelAdmin):
    list_display = ('id', 'post', 'user', 'created')
    list_filter = ('created',)
    search_fields = ('post__title', 'user__username')
