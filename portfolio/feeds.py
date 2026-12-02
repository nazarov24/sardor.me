from django.contrib.syndication.views import Feed

from .models import Post


class LatestPostsFeed(Feed):
    title = "Блог — новые записи"
    link = "/blog/"
    description = "Заметки о backend-разработке"

    def items(self):
        return Post.published.all()[:20]

    def item_title(self, item):
        return item.title

    def item_description(self, item):
        return item.excerpt or item.body[:300]

    def item_pubdate(self, item):
        return item.published_at
