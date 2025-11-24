from celery import shared_task
from django.utils import timezone
from datetime import timedelta
from django.core.mail import send_mail
from django.template.loader import render_to_string
from django.conf import settings
from .models import Post, Subscription, WeeklyDigestLog

@shared_task
def send_weekly_digest():
    now = timezone.now()
    week_start = (now - timedelta(days=7)).date()

    posts = Post.objects.filter(
        is_published=True,
        published_at__date__gte=week_start
    )

    if not posts.exists():
        return

    for sub in Subscription.objects.filter(is_active=True):
        if WeeklyDigestLog.objects.filter(user=sub.user, week_start=week_start).exists():
            continue

        context = {'user': sub.user, 'posts': posts}
        html = render_to_string('emails/weekly_digest.html', context)
        send_mail(
            subject='Еженедельные обновления блога',
            message='',
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[sub.user.email],
            html_message=html,
        )
        WeeklyDigestLog.objects.create(user=sub.user, week_start=week_start)
