from django.urls import path
from . import views

urlpatterns = [
    path('nouveau/', views.creer_patient, name='creer_patient'),
    path('<uuid:id_patient>/', views.detail_patient, name='detail_patient'),
]
