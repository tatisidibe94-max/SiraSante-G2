from django.contrib import admin
from django.urls import path
from accounts import views
urlpatterns = [
    path("personnel/", views.personnel, name="personnel"),
    path("personnel/<int:pk>/role/", views.change_role, name="change_role"),
    path("admin/", admin.site.urls),
    path("", views.home, name="home"),
    path("connexion/", views.login_view, name="login"),
    path("deconnexion/", views.logout_view, name="logout"),
    path("comptes/nouveau/", views.create_account, name="create_account"),
    path("dossier-medical/demo/", views.medical_demo, name="medical_demo"),
]
