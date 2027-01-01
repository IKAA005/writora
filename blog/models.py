from django.db import models
from django.contrib.auth.models import User

class BlogPost(models.Model):

    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
    ]

    author = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    title = models.CharField(max_length=200)

    category = models.CharField(max_length=100)

    content = models.TextField()

    views = models.PositiveIntegerField(default=0)

    image = models.ImageField(
        upload_to='blog_images/',
        blank=True,
        null=True
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='pending'
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    def __str__(self):
        return self.title


class Comment(models.Model):

    blog = models.ForeignKey(
        BlogPost,
        on_delete=models.CASCADE,
        related_name='comments'
    )

    author = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    content = models.TextField()

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    is_approved = models.BooleanField(default=True)

    def __str__(self):
        return f'Comment by {self.author.username}'



class Like(models.Model):

    blog = models.ForeignKey(
        BlogPost,
        on_delete=models.CASCADE,
        related_name='likes'
    )

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['blog', 'user'],
                name='unique_blog_user_like'
            )
        ]

    def __str__(self):
        return f'{self.user.username} likes {self.blog.title}'


class BlogView(models.Model):

    blog = models.ForeignKey(
        BlogPost,
        on_delete=models.CASCADE,
        related_name='blog_views'
    )

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='blog_views'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['blog', 'user'],
                name='unique_blog_user_view'
            )
        ]


class Notification(models.Model):
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='notifications'
    )
    message = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    def __str__(self):
        return self.message

    