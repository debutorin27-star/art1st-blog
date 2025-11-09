from django.urls import path
from .views import AboutView, ContactsView, SignupView

app_name = 'pages'

urlpatterns = [
    path('about/', AboutView.as_view(), name='about'),
    path('contacts/', ContactsView.as_view(), name='contacts'),
    path('accounts/signup/', SignupView.as_view(), name='signup'),
]
