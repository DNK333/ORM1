from django.urls import path

from .views import PostAnalysisView


urlpatterns = [
    path("posts/analysis/", PostAnalysisView.as_view(), name="post-analysis"),
]
