from rest_framework import serializers
from .models import Post, Tag, Comment

class TagSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tag
        fields = ['id', 'name', 'slug']


class PostSerializer(serializers.ModelSerializer):
    author_username = serializers.ReadOnlyField(source='author.username')
    tags = TagSerializer(many=True, read_only=True)
    tag_ids = serializers.PrimaryKeyRelatedField(
        many=True, write_only=True, queryset=Tag.objects.all(), source='tags'
    )

    class Meta:
        model = Post
        fields = [
            'id', 'title', 'slug', 'summary', 'content',
            'author_username', 'tags', 'tag_ids',
            'reading_time', 'is_published', 'published_at',
            'created_at', 'updated_at',
        ]
        read_only_fields = ['slug', 'reading_time', 'published_at', 'created_at', 'updated_at']


class CommentSerializer(serializers.ModelSerializer):
    user_username = serializers.ReadOnlyField(source='user.username')

    class Meta:
        model = Comment
        fields = ['id', 'post', 'user_username', 'content', 'created_at']
        read_only_fields = ['user_username', 'created_at']
