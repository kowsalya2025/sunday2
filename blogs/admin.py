from django.contrib import admin
from .models import Post, Comment, Category

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'created_at']
    search_fields = ['name']

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ['title', 'author', 'created_at', 'is_published']
    list_filter = ['created_at', 'is_published', 'categories']
    search_fields = ['title', 'content']
    prepopulated_fields = {'slug': ('title',)}
    filter_horizontal = ['categories']

@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ['user', 'post', 'created_at', 'is_approved']
    list_filter = ['created_at', 'is_approved']
    search_fields = ['user__username', 'post__title', 'text']
    actions = ['approve_comments', 'disapprove_comments']

    def approve_comments(self, request, queryset):
        queryset.update(is_approved=True)
        self.message_user(request, 'Selected comments have been approved.')

    def disapprove_comments(self, request, queryset):
        queryset.update(is_approved=False)
        self.message_user(request, 'Selected comments have been disapproved.')

    approve_comments.short_description = "Approve selected comments"
    disapprove_comments.short_description = "Disapprove selected comments"
