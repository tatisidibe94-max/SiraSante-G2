from datetime import date, datetime, time

from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from patients.models import Patient, Visite

User = get_user_model()


class DashboardTests(TestCase):
    def setUp(self):
        self.doctor = User.objects.create_user(
            username="medecin_test",
            password="TestPass123!",
            role=User.Role.MEDECIN_CHEF,
        )
        self.report_manager = User.objects.create_user(
            username="responsable_test",
            password="TestPass123!",
            role=User.Role.RESPONSABLE_RAPPORTS,
        )
        self.cashier = User.objects.create_user(
            username="caissier_test",
            password="TestPass123!",
            role=User.Role.CAISSIER,
        )
        self.reception = User.objects.create_user(
            username="accueil_test",
            password="TestPass123!",
            role=User.Role.ACCUEIL,
        )

        self.patient = Patient.objects.create(
            nom="Diallo",
            prenom="Aminata",
            date_naissance=date(1995, 5, 10),
            sexe="F",
            telephone="70000001",
        )

    def test_doctor_can_access_dashboard(self):
        self.client.force_login(self.doctor)
        response = self.client.get(reverse("reports_dashboard"))
        self.assertEqual(response.status_code, 200)

    def test_report_manager_can_access_dashboard(self):
        self.client.force_login(self.report_manager)
        response = self.client.get(reverse("reports_dashboard"))
        self.assertEqual(response.status_code, 200)

    def test_cashier_cannot_access_dashboard(self):
        self.client.force_login(self.cashier)
        response = self.client.get(reverse("reports_dashboard"))
        self.assertEqual(response.status_code, 403)

    def test_reception_cannot_access_dashboard(self):
        self.client.force_login(self.reception)
        response = self.client.get(reverse("reports_dashboard"))
        self.assertEqual(response.status_code, 403)

    def test_anonymous_user_is_redirected_to_login(self):
        response = self.client.get(reverse("reports_dashboard"))
        self.assertEqual(response.status_code, 302)
        self.assertIn(reverse("login"), response.url)

    def test_dashboard_counts_emergency_visits(self):
        Visite.objects.create(
            patient=self.patient,
            service="CURATIVE",
            urgence=True,
            motif_urgence="Douleur aiguë",
        )
        Visite.objects.create(
            patient=self.patient,
            service="CURATIVE",
            urgence=False,
        )

        self.client.force_login(self.doctor)
        response = self.client.get(reverse("reports_dashboard"))

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.context["nombre_urgences"], 1)


class DashboardPeriodTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username="medecin_periode",
            password="TestPass123!",
            role=User.Role.MEDECIN_CHEF,
        )
        self.patient = Patient.objects.create(
            nom="Traore",
            prenom="Fatou",
            date_naissance=date(1990, 3, 15),
            sexe="F",
            telephone="70000002",
        )

    def test_dashboard_respects_selected_period(self):
        visite_dans_periode = Visite.objects.create(
            patient=self.patient,
            service="CURATIVE",
            urgence=True,
            motif_urgence="Urgence test",
        )
        visite_hors_periode = Visite.objects.create(
            patient=self.patient,
            service="CURATIVE",
            urgence=True,
            motif_urgence="Autre urgence",
        )

        date_debut = date(2026, 12, 1)
        date_fin = date(2026, 12, 10)

        Visite.objects.filter(pk=visite_dans_periode.pk).update(
            date_arrivee=timezone.make_aware(
                datetime.combine(date(2026, 12, 5), time(10, 0))
            )
        )
        Visite.objects.filter(pk=visite_hors_periode.pk).update(
            date_arrivee=timezone.make_aware(
                datetime.combine(date(2026, 12, 15), time(10, 0))
            )
        )

        self.client.force_login(self.user)
        response = self.client.get(
            reverse("reports_dashboard"),
            {
                "date_debut": date_debut.isoformat(),
                "date_fin": date_fin.isoformat(),
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.context["nombre_urgences"], 1)
        self.assertEqual(response.context["date_debut"], date_debut)
        self.assertEqual(response.context["date_fin"], date_fin)
