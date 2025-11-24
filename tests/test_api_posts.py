import pytest
from django.urls import reverse
from django.contrib.auth import get_user_model
from rest_framework.test import APIClient
from blog.models import Post

User = get_user_model()

@pytest.mark.django_db
def test_list_posts_api():
    client = APIClient()
    url = reverse('post-list')
    resp = client.get(url)
    assert resp.status_code == 200

@pytest.mark.django_db
def test_create_post_api_authenticated():
    user = User.objects.create_user(username='user1', password='pass1234', email='u1@example.com')
    client = APIClient()
    client.force_authenticate(user=user)

    url = reverse('post-list')
    payload = {
        'title': 'API post',
        'summary': 'via api',
        'content': 'content',
        'tag_ids': [],
        'is_published': True,
    }
    resp = client.post(url, payload, format='json')
    assert resp.status_code == 201
    assert Post.objects.filter(title='API post').exists()
