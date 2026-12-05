from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from .models import User


class LoginForm(AuthenticationForm):
    username = forms.CharField(label="Identifiant")
    password = forms.CharField(label="Mot de passe", widget=forms.PasswordInput)


class CreateAccountForm(UserCreationForm):
    role = forms.ChoiceField(
        label="Rôle",
        choices=User.Role.choices,
        required=True,
    )

    class Meta:
        model = User
        fields = ("username", "first_name", "last_name", "role")

    def save(self, commit=True):
        user = super().save(commit=False)
        user.role = self.cleaned_data["role"]
        if commit:
            user.save()
        return user
