import uuid
from datetime import datetime
from django.db import models
from django.conf import settings


class Patient(models.Model):
    SEXE_CHOICES = [
        ('M', 'Masculin'),
        ('F', 'Féminin'),
    ]

    id_patient = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    numero_dossier = models.CharField(max_length=20, unique=True, editable=False)
    code_qr = models.CharField(max_length=50, unique=True, editable=False)
    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    date_naissance = models.DateField()
    sexe = models.CharField(max_length=1, choices=SEXE_CHOICES)
    adresse = models.CharField(max_length=255, blank=True)
    telephone = models.CharField(max_length=20)
    numero_contact = models.CharField(max_length=20, blank=True)
    date_creation = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.numero_dossier:
            annee = datetime.now().year
            total = Patient.objects.filter(numero_dossier__startswith=f"BKD-{annee}-").count() + 1
            self.numero_dossier = f"BKD-{annee}-{total:05d}"
            self.code_qr = f"QR-{self.numero_dossier}"
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.numero_dossier} — {self.prenom} {self.nom}"


class Visite(models.Model):
    SERVICE_CHOICES = [
        ('CURATIVE', 'Consultation curative'),
        ('CPN', 'Consultation prénatale (CPN)'),
        ('VACCINATION', 'Vaccination'),
        ('CHIRURGIE', 'Petite chirurgie'),
    ]

    id_visite = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    patient = models.ForeignKey(Patient, on_delete=models.PROTECT, related_name='visites')
    agent_reception = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="visites_enregistrees",
    )
    date_arrivee = models.DateTimeField(auto_now_add=True)
    service = models.CharField(max_length=30, choices=SERVICE_CHOICES)
    statut = models.CharField(max_length=30, default='EN_ATTENTE')
    assurance = models.CharField(max_length=100, blank=True, default='Aucune')
    urgence = models.BooleanField(default=False)
    motif_urgence = models.TextField(blank=True)

    def __str__(self):
        return f"Visite {self.patient.numero_dossier} ({self.get_service_display()})"
