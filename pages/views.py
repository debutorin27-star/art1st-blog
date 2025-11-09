from django.views.generic import TemplateView, CreateView, FormView
from django.urls import reverse_lazy
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from .forms import ContactForm

class AboutView(TemplateView):
    template_name = 'pages/about.html'

class ContactsView(CreateView):
    template_name = 'pages/contacts.html'
    form_class = ContactForm
    success_url = reverse_lazy('pages:contacts')

    def form_valid(self, form):
        return super().form_valid(form)


class SignupView(FormView):
    template_name = 'registration/signup.html'
    form_class = UserCreationForm
    success_url = reverse_lazy('blog:home')

    def form_valid(self, form):
        user = form.save()
        # Auto-login new user
        login(self.request, user)
        # Ensure AuthorProfile exists (signal will also handle this if present)
        try:
            from blog.models import AuthorProfile
            AuthorProfile.objects.get_or_create(user=user, defaults={"display_name": user.username})
        except Exception:
            pass
        return super().form_valid(form)
