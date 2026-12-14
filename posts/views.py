from django.db.models import Prefetch
from rest_framework.generics import ListAPIView

from .models import Comment, Post
from .serializers import PostAnalysisSerializer


class PostAnalysisView(ListAPIView):
    serializer_class = PostAnalysisSerializer

    def get_queryset(self):
        return Post.objects.select_related("author").prefetch_related(
            Prefetch(
                "comments",
                queryset=Comment.objects.select_related("author"),
                to_attr="analysis_comments",
            )
        )
