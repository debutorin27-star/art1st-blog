import os
from datetime import datetime

# Берём URI монги из переменной окружения.
# Если её нет — аналитика просто отключена и ничего не ломает.
MONGODB_URI = os.getenv("MONGODB_URI")
MONGODB_ENABLED = bool(MONGODB_URI)

if MONGODB_ENABLED:
    import mongoengine as me

    # Регистрируем подключение с alias "analytics"
    me.connect(
        alias="analytics",
        host=MONGODB_URI,
        serverSelectionTimeoutMS=2000,  # чтобы не висеть вечно при падении монги
    )

    class PostViewEvent(me.Document):
        post_id = me.IntField(required=True)
        user_id = me.IntField()
        ip_address = me.StringField()
        user_agent = me.StringField()
        created_at = me.DateTimeField(default=datetime.utcnow)

        meta = {
            "db_alias": "analytics",
            "collection": "post_views",
            "indexes": ["post_id", "created_at", "user_id"],
        }

else:
    # Фейковый класс, который ничего не делает.
    # Нужен, чтобы код в views.py мог вызывать PostViewEvent().save()
    # даже когда MongoDB не настроена.
    class PostViewEvent:
        def __init__(self, *args, **kwargs):
            pass

        def save(self, *args, **kwargs):
            return self
