from django.conf import settings
from django.db import models


class ConnexionUtilisateur(models.Model):
    utilisateur = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="historique_connexions",
    )
    session_key = models.CharField(max_length=40, blank=True, db_index=True)
    date_connexion = models.DateTimeField(auto_now_add=True, db_index=True)
    date_deconnexion = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ["-date_connexion"]
        verbose_name = "Connexion utilisateur"
        verbose_name_plural = "Historique des connexions"

    def __str__(self):
        return f"{self.utilisateur} - {self.date_connexion}"
