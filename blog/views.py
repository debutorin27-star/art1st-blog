from django.views.generic import ListView, DetailView, CreateView, UpdateView
from django.shortcuts import get_object_or_404
from django.db import models
from .models import Post, Tag
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.urls import reverse_lazy
from .forms import PostForm

class HomeView(ListView):
    model = Post
    template_name = 'blog/home.html'
    context_object_name = 'posts'
    paginate_by = 5

    def get_queryset(self):
        qs = Post.objects.published()
        q = self.request.GET.get('q')
        if q:
            qs = qs.filter(models.Q(title__icontains=q) | models.Q(content__icontains=q))
        tag_slug = self.kwargs.get('tag_slug')
        if tag_slug:
            qs = qs.filter(tags__slug=tag_slug)
        return qs

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['current_tag'] = None
        tag_slug = self.kwargs.get('tag_slug')
        if tag_slug:
            ctx['current_tag'] = get_object_or_404(Tag, slug=tag_slug)
        ctx['q'] = self.request.GET.get('q', '')
        ctx['all_tags'] = Tag.objects.all().order_by('name')
        return ctx

class PostDetailView(DetailView):
    model = Post
    template_name = 'blog/post_detail.html'
    context_object_name = 'post'
    slug_field = 'slug'
    slug_url_kwarg = 'slug'


class PostCreateView(LoginRequiredMixin, CreateView):
    model = Post
    template_name = 'blog/post_form.html'
    form_class = PostForm

    def form_valid(self, form):
        post = form.save(commit=False)
        # ensure author profile exists
        author_profile = getattr(self.request.user, 'authorprofile', None)
        if author_profile is None:
            from .models import AuthorProfile
            author_profile, _ = AuthorProfile.objects.get_or_create(
                user=self.request.user, defaults={"display_name": self.request.user.username}
            )
        post.author = author_profile
        post.save()
        form.save_m2m()
        # save tags
        try:
            form.save_tags(post)
        except Exception:
            pass
        return super().form_valid(form)


class PostUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Post
    template_name = 'blog/post_form.html'
    form_class = PostForm
    slug_field = 'slug'
    slug_url_kwarg = 'slug'

    def test_func(self):
        obj = self.get_object()
        return obj.author.user == self.request.user or self.request.user.is_staff

    def form_valid(self, form):
        response = super().form_valid(form)
        try:
            form.save_tags(self.object)
        except Exception:
            pass
        return response
