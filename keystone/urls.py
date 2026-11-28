from django.urls import path
from .views import ProjectListView, TokenView

urlpatterns = [
    path("v3/auth/tokens", TokenView.as_view()),
    path("v3/projects", ProjectListView.as_view()),
]