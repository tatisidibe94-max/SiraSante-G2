from django.urls import path

from . import views, export_views

urlpatterns = [
    path("", views.dashboard, name="reports_dashboard"),
    path("export/pdf/", export_views.telecharger_pdf, name="reports_export_pdf"),
    path("export/excel/", export_views.telecharger_excel, name="reports_export_excel"),
]
