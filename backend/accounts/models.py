from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    class Role(models.TextChoices):
        ACCUEIL = "ACCUEIL", "Agent d'accueil"
        CAISSIER = "CAISSIER", "Caissier"
        MEDECIN_CHEF = "MEDECIN_CHEF", "Médecin-chef"
        SOIGNANT = "SOIGNANT", "Soignant"
        RESPONSABLE_RAPPORTS = "RESPONSABLE_RAPPORTS", "Responsable des rapports"
        PHARMACIEN = "PHARMACIEN", "Agent de pharmacie"

    role = models.CharField(
        max_length=20,
        choices=Role.choices,
        blank=False,
        null=False,
        verbose_name="Rôle",
    )

    def __str__(self):
        return f"{self.username} ({self.get_role_display()})"
