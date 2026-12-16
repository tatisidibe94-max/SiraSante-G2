from datetime import date

from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from patients.models import Patient, Visite

from .models import Consultation

User = get_user_model()


class ConsultationAccessTests(TestCase):
    def setUp(self):
        self.soignant = User.objects.create_user(
            username="soignant_consultation",
            password="TestPass123!",
            role=User.Role.SOIGNANT,
        )

        self.patient = Patient.objects.create(
            nom="Diallo",
            prenom="Aminata",
            date_naissance=date(1998, 5, 12),
            sexe="F",
            telephone="76123456",
        )

        self.visite = Visite.objects.create(
            patient=self.patient,
            service="CURATIVE",
        )

        self.url_creation = reverse(
            "creer_consultation",
            kwargs={"id_patient": self.patient.id_patient},
        )

    def connecter_avec_role(self, role):
        user = User.objects.create_user(
            username=role.lower(),
            password="TestPass123!",
            role=role,
        )
        self.client.force_login(user)
        return user

    def donnees_consultation(self, **modifications):
        donnees = {
            "visite": str(self.visite.pk),
            "date_consultation": "2026-12-16T10:30",
            "motif": "Douleurs abdominales",
            "observations": "Douleurs depuis deux jours",
            "diagnostic": "Gastrite suspectée",
        }
        donnees.update(modifications)
        return donnees

    def test_visiteur_non_connecte_est_redirige(self):
        response = self.client.get(self.url_creation)
        self.assertEqual(response.status_code, 302)

    def test_soignant_accede_au_formulaire_de_creation(self):
        self.client.force_login(self.soignant)

        response = self.client.get(self.url_creation)

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Nouvelle consultation")

    def test_roles_non_habilites_ne_peuvent_pas_creer(self):
        roles = (
            User.Role.ACCUEIL,
            User.Role.MEDECIN_CHEF,
            User.Role.CAISSIER,
            User.Role.RESPONSABLE_RAPPORTS,
            User.Role.PHARMACIEN,
        )

        for role in roles:
            self.client.logout()
            self.connecter_avec_role(role)

            with self.subTest(role=role):
                response = self.client.get(self.url_creation)
                self.assertEqual(response.status_code, 403)

    def test_consultation_enregistree_avec_patient_visite_et_soignant(self):
        self.client.force_login(self.soignant)

        response = self.client.post(
            self.url_creation,
            self.donnees_consultation(),
        )

        self.assertRedirects(
            response,
            reverse(
                "detail_patient",
                kwargs={"id_patient": self.patient.id_patient},
            ),
        )

        consultation = Consultation.objects.get()

        self.assertEqual(consultation.patient, self.patient)
        self.assertEqual(consultation.visite, self.visite)
        self.assertEqual(consultation.soignant, self.soignant)
        self.assertEqual(consultation.motif, "Douleurs abdominales")
        self.assertEqual(consultation.diagnostic, "Gastrite suspectée")

    def test_visite_d_un_autre_patient_est_refusee(self):
        autre_patient = Patient.objects.create(
            nom="Traore",
            prenom="Mariam",
            date_naissance=date(1995, 3, 10),
            sexe="F",
            telephone="76111111",
        )

        autre_visite = Visite.objects.create(
            patient=autre_patient,
            service="CURATIVE",
        )

        self.client.force_login(self.soignant)

        response = self.client.post(
            self.url_creation,
            self.donnees_consultation(visite=str(autre_visite.pk)),
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(Consultation.objects.count(), 0)
        self.assertIn("visite", response.context["form"].errors)

    def test_formulaire_vide_est_refuse(self):
        self.client.force_login(self.soignant)

        response = self.client.post(self.url_creation, {})

        self.assertEqual(response.status_code, 200)
        self.assertEqual(Consultation.objects.count(), 0)
        self.assertTrue(response.context["form"].errors)


class ConsultationDetailAccessTests(TestCase):
    def setUp(self):
        self.soignant = User.objects.create_user(
            username="soignant_detail",
            password="TestPass123!",
            role=User.Role.SOIGNANT,
        )

        self.patient = Patient.objects.create(
            nom="Diallo",
            prenom="Aminata",
            date_naissance=date(1998, 5, 12),
            sexe="F",
            telephone="76222222",
        )

        self.visite = Visite.objects.create(
            patient=self.patient,
            service="CURATIVE",
        )

        self.consultation = Consultation.objects.create(
            patient=self.patient,
            visite=self.visite,
            soignant=self.soignant,
            motif="Fièvre",
            observations="Température élevée",
            diagnostic="Infection suspectée",
        )

        self.url = reverse(
            "detail_consultation",
            kwargs={"id_consultation": self.consultation.pk},
        )

    def test_visiteur_non_connecte_est_redirige(self):
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, 302)

    def test_soignant_peut_voir_les_details(self):
        self.client.force_login(self.soignant)

        response = self.client.get(self.url)

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Température élevée")
        self.assertContains(response, "Infection suspectée")

    def test_roles_non_habilites_ne_peuvent_pas_voir_les_details(self):
        roles = (
            User.Role.ACCUEIL,
            User.Role.MEDECIN_CHEF,
            User.Role.CAISSIER,
            User.Role.RESPONSABLE_RAPPORTS,
            User.Role.PHARMACIEN,
        )

        for role in roles:
            self.client.logout()
            user = User.objects.create_user(
                username=f"detail_{role.lower()}",
                password="TestPass123!",
                role=role,
            )
            self.client.force_login(user)

            with self.subTest(role=role):
                response = self.client.get(self.url)
                self.assertEqual(response.status_code, 403)

    def test_fiche_patient_ne_montre_pas_l_historique_medical_a_accueil(self):
        accueil = User.objects.create_user(
            username="accueil_historique",
            password="TestPass123!",
            role=User.Role.ACCUEIL,
        )
        self.client.force_login(accueil)

        response = self.client.get(
            reverse(
                "detail_patient",
                kwargs={"id_patient": self.patient.id_patient},
            )
        )

        self.assertEqual(response.status_code, 200)
        self.assertNotContains(response, "Infection suspectée")

    def test_fiche_patient_affiche_l_historique_medical_au_soignant(self):
        self.client.force_login(self.soignant)

        response = self.client.get(
            reverse(
                "detail_patient",
                kwargs={"id_patient": self.patient.id_patient},
            )
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Infection suspectée")
        self.assertContains(response, reverse("detail_consultation", kwargs={"id_consultation": self.consultation.pk}))
