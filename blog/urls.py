
from django.urls import path
from . import views

urlpatterns = [
    path(
        'create/',
        views.create_blog,
        name='create_blog'
    ),

    path(
        'my-blogs/',
        views.my_blogs,
        name='my_blogs'
    ),
]


from django.urls import path
from . import views

urlpatterns = [
    path(
        'about-us/',
        views.about_us,
        name='about_us'
    ),
    path(
        'comment/<int:blog_id>/',
        views.add_comment,
        name='add_comment'
    ),
    path(
        'notifications/',
        views.notifications,
        name='notifications'
    ),
    path(
        'notifications/<int:notification_id>/read/',
        views.mark_notification_read,
        name='mark_notification_read'
    ),
    path(
        'like/<int:blog_id>/',
        views.toggle_like,
        name='toggle_like'
    ),

    path(
        'edit/<int:blog_id>/',
        views.edit_blog,
        name='edit_blog'
    ),

    path(
        'delete/<int:blog_id>/',
        views.delete_blog,
        name='delete_blog'
    ),

    path(
        'create/',
        views.create_blog,
        name='create_blog'
    ),

    path(
        'my-blogs/',
        views.my_blogs,
        name='my_blogs'
    ),

    path(
        'admin-dashboard/',
        views.admin_dashboard,
        name='admin_dashboard'
    ),

    path(
        'approve/<int:blog_id>/',
        views.approve_blog,
        name='approve_blog'
    ),

    path(
        'reject/<int:blog_id>/',
        views.reject_blog,
        name='reject_blog'
    ),

    path(
        'post/<int:blog_id>/',
        views.blog_detail,
        name='blog_detail'
    ),

    path(
        'admin-analytics/',
        views.admin_analytics,
        name='admin_analytics'
    ),
]
