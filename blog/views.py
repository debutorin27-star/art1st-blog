from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.db.models import Q

from .models import Post, Tag, Comment, Subscription
from .forms import PostForm, CommentForm
from .mongo_models import PostViewEvent


def index(request):
    posts = Post.objects.filter(is_published=True)
    return render(request, "blog/post_list.html", {"posts": posts})


def search(request):
    q = request.GET.get("q", "").strip()
    tag_slug = request.GET.get("tag")
    username = request.GET.get("user")

    posts = Post.objects.filter(is_published=True)

    if q:
        posts = posts.filter(
            Q(title__icontains=q)
            | Q(content__icontains=q)
            | Q(tags__name__icontains=q)
        ).distinct()

    if tag_slug:
        posts = posts.filter(tags__slug=tag_slug)

    if username:
        posts = posts.filter(author__username=username)

    return render(
        request,
        "blog/post_list.html",
        {"posts": posts, "query": q},
    )


def post_detail(request, slug):
    post = get_object_or_404(Post, slug=slug, is_published=True)

    # Логируем просмотр в MongoDB (или no-op, если Mongo отключена)
    PostViewEvent(
        post_id=post.id,
        user_id=request.user.id if request.user.is_authenticated else None,
        ip_address=request.META.get("REMOTE_ADDR"),
        user_agent=request.META.get("HTTP_USER_AGENT", "")[:255],
    ).save()

    comments = post.comments.filter(is_approved=True)

    if request.method == "POST" and request.user.is_authenticated:
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.post = post
            comment.user = request.user
            comment.save()
            return redirect("blog:post_detail", slug=post.slug)
    else:
        form = CommentForm()

    return render(
        request,
        "blog/post_detail.html",
        {
            "post": post,
            "comments": comments,
            "form": form,
        },
    )


@login_required
def my_posts(request):
    posts = Post.objects.filter(author=request.user)
    return render(
        request,
        "blog/post_list.html",
        {"posts": posts, "my_posts": True},
    )


@login_required
def post_create(request):
    if request.method == "POST":
        form = PostForm(request.POST)
        if form.is_valid():
            post = form.save(author=request.user)
            return redirect("blog:post_detail", slug=post.slug)
    else:
        form = PostForm()
    return render(request, "blog/post_edit.html", {"form": form})


@login_required
def post_edit(request, slug):
    post = get_object_or_404(Post, slug=slug, author=request.user)
    if request.method == "POST":
        form = PostForm(request.POST, instance=post)
        if form.is_valid():
            post = form.save(author=request.user)
            return redirect("blog:post_detail", slug=post.slug)
    else:
        initial = {
            "tags_field": ", ".join(t.name for t in post.tags.all())
        }
        form = PostForm(instance=post, initial=initial)
    return render(
        request,
        "blog/post_edit.html",
        {"form": form, "post": post},
    )


@login_required
def toggle_subscription(request):
    sub, created = Subscription.objects.get_or_create(user=request.user)
    sub.is_active = not sub.is_active
    sub.save()
    return redirect("blog:index")
