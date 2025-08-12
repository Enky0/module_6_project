from django.contrib.auth.views import LoginView, LogoutView
from django.views.generic import CreateView

from config import settings
from users.forms import UserRegisterForm
from django.contrib import messages
from django.urls import reverse_lazy
from django.core.mail import send_mail


class UserRegisterView(CreateView):
    form_class = UserRegisterForm
    template_name = 'users/register.html'
    success_url = reverse_lazy('home')

    def form_valid(self, form):
        response = super().form_valid(form)
        user = form.instance
        self.send_welcome_email(user.email)
        messages.success(self.request, 'Регистрация прошла успешно!')
        return response

    def send_welcome_email(self, user_email):
        subject = 'Успешная регистрация'
        message = 'Спасибо за регистрацию!'
        from_email = settings.DEFAULT_FROM_EMAIL
        recipient_list = [user_email]
        send_mail(subject, message, from_email, recipient_list)


class UserLoginView(LoginView):
    template_name = 'users/login.html'
    success_url = reverse_lazy('home')


class UserLogoutView(LogoutView):
    next_page = reverse_lazy('home')
