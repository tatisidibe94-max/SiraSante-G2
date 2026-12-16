import calendar

from django.shortcuts import render
from django.utils import timezone

from accounts.decorators import roles_required
from accounts.models import User
from patients.models import Visite
from consultations.models import Consultation

from .models import ConnexionUtilisateur
from .periods import get_selected_period


@roles_required(User.Role.MEDECIN_CHEF, User.Role.RESPONSABLE_RAPPORTS)
def dashboard(request):
    date_debut, date_fin = get_selected_period(request)

    if date_debut is None:
        today = timezone.localdate()
        date_debut = today.replace(day=1)
        date_fin = today.replace(
            day=calendar.monthrange(today.year, today.month)[1]
        )
        erreur_periode = True
    else:
        erreur_periode = False

    visites = Visite.objects.filter(
        date_arrivee__date__gte=date_debut,
        date_arrivee__date__lte=date_fin,
    )

    consultations = Consultation.objects.filter(
        date_consultation__date__gte=date_debut,
        date_consultation__date__lte=date_fin,
    )

    connexions = ConnexionUtilisateur.objects.filter(
        date_connexion__date__gte=date_debut,
        date_connexion__date__lte=date_fin,
    ).select_related("utilisateur").order_by("-date_connexion")

    context = {
        "date_debut": date_debut,
        "date_fin": date_fin,
        "nombre_urgences": visites.filter(urgence=True).count(),
        "nombre_consultations": consultations.count(),
        "patients_pris_en_charge": consultations.values(
            "patient_id"
        ).distinct().count(),
        "connexions": connexions[:50],
        "erreur_periode": erreur_periode,
        "patients_pris_en_charge_disponible": True,
    }

    return render(request, "reports/dashboard.html", context)
