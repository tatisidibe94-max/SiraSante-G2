from django.conf import settings
from django.core.exceptions import ValidationError
from django.db import models
from django.utils import timezone


class Consultation(models.Model):
    patient = models.ForeignKey(
        "patients.Patient",
        on_delete=models.PROTECT,
        related_name="consultations",
    )

    visite = models.ForeignKey(
        "patients.Visite",
        on_delete=models.PROTECT,
        related_name="consultations",
    )

    soignant = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="consultations_effectuees",
    )

    date_consultation = models.DateTimeField(default=timezone.now)
    motif = models.TextField()
    observations = models.TextField()
    diagnostic = models.TextField()

    class Meta:
        ordering = ["-date_consultation"]
        verbose_name = "Consultation"
        verbose_name_plural = "Consultations"

    def clean(self):
        super().clean()

        if self.patient_id and self.visite_id:
            if self.visite.patient_id != self.patient_id:
                raise ValidationError({
                    "visite": (
                        "La visite sélectionnée ne correspond pas "
                        "au patient de cette consultation."
                    )
                })

    def __str__(self):
        return (
            f"Consultation de {self.patient} "
            f"le {self.date_consultation:%d/%m/%Y}"
        )
