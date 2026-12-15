from datetime import date

from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from .models import Patient

User = get_user_model()


class PatientAccessTests(TestCase):
    def setUp(self):
        self.patient = Patient.objects.create(
            nom="Diallo",
            prenom="Aminata",
            date_naissance=date(1998, 5, 12),
            sexe="F",
            telephone="76123456",
        )

        self.urls = {
            "recherche": reverse("rechercher_patients"),
            "creation": reverse("creer_patient"),
            "fiche": reverse(
                "detail_patient",
                kwargs={"id_patient": self.patient.id_patient},
            ),
            "visite": reverse(
                "enregistrer_visite",
                kwargs={"id_patient": self.patient.id_patient},
            ),
        }

    def connecter_avec_role(self, role):
        user = User.objects.create_user(
            username=role.lower(),
            password="TestPass123!",
            role=role,
        )
        self.client.force_login(user)
        return user

    def test_visiteur_non_connecte_est_redirige(self):
        for url in self.urls.values():
            with self.subTest(url=url):
                response = self.client.get(url)
                self.assertEqual(response.status_code, 302)

    def test_agent_accueil_accede_aux_quatre_fonctionnalites(self):
        self.connecter_avec_role(User.Role.ACCUEIL)

        for url in self.urls.values():
            with self.subTest(url=url):
                response = self.client.get(url)
                self.assertEqual(response.status_code, 200)

    def test_soignant_peut_consulter_mais_pas_creer_ni_enregistrer(self):
        self.connecter_avec_role(User.Role.SOIGNANT)

        for key in ("recherche", "fiche"):
            with self.subTest(fonctionnalite=key):
                self.assertEqual(
                    self.client.get(self.urls[key]).status_code, 200
                )

        for key in ("creation", "visite"):
            with self.subTest(fonctionnalite=key):
                self.assertEqual(
                    self.client.get(self.urls[key]).status_code, 403
                )

    def test_medecin_chef_peut_consulter_mais_pas_creer_ni_enregistrer(self):
        self.connecter_avec_role(User.Role.MEDECIN_CHEF)

        for key in ("recherche", "fiche"):
            with self.subTest(fonctionnalite=key):
                self.assertEqual(
                    self.client.get(self.urls[key]).status_code, 200
                )

        for key in ("creation", "visite"):
            with self.subTest(fonctionnalite=key):
                self.assertEqual(
                    self.client.get(self.urls[key]).status_code, 403
                )

    def test_roles_non_habilites_ne_peuvent_acceder_aux_dossiers(self):
        roles = (
            User.Role.CAISSIER,
            User.Role.RESPONSABLE_RAPPORTS,
            User.Role.PHARMACIEN,
        )

        for role in roles:
            self.client.logout()
            self.connecter_avec_role(role)

            for url in self.urls.values():
                with self.subTest(role=role, url=url):
                    self.assertEqual(
                        self.client.get(url).status_code, 403
                    )
