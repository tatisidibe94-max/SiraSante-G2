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
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for name in ("first_name", "last_name"):
            self.fields[name].required = True
        self.fields["password1"].label = "Mot de passe initial"

    class Meta:
        model = User
        fields = ("first_name", "last_name", "username", "role")
        labels = {
            "first_name": "Prénom",
            "last_name": "Nom",
            "username": "Identifiant",
            "role": "Rôle",
        }


class RoleForm(forms.Form):
    role = forms.ChoiceField(choices=User.Role.choices, label="Nouveau rôle")
