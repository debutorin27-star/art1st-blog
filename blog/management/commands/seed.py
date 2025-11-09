from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from django.utils import timezone
from blog.models import AuthorProfile, Tag, Post

class Command(BaseCommand):
    help = "Заполняет БД стартовыми данными"

    def handle(self, *args, **options):
        # 1) Пользователь + профиль автора Art1st
        user, _ = User.objects.get_or_create(
            username="art1st",
            defaults={"email": "d.butorin@egida.ru"}
        )
        user.set_password("art1st123")  # при желании потом сменишь
        user.save()

        profile, _ = AuthorProfile.objects.get_or_create(
            user=user,
            defaults={
                "display_name": "Art1st",
                "bio": ("С 12.11.2005 увлечён анализом данных и практиками Data Science. "
                        "Занимаюсь подготовкой данных, моделями (классификация/регрессия, NLP), "
                        "визуализацией инсайтов и внедрением решений. Интересы: ML-инженерия, MLOps, интерпретируемость."),
                "avatar_url": ""
            }
        )

        # 2) Теги
        tag_names = ["ML", "NLP", "Analytics", "Python", "MLOps"]
        tags = []
        for name in tag_names:
            t, _ = Tag.objects.get_or_create(name=name)
            tags.append(t)

        # 3) Посты (Markdown)
        posts = [
            ("Старт блога",
             "# Добро пожаловать\n\nЭто **первый** пост в моём блоге Art1st. Здесь будут заметки про анализ данных и ML."),
            ("Пайплайн данных",
             "## Подготовка данных\n- очистка\n- нормализация\n- фичеринжиниринг\n\nКод:\n```\nimport pandas as pd\n```\n"),
            ("Быстрый NLP",
             "Работаем с токенизацией и лемматизацией. Мелкие заметки и ссылки."),
        ]
        for title, content in posts:
            p, created = Post.objects.get_or_create(
                title=title,
                defaults={
                    "author": profile,
                    "content": content,
                    "status": "published",
                    "published_at": timezone.now()
                }
            )
            if created:
                p.tags.set(tags[:2])  # присвоим парочку тегов
                p.save()

        self.stdout.write(self.style.SUCCESS("Seed OK: создан пользователь art1st/пароль art1st123, теги и посты."))