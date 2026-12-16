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
