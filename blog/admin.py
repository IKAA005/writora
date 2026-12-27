from django.contrib import admin
from .models import BlogPost
from .models import Comment

@admin.register(BlogPost)
class BlogPostAdmin(admin.ModelAdmin):

    list_display = (
        'title',
        'author',
        'category',
        'status',
        'created_at'
    )

    list_filter = (
        'status',
        'category',
        'created_at'
    )

    search_fields = (
        'title',
        'content',
        'author__username'
    )

    list_editable = ('status',)
    actions = ['approve_blogs', 'reject_blogs']

    @admin.action(description='Approve selected blogs')
    def approve_blogs(self, request, queryset):
        updated = queryset.update(status='approved')
        self.message_user(
            request,
            f'{updated} blog(s) approved successfully.'
        )

    @admin.action(description='Reject selected blogs')
    def reject_blogs(self, request, queryset):
        updated = queryset.update(status='rejected')
        self.message_user(
            request,
            f'{updated} blog(s) rejected.'
        )
        
@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):

    list_display = (
        'author',
        'blog',
        'created_at',
        'is_approved'
    )

    list_filter = ('is_approved', 'created_at')

    search_fields = (
        'author__username',
        'content',
        'blog__title'
    )

from .models import Like

admin.site.register(Like)