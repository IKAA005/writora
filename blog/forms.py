
from django import forms
from .models import BlogPost


class BlogPostForm(forms.ModelForm):

    class Meta:
        model = BlogPost

        fields = [
            'title',
            'category',
            'content',
            'image'
        ]

        widgets = {
            'title': forms.TextInput(attrs={
                'placeholder': 'Enter your story title'
            }),

            'category': forms.TextInput(attrs={
                'placeholder': 'Example: Technology, Travel, Lifestyle'
            }),

            'content': forms.Textarea(attrs={
                'placeholder': 'Start writing your story...',
                'rows': 12
            }),
        }


from .models import Comment


class CommentForm(forms.ModelForm):

    class Meta:
        model = Comment
        fields = ['content']

        widgets = {
            'content': forms.Textarea(attrs={
                'placeholder': 'Share your thoughts...',
                'rows': 4
            })
        }
