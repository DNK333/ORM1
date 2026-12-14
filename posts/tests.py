from django.contrib.auth import get_user_model
from django.test import TestCase
from rest_framework.test import APIClient

from .models import Comment, Post


class PostAnalysisViewTests(TestCase):
    def setUp(self):
        user_model = get_user_model()
        self.post_author = user_model.objects.create_user(username="maga")
        self.comment_author = user_model.objects.create_user(username="admin")
        self.other_comment_author = user_model.objects.create_user(username="user1")
        self.client = APIClient()

    def test_returns_post_and_comment_details_in_two_queries(self):
        post = Post.objects.create(title="Django ORM", author=self.post_author)
        Comment.objects.create(
            post=post,
            text="Отличный пост!",
            author=self.comment_author,
        )
        Comment.objects.create(
            post=post,
            text="Спасибо!",
            author=self.other_comment_author,
        )
        Post.objects.create(title="Another post", author=self.post_author)

        with self.assertNumQueries(2):
            response = self.client.get("/posts/analysis/")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.json(),
            [
                {
                    "title": "Django ORM",
                    "author": "maga",
                    "comments_count": 2,
                    "comments": [
                        {"text": "Отличный пост!", "author": "admin"},
                        {"text": "Спасибо!", "author": "user1"},
                    ],
                },
                {
                    "title": "Another post",
                    "author": "maga",
                    "comments_count": 0,
                    "comments": [],
                },
            ],
        )
