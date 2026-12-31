from django.views.decorators.cache import never_cache
from django.contrib import messages
from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST
from .forms import RoleForm, LoginForm, PersonnelCreationForm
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
@roles_required(User.Role.MEDECIN_CHEF)
def create_account(request):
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


@never_cache
@roles_required(User.Role.MEDECIN_CHEF)
def personnel(request):
    agents = User.objects.order_by("last_name", "first_name", "username")
    return render(request, "accounts/roles.html", {"agents": agents, "roles": User.Role.choices})


@never_cache
@roles_required(User.Role.MEDECIN_CHEF)
@require_POST
def change_role(request, pk):
    agent = get_object_or_404(User, pk=pk)
    form = RoleForm(request.POST)
    if agent.pk == request.user.pk or agent.is_staff or agent.is_superuser:
        return render(request, "403.html", status=403)
    if form.is_valid():
        role = form.cleaned_data["role"]
        updated = User.objects.filter(
            pk=pk, is_staff=False, is_superuser=False, role=request.POST.get("previous")
        ).update(role=role)
        if updated:
            messages.success(request, f"Rôle de {agent.username} mis à jour.")
        else:
            messages.error(request, "Le compte a changé. Vérifiez son rôle avant de réessayer.")
    else:
        messages.error(request, "Sélectionnez un rôle valide.")
    return redirect("personnel")
