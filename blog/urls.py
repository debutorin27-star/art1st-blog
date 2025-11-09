from django.urls import path
from .views import HomeView, PostDetailView, PostCreateView, PostUpdateView

app_name = 'blog'

urlpatterns = [
    path('', HomeView.as_view(), name='home'),
    path('tag/<slug:tag_slug>/', HomeView.as_view(), name='by_tag'),
    # Specific paths must go before the slug catch-all
    path('post/new/', PostCreateView.as_view(), name='post_new'),
    path('post/<slug:slug>/edit/', PostUpdateView.as_view(), name='post_edit'),
    path('post/<slug:slug>/', PostDetailView.as_view(), name='post_detail'),
]
