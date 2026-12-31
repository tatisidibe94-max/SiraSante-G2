from django.views.decorators.cache import never_cache
from django.contrib import messages
from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView
from django.core.exceptions import PermissionDenied
from django.shortcuts import redirect, render
from .forms import LoginForm, PersonnelCreationForm
from .decorators import roles_required
from .models import User


class SiraLoginView(LoginView):
    template_name = "accounts/login.html"
    authentication_form = LoginForm
    def form_invalid(self, form):
        if form.non_field_errors():
            messages.error(self.request, "Identifiant ou mot de passe incorrect.")
        return super().form_invalid(form)


def login_view(request):
    return SiraLoginView.as_view()(request)


@never_cache
@login_required
def logout_view(request):
    if request.method == "POST":
        logout(request)
        return redirect("login")
    return render(request, "accounts/confirm_logout.html")


@never_cache
@login_required
def home(request):
    return render(request, "accounts/home.html")


@never_cache
@login_required
def create_account(request):
    if not request.user.is_superuser:
        raise PermissionDenied
    if request.method == "POST":
        form = PersonnelCreationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(
                request,
                "Le compte du personnel a été créé avec succès."
            )
            return redirect("create_account")
    else:
        form = PersonnelCreationForm()
    return render(
        request,
        "accounts/create_account.html",
        {"form": form}
    )


@never_cache
@roles_required(User.Role.MEDECIN_CHEF)
def medical_demo(request):
    return render(request, "accounts/medical_demo.html")
