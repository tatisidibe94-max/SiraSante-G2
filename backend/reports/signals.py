from django.contrib.auth.signals import user_logged_in, user_logged_out
from django.dispatch import receiver
from django.utils import timezone

from .models import ConnexionUtilisateur


@receiver(user_logged_in, dispatch_uid="reports_user_logged_in")
def enregistrer_connexion(sender, request, user, **kwargs):
    session_key = request.session.session_key or ""

    ConnexionUtilisateur.objects.create(
        utilisateur=user,
        session_key=session_key,
    )


@receiver(user_logged_out, dispatch_uid="reports_user_logged_out")
def enregistrer_deconnexion(sender, request, user, **kwargs):
    if user is None:
        return

    session_key = request.session.session_key or ""

    if not session_key:
        return

    connexion = (
        ConnexionUtilisateur.objects
        .filter(
            utilisateur=user,
            session_key=session_key,
            date_deconnexion__isnull=True,
        )
        .order_by("-date_connexion")
        .first()
    )

    if connexion:
        connexion.date_deconnexion = timezone.now()
        connexion.save(update_fields=["date_deconnexion"])
