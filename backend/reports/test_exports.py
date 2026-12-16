from datetime import date, datetime

from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from patients.models import Patient, Visite
from consultations.models import Consultation
from .models import ConnexionUtilisateur
from .exports import get_report_data

User = get_user_model()


class DashboardExportTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username="responsable_export",
            password="TestPass123!",
            role=User.Role.RESPONSABLE_RAPPORTS,
        )
        self.client.force_login(self.user)

    def test_pdf_export_returns_valid_pdf(self):
        response = self.client.get(
            reverse("reports_export_pdf"),
            {"mois": "12", "annee": "2026"},
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response["Content-Type"], "application/pdf")
        self.assertTrue(response.content.startswith(b"%PDF"))
        self.assertIn(".pdf", response["Content-Disposition"])

    def test_excel_export_returns_valid_workbook(self):
        response = self.client.get(
            reverse("reports_export_excel"),
            {"mois": "12", "annee": "2026"},
        )

        self.assertEqual(response.status_code, 200)
        self.assertIn("spreadsheetml", response["Content-Type"])
        self.assertTrue(response.content.startswith(b"PK"))
        self.assertIn(".xlsx", response["Content-Disposition"])

    def test_export_rejects_invalid_month(self):
        response = self.client.get(
            reverse("reports_export_pdf"),
            {"mois": "13", "annee": "2026"},
        )

        self.assertEqual(response.status_code, 400)

    def test_export_rejects_invalid_year(self):
        response = self.client.get(
            reverse("reports_export_excel"),
            {"mois": "12", "annee": "1899"},
        )

        self.assertEqual(response.status_code, 400)

    def test_export_defaults_to_current_month(self):
        response = self.client.get(reverse("reports_export_pdf"))

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response["Content-Type"], "application/pdf")

    def test_accueil_cannot_download_pdf(self):
        accueil = User.objects.create_user(
            username="agent_accueil_test",
            password="TestPass123!",
            role=User.Role.ACCUEIL,
        )
        self.client.force_login(accueil)

        response = self.client.get(reverse("reports_export_pdf"))

        self.assertEqual(response.status_code, 403)

    def test_caissier_cannot_download_excel(self):
        caissier = User.objects.create_user(
            username="caissier_test",
            password="TestPass123!",
            role=User.Role.CAISSIER,
        )
        self.client.force_login(caissier)

        response = self.client.get(reverse("reports_export_excel"))

        self.assertEqual(response.status_code, 403)

    def test_report_data_is_filtered_by_selected_month(self):
        ConnexionUtilisateur.objects.all().delete()
        patient = Patient.objects.create(
            nom="Diallo",
            prenom="Aminata",
            date_naissance=date(1998, 5, 12),
            sexe="F",
            telephone="76123456",
        )

        visite_decembre = Visite.objects.create(
            patient=patient,
            agent_reception=self.user,
            service="CURATIVE",
            urgence=True,
        )
        visite_novembre = Visite.objects.create(
            patient=patient,
            agent_reception=self.user,
            service="CURATIVE",
            urgence=True,
        )

        connexion_decembre = ConnexionUtilisateur.objects.create(
            utilisateur=self.user,
        )
        connexion_novembre = ConnexionUtilisateur.objects.create(
            utilisateur=self.user,
        )

        fuseau = timezone.get_current_timezone()

        Visite.objects.filter(pk=visite_decembre.pk).update(
            date_arrivee=datetime(2026, 12, 15, 10, 0, tzinfo=fuseau)
        )
        Visite.objects.filter(pk=visite_novembre.pk).update(
            date_arrivee=datetime(2026, 11, 15, 10, 0, tzinfo=fuseau)
        )

        ConnexionUtilisateur.objects.filter(pk=connexion_decembre.pk).update(
            date_connexion=datetime(2026, 12, 10, 8, 0, tzinfo=fuseau)
        )
        ConnexionUtilisateur.objects.filter(pk=connexion_novembre.pk).update(
            date_connexion=datetime(2026, 11, 10, 8, 0, tzinfo=fuseau)
        )

        data = get_report_data(
            date(2026, 12, 1),
            date(2026, 12, 31),
        )

        self.assertEqual(data["nombre_urgences"], 1)
        self.assertEqual(data["connexions"].count(), 1)
        self.assertEqual(
            data["connexions"].first().pk,
            connexion_decembre.pk,
        )


class ConsultationReportTests(TestCase):
    def setUp(self):
        self.soignant = User.objects.create_user(
            username="soignant_m6",
            password="TestPass123!",
            role=User.Role.SOIGNANT,
        )

    def creer_patient(self, nom):
        return Patient.objects.create(
            nom=nom,
            prenom="Test",
            date_naissance=date(1998, 5, 12),
            sexe="F",
            telephone="76123456",
        )

    def creer_consultation(self, patient, date_consultation):
        visite = Visite.objects.create(
            patient=patient,
            service="CURATIVE",
        )
        return Consultation.objects.create(
            patient=patient,
            visite=visite,
            soignant=self.soignant,
            date_consultation=timezone.make_aware(
                datetime(*date_consultation)
            ),
            motif="Consultation de test",
            observations="Observations de test",
            diagnostic="Diagnostic de test",
        )

    def test_indicateurs_comptent_patients_distincts_et_consultations(self):
        patient_a = self.creer_patient("Diallo")
        patient_b = self.creer_patient("Traore")

        self.creer_consultation(patient_a, (2026, 12, 5, 10, 0))
        self.creer_consultation(patient_a, (2026, 12, 15, 10, 0))
        self.creer_consultation(patient_b, (2026, 12, 20, 10, 0))
        self.creer_consultation(patient_b, (2026, 11, 20, 10, 0))

        data = get_report_data(
            date(2026, 12, 1),
            date(2026, 12, 31),
        )

        self.assertEqual(data["patients_pris_en_charge"], 2)
        self.assertEqual(data["nombre_consultations"], 3)
