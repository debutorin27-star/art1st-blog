from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from blog.models import Tag, Post

User = get_user_model()

class Command(BaseCommand):
    help = 'Load initial tags and demo posts'

    def handle(self, *args, **options):
        tags = ['fastapi', 'django', 'ml', 'nlp']
        tag_objs = []
        for name in tags:
            tag, _ = Tag.objects.get_or_create(name=name)
            tag_objs.append(tag)

        user, created = User.objects.get_or_create(username='demo')
        if created:
            user.set_password('demo1234')
            user.email = 'demo@example.com'
            user.is_staff = True
            user.is_superuser = True
            user.save()

        post, created = Post.objects.get_or_create(
            title='Добро пожаловать в dev блог',
            author=user,
            defaults={
                'summary': 'Первый пост о Django, FastAPI, ML и NLP.',
                'content': 'Это стартовый пост вашего блога. Отредактируйте его в админке или через интерфейс.',
                'is_published': True,
            }
        )
        if created:
            post.tags.set(tag_objs)

        self.stdout.write(self.style.SUCCESS('Initial data loaded'))
