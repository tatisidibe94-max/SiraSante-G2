from django.urls import path

from . import views

urlpatterns = [
    path(
        "patient/<uuid:id_patient>/nouvelle/",
        views.creer_consultation,
        name="creer_consultation",
    ),
    path(
        "<int:id_consultation>/",
        views.detail_consultation,
        name="detail_consultation",
    ),
]
