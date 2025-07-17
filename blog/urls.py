from django.urls import path
from blog.views import BlogPostCreateView, BlogPostDetailView, BlogPostUpdateView, BlogPostDeleteView, BlogPostListView

urlpatterns = [
    path('blogpost/', BlogPostListView.as_view(), name='blogpost_list'),
    path('blogpost/<int:pk>/', BlogPostDetailView.as_view(), name='blogpost_detail'),
    path('blogpost/new/', BlogPostCreateView.as_view(), name='blogpost_create'),
    path('blogpost/<int:pk>/edit/', BlogPostUpdateView.as_view(), name='blogpost_edit'),
    path('blogpost/<int:pk>/delete/', BlogPostDeleteView.as_view(), name='blogpost_delete'),
]
