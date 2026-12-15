from django.contrib import messages
from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView
from django.shortcuts import redirect, render
from .forms import LoginForm
class SiraLoginView(LoginView):
    template_name = "accounts/login.html"
    authentication_form = LoginForm
    def form_invalid(self, form):
        messages.error(
            self.request,
            "Identifiant ou mot de passe incorrect."
        )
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
