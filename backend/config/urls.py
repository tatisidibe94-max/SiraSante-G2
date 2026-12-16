from django.contrib import admin
from django.urls import path, include
from accounts import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", views.home, name="home"),
    path("connexion/", views.login_view, name="login"),
    path("deconnexion/", views.logout_view, name="logout"),
    path("comptes/nouveau/", views.create_account, name="create_account"),
    path("dossier-medical/demo/", views.medical_demo, name="medical_demo"),
    path("patients/", include("patients.urls")),
    path("consultations/", include("consultations.urls")),
    path("rapports/", include("reports.urls")),
]
