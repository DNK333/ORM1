from rest_framework import serializers

from .models import Comment, Post


class CommentAnalysisSerializer(serializers.ModelSerializer):
    author = serializers.CharField(source="author.username")

    class Meta:
        model = Comment
        fields = ["text", "author"]


class PostAnalysisSerializer(serializers.ModelSerializer):
    author = serializers.CharField(source="author.username")
    comments_count = serializers.SerializerMethodField()
    comments = CommentAnalysisSerializer(
        source="analysis_comments",
        many=True,
        read_only=True,
    )

    class Meta:
        model = Post
        fields = ["title", "author", "comments_count", "comments"]

    def get_comments_count(self, post):
        return len(post.analysis_comments)
