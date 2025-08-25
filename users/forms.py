from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from users.models import BaseUser

class UserRegisterForm(UserCreationForm):
    email = forms.EmailField(required=True, label='Email')
    phone = forms.CharField(required=False, label='Номер телефона')
    avatar = forms.ImageField(required=False, label='Аватар')
    country = forms.CharField(required=False, label='Страна')

    class Meta:
        model = BaseUser
        fields = ['email', 'password1', 'password2', 'phone', 'avatar', 'country']

    def clean_phone(self):
        phone = self.cleaned_data.get('phone')
        if phone and not phone.isdigit():
            raise forms.ValidationError('Номер телефона должен содержать только цифры.')
        return phone

class UserLoginForm(AuthenticationForm):
    username = forms.EmailField(label='Email')
