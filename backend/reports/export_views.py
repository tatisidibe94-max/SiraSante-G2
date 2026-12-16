from django.http import HttpResponseBadRequest

from accounts.decorators import roles_required
from accounts.models import User

from .exports import get_report_data, export_pdf, export_excel
from .periods import get_selected_month


@roles_required(User.Role.MEDECIN_CHEF, User.Role.RESPONSABLE_RAPPORTS)
def telecharger_pdf(request):
    date_debut, date_fin = get_selected_month(request)

    if date_debut is None:
        return HttpResponseBadRequest("Période invalide.")

    data = get_report_data(date_debut, date_fin)
    return export_pdf(data)


@roles_required(User.Role.MEDECIN_CHEF, User.Role.RESPONSABLE_RAPPORTS)
def telecharger_excel(request):
    date_debut, date_fin = get_selected_month(request)

    if date_debut is None:
        return HttpResponseBadRequest("Période invalide.")

    data = get_report_data(date_debut, date_fin)
    return export_excel(data)
