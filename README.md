 Art1st Blog — Персональный блог на Django 5

> Проект:Персональный блог  
> Автор: Art1st (Дмитрий Буторин)  
> Дата:12.11.2005  
> Контакты: 
> 📞 89292528278  
> ✉️ d.butorin@egida.ru  
> 💬 Telegram: [@fluf72](https://t.me/fluf72)

---

Описание проекта

**Art1st Blog** — это персональный блог, разработанный на **Django 5**, в котором автор может публиковать свои посты в формате **Markdown**.  
Проект включает:
- Главную страницу со списком постов и фильтрацией по тегам  
- Страницу детального просмотра поста  
- Страницу «Об авторе»  
- Страницу «Контакты» с формой обратной связи  
- Поддержку RSS-ленты и Sitemap  
- Подсветку анимации (AOS.js), плавные переходы и адаптивный интерфейс  

---

Стек

| Компонент | Используется для |
|------------|------------------|
| **Python 3.11+** | Язык разработки |
| **Django 5.x** | Основной фреймворк |
| **SQLite3** | База данных |
| **Markdown** | Рендеринг текста постов |
| **AOS.js** | Анимации при скролле |
| **Tailwind CSS** | Стилей и адаптивного дизайна |
| **RSS / Sitemap** | SEO и публикация контента |

---
 Установка и запуск локально

1. Клонирование проекта
```bash
git clone https://github.com/debutorin27-star/art1st-blog.git
cd art1st-blog/blogg/myblog

2. Создание виртуального окружения
py -3.11 -m venv .venv
.\.venv\Scripts\activate

3. Установка зависимостей
pip install -r requirements.txt

4. Миграция БД
python manage.py migrate

5. Создание root
python manage.py createsuperuser

6. Запуск
python manage.py runserver

Структура:
blogg/
│ manage.py
│ requirements.txt
│ db.sqlite3
│
├── myblog/                ← настройки проекта Django
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
│
├── blog/                  ← приложение постов
│   ├── models.py
│   ├── views.py
│   ├── templatetags/md.py
│   ├── urls.py
│   └── templates/blog/
│
├── pages/                 ← приложение “about” и “contacts”
│
└── static/                ← стили, скрипты, картинки

ER
User ↔ AuthorProfile — связь 1:1
AuthorProfile ↔ Post — связь 1:N
Post ↔ Tag — связь M:N
ContactMessage — отдельная сущность (обратная связь)

User	id, username, email, password
AuthorProfile	id, user_id, display_name, bio, avatar_url
Post	id, author_id, title, slug, content, published_at
Tag	id, name, slug
ContactMessage	id, name, email, message, created_at
