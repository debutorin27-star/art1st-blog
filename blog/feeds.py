from django.contrib.syndication.views import Feed
from django.template.defaultfilters import truncatechars
from .models import Post

class LatestPostsFeed(Feed):
    title = "Art1st — последние записи"
    link = "/rss/"
    description = "Новые публикации блога Art1st"

    def items(self):
        return Post.objects.published()[:20]

    def item_title(self, item):
        return item.title

    def item_description(self, item):
        return truncatechars(item.excerpt(200), 200)