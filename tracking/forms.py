from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User
from .models import Package

class CustomUserCreationForm(UserCreationForm):
    email = forms.EmailField(required=True)
    
    class Meta:
        model = User
        fields = ('username', 'email', 'password1', 'password2')
        widgets = {
            'username': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Имя пользователя'}),
            'email': forms.EmailInput(attrs={'class': 'form-input', 'placeholder': 'Email'}),
        }

class CustomAuthenticationForm(AuthenticationForm):
    username = forms.CharField(widget=forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Имя пользователя'}))
    password = forms.CharField(widget=forms.PasswordInput(attrs={'class': 'form-input', 'placeholder': 'Пароль'}))

class PackageForm(forms.ModelForm):
    class Meta:
        model = Package
        fields = ['sender', 'recipient', 'recipient_phone', 'origin_city', 'destination_city', 'weight', 'expected_delivery']
        widgets = {
            'sender': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Отправитель'}),
            'recipient': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Получатель'}),
            'recipient_phone': forms.TextInput(attrs={'class': 'form-input', 'placeholder': '+7 (___) ___-__-__'}),
            'origin_city': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Город отправления'}),
            'destination_city': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Город назначения'}),
            'weight': forms.NumberInput(attrs={'class': 'form-input', 'placeholder': 'Вес (кг)'}),
            'expected_delivery': forms.DateInput(attrs={'class': 'form-input', 'type': 'date'}),
        }