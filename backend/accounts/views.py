from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView
from django.shortcuts import redirect, render
from django.views.decorators.http import require_POST

from .decorators import roles_required
from .forms import LoginForm, CreateAccountForm
from .models import User


class SiraLoginView(LoginView):
    template_name = "accounts/login.html"
    authentication_form = LoginForm

    def form_invalid(self, form):
        # Message volontairement général : ne révèle pas si l'identifiant
        # ou le mot de passe est incorrect.
        messages.error(self.request, "Identifiant ou mot de passe incorrect.")
        return super().form_invalid(form)


def login_view(request):
    return SiraLoginView.as_view()(request)


@login_required
def logout_view(request):
    if request.method == "POST":
        logout(request)
        return redirect("login")
    return render(request, "accounts/confirm_logout.html")


@login_required
def home(request):
    return render(request, "accounts/home.html")


@roles_required(User.Role.MEDECIN_CHEF)
def create_account(request):
    if request.method == "POST":
        form = CreateAccountForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Le compte a été créé avec succès.")
            return redirect("home")
    else:
        form = CreateAccountForm()
    return render(request, "accounts/create_account.html", {"form": form})


@roles_required(User.Role.MEDECIN_CHEF)
def medical_demo(request):
    # Page de démonstration protégée. Le module M2 branchera ensuite
    # les vrais dossiers patients sur cette règle d'accès.
    return render(request, "accounts/medical_demo.html")
