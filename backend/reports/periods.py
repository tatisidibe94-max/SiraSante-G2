import calendar

from django.utils import timezone
from django.utils.dateparse import parse_date


def get_selected_period(request):
    today = timezone.localdate()
    first_day = today.replace(day=1)
    last_day = today.replace(
        day=calendar.monthrange(today.year, today.month)[1]
    )

    date_debut = parse_date(request.GET.get("date_debut", "")) or first_day
    date_fin = parse_date(request.GET.get("date_fin", "")) or last_day

    if date_debut > date_fin:
        return None, None

    return date_debut, date_fin


def get_selected_month(request):
    today = timezone.localdate()

    mois_param = request.GET.get("mois")
    annee_param = request.GET.get("annee")

    if not mois_param and not annee_param:
        mois = today.month
        annee = today.year
    else:
        try:
            mois = int(mois_param)
            annee = int(annee_param)
        except (TypeError, ValueError):
            return None, None

    if not 1 <= mois <= 12 or not 1900 <= annee <= 9999:
        return None, None

    date_debut = today.replace(year=annee, month=mois, day=1)
    dernier_jour = calendar.monthrange(annee, mois)[1]
    date_fin = date_debut.replace(day=dernier_jour)

    return date_debut, date_fin
