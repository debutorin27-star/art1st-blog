from django import forms
from .models import Post, Comment, Tag


class PostForm(forms.ModelForm):
    tags_field = forms.CharField(
        required=False,
        help_text='Теги через запятую: fastapi, django, ml, nlp'
    )

    class Meta:
        model = Post
        fields = ['title', 'summary', 'content', 'is_published']

    def save(self, author, commit=True):
        post = super().save(commit=False)
        post.author = author
        if commit:
            post.save()
            tags_str = self.cleaned_data.get('tags_field', '')
            tags = []
            for name in [t.strip() for t in tags_str.split(',') if t.strip()]:
                tag, _ = Tag.objects.get_or_create(name=name)
                tags.append(tag)
            post.tags.set(tags)
        return post


class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['content']
