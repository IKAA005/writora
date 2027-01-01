from django.db.models import F, Q
from django.contrib.admin.views.decorators import staff_member_required
from django.shortcuts import get_object_or_404
from django.contrib import messages
from .models import Notification
from .models import Comment
from .forms import CommentForm
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from .forms import BlogPostForm
from django.core.paginator import Paginator
from .models import Like
from django.views.decorators.http import require_POST
from django.shortcuts import render
from .models import BlogPost
from .models import BlogView


@login_required
def create_blog(request):

    if request.method == 'POST':

        form = BlogPostForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():

            blog = form.save(commit=False)

            blog.author = request.user
            blog.status = 'pending'

            blog.save()

            messages.success(
                request,
                'Your story has been submitted for approval!'
            )

            return redirect('user_dashboard')

    else:
        form = BlogPostForm()

    return render(
        request,
        'blog/create_blog.html',
        {'form': form}
    )



@login_required
def my_blogs(request):

    blogs = BlogPost.objects.filter(
        author=request.user
    ).order_by('-created_at')

    return render(
        request,
        'blog/my_blogs.html',
        {'blogs': blogs}
    )



@staff_member_required
def admin_dashboard(request):

    blogs = BlogPost.objects.all().order_by('-created_at')

    context = {
        'blogs': blogs,

        'total_blogs': blogs.count(),

        'pending_blogs': blogs.filter(
            status='pending'
        ).count(),

        'approved_blogs': blogs.filter(
            status='approved'
        ).count(),

        'rejected_blogs': blogs.filter(
            status='rejected'
        ).count(),
    }

    return render(
        request,
        'blog/admin_dashboard.html',
        context
    )



@staff_member_required
def approve_blog(request, blog_id):

    if request.method == 'POST':

        blog = get_object_or_404(
            BlogPost,
            id=blog_id
        )

        blog.status = 'approved'
        blog.save()

        Notification.objects.create(
            user=blog.author,
            message=f'Your blog "{blog.title}" has been approved!'
        )
        print("NOTIFICATION CREATED FOR:", blog.author.username)

        messages.success(
            request,
            'Blog approved successfully!'
        )

    return redirect('admin_dashboard')




@staff_member_required
def reject_blog(request, blog_id):

    if request.method == 'POST':

        blog = get_object_or_404(
            BlogPost,
            id=blog_id
        )

        blog.status = 'rejected'
        blog.save()

        Notification.objects.create(
            user=blog.author,
            message=f'Your blog "{blog.title}" has been rejected.'
        )

        messages.success(
            request,
            'Blog rejected successfully!'
        )

    return redirect('admin_dashboard')



@login_required
def notifications(request):

    user_notifications = Notification.objects.filter(
        user=request.user
    ).order_by('-created_at')

    return render(
        request,
        'blog/notifications.html',
        {'notifications': user_notifications}
    )


@login_required
def mark_notification_read(request, notification_id):
    if request.method == 'POST':
        notification = get_object_or_404(
            Notification,
            id=notification_id,
            user=request.user
        )

        notification.is_read = True
        notification.save()

    return redirect('notifications')



def home(request):

    query = request.GET.get('q', '')
    selected_category = request.GET.get('category', '')

    approved_blogs = BlogPost.objects.filter(
        status='approved'
    ).order_by('-created_at')

    if query:
        approved_blogs = approved_blogs.filter(
            Q(title__icontains=query) |
            Q(content__icontains=query) |
            Q(category__icontains=query)
        )

    if selected_category:
        approved_blogs = approved_blogs.filter(
            category__iexact=selected_category
        )

    categories = BlogPost.objects.filter(
        status='approved'
    ).values_list(
        'category', flat=True
    ).distinct()

    # Pagination: 6 blogs per page
    paginator = Paginator(approved_blogs, 6)

    page_number = request.GET.get('page')

    page_obj = paginator.get_page(page_number)

    return render(request, 'home.html', {
        'blogs': page_obj,
        'page_obj': page_obj,
        'query': query,
        'categories': categories,
        'selected_category': selected_category
    })



def blog_detail(request, blog_id):

    blog = get_object_or_404(
        BlogPost,
        id=blog_id,
        status='approved'
    )

    comments = blog.comments.filter(
        is_approved=True
    ).order_by('-created_at')

    form = CommentForm()

    # Initialize liked before checking login
    liked = False

    if request.user.is_authenticated:
        liked = Like.objects.filter(
            blog=blog,
            user=request.user
        ).exists()

    like_count = blog.likes.count()

    if request.user.is_authenticated:
        _, created = BlogView.objects.get_or_create(
            blog=blog,
            user=request.user
        )

        if created:
            BlogPost.objects.filter(pk=blog.pk).update(
                views=F('views') + 1
            )
            blog.views += 1

    return render(
        request,
        'blog/blog_detail.html',
        {
            'blog': blog,
            'comments': comments,
            'form': form,
            'liked': liked,
            'like_count': like_count,
        }
    )



@login_required
def edit_blog(request, blog_id):

    blog = get_object_or_404(
        BlogPost,
        id=blog_id,
        author=request.user
    )

    if request.method == 'POST':

        form = BlogPostForm(
            request.POST,
            request.FILES,
            instance=blog
        )

        if form.is_valid():
            updated_blog = form.save(commit=False)

            # Send edited stories for approval again
            updated_blog.status = 'pending'

            updated_blog.save()

            messages.success(
                request,
                'Your edited story has been submitted for approval!'
            )

            return redirect('my_blogs')

    else:
        form = BlogPostForm(instance=blog)

    return render(
        request,
        'blog/edit_blog.html',
        {'form': form, 'blog': blog}
    )


@login_required
def delete_blog(request, blog_id):

    blog = get_object_or_404(
        BlogPost,
        id=blog_id,
        author=request.user
    )

    if request.method == 'POST':

        blog.delete()

        messages.success(
            request,
            'Your story has been deleted.'
        )

        return redirect('my_blogs')

    return render(
        request,
        'blog/delete_blog.html',
        {'blog': blog}
    )




@login_required
def add_comment(request, blog_id):

    blog = get_object_or_404(
        BlogPost,
        id=blog_id,
        status='approved'
    )

    if request.method == 'POST':

        form = CommentForm(request.POST)

        if form.is_valid():

            comment = form.save(commit=False)
            comment.blog = blog
            comment.author = request.user
            comment.save()

            messages.success(
                request,
                'Your comment has been added!'
            )

    return redirect('blog_detail', blog_id=blog.id)



@login_required
@require_POST
def toggle_like(request, blog_id):

    blog = get_object_or_404(
        BlogPost,
        id=blog_id,
        status='approved'
    )

    like, created = Like.objects.get_or_create(
        blog=blog,
        user=request.user
    )

    if not created:
        like.delete()

    return redirect(
        'blog_detail',
        blog_id=blog.id
    )


@login_required
def user_dashboard(request):

    user_blogs = BlogPost.objects.filter(
        author=request.user
    )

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

        'total_likes': Like.objects.filter(
            blog__author=request.user
        ).count(),

        'total_comments': Comment.objects.filter(
            blog__author=request.user
        ).count(),
    }

    return render(
        request,
        'blog/user_dashboard.html',
        context
    )


@staff_member_required
def admin_analytics(request):

    context = {
        'total_users': User.objects.count(),

        'total_blogs': BlogPost.objects.count(),

        'approved_blogs': BlogPost.objects.filter(
            status='approved'
        ).count(),

        'pending_blogs': BlogPost.objects.filter(
            status='pending'
        ).count(),

        'rejected_blogs': BlogPost.objects.filter(
            status='rejected'
        ).count(),

        'total_comments': Comment.objects.count(),

        'total_likes': Like.objects.count(),

        'recent_blogs': BlogPost.objects.order_by(
            '-created_at'
        )[:5],
    }

    return render(
        request,
        'blog/admin_analytics.html',
        context
    )
def about_us(request):
    return render(request, 'about_us.html')