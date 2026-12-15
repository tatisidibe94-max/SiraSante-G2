from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from .models import User
class LoginForm(AuthenticationForm):
    username = forms.CharField(label="Identifiant")
    password = forms.CharField(
        label="Mot de passe",
        widget=forms.PasswordInput
    )
class PersonnelCreationForm(UserCreationForm):
    class Meta:
        model = User
        fields = ("first_name", "last_name", "username", "role")
        labels = {
            "first_name": "Prénom",
            "last_name": "Nom",
            "username": "Identifiant",
            "role": "Rôle",
        }
