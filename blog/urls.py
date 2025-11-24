from django.urls import path
from . import views

app_name = 'blog'

urlpatterns = [
    path('', views.index, name='index'),
    path('search/', views.search, name='search'),
    path('my/', views.my_posts, name='my_posts'),
    path('post/new/', views.post_create, name='post_create'),
    path('post/<slug:slug>/', views.post_detail, name='post_detail'),
    path('post/<slug:slug>/edit/', views.post_edit, name='post_edit'),
    path('subscription/toggle/', views.toggle_subscription, name='toggle_subscription'),
]
