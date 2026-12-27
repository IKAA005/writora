from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from blog.models import BlogPost
from django.contrib.admin.views.decorators import staff_member_required

@login_required
def user_dashboard(request):

    user_blogs = BlogPost.objects.filter(
        author=request.user
    )

    total_likes = sum(blog.likes.count() for blog in user_blogs)

    total_comments = sum(blog.comments.count() for blog in user_blogs)

    context = {
        'total_blogs': user_blogs.count(),

        'approved_blogs': user_blogs.filter(
            status='approved'
        ).count(),

        'pending_blogs': user_blogs.filter(
            status='pending'
        ).count(),

        'rejected_blogs': user_blogs.filter(
            status='rejected'
        ).count(),

        'recent_blogs': user_blogs.order_by(
            '-created_at'
        )[:5],

        'total_likes': total_likes,
        'total_comments': total_comments,
    }

    return render(
        request,
        'dashboard/user_dashboard.html',
        context
    )

@staff_member_required
def admin_dashboard(request):

    blogs = BlogPost.objects.all().order_by('-created_at')

    context = {
        'pending_count': blogs.filter(status='pending').count(),
        'approved_count': blogs.filter(status='approved').count(),
        'rejected_count': blogs.filter(status='rejected').count(),
        'blogs': blogs,
    }

    return render(
        request,
        'dashboard/admin_dashboard.html',
        context
    )