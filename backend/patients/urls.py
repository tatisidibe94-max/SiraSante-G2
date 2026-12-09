from django.urls import path
from . import views

urlpatterns = [
    path('', views.rechercher_patients, name='rechercher_patients'),
    path('nouveau/', views.creer_patient, name='creer_patient'),
    path('<uuid:id_patient>/', views.detail_patient, name='detail_patient'),
    path('<uuid:id_patient>/visite/', views.enregistrer_visite, name='enregistrer_visite'),
]
