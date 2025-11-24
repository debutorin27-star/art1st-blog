from django.core.management.base import BaseCommand
from django.contrib.auth.models import Group, Permission
from blog.models import Post, Comment
from django.contrib.contenttypes.models import ContentType

class Command(BaseCommand):
    help = 'Create default user groups: Author and Moderator'

    def handle(self, *args, **options):
        post_ct = ContentType.objects.get_for_model(Post)
        comment_ct = ContentType.objects.get_for_model(Comment)

        add_post = Permission.objects.get(codename='add_post', content_type=post_ct)
        change_post = Permission.objects.get(codename='change_post', content_type=post_ct)
        delete_post = Permission.objects.get(codename='delete_post', content_type=post_ct)

        add_comment = Permission.objects.get(codename='add_comment', content_type=comment_ct)
        change_comment = Permission.objects.get(codename='change_comment', content_type=comment_ct)
        delete_comment = Permission.objects.get(codename='delete_comment', content_type=comment_ct)

        author_group, _ = Group.objects.get_or_create(name='Author')
        author_group.permissions.set([add_post, change_post, add_comment, change_comment])

        moderator_group, _ = Group.objects.get_or_create(name='Moderator')
        moderator_group.permissions.set([
            add_post, change_post, delete_post,
            add_comment, change_comment, delete_comment,
        ])

        self.stdout.write(self.style.SUCCESS('Default groups created/updated'))
