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
from django.utils.http import urlencode


class PatientDuplicateTests(TestCase):
    def setUp(self):
        self.agent = User.objects.create_user(
            username="agent_doublons",
            password="TestPass123!",
            role=User.Role.ACCUEIL,
        )
        self.client.force_login(self.agent)

        self.donnees = {
            "nom": "Traore",
            "prenom": "Aminata",
            "date_naissance": "1998-05-12",
            "sexe": "F",
            "adresse": "Bamako",
            "telephone": "76123456",
            "numero_contact": "",
        }

    def creer_candidat(self):
        return Patient.objects.create(
            nom=self.donnees["nom"],
            prenom=self.donnees["prenom"],
            date_naissance=date(1998, 5, 12),
            sexe="F",
            adresse="Bamako",
            telephone=self.donnees["telephone"],
        )

    def lancer_verification(self):
        return self.client.post(
            reverse("creer_patient"),
            self.donnees,
        )

    def test_detecte_plusieurs_dossiers_candidats(self):
        self.creer_candidat()
        self.creer_candidat()

        response = self.lancer_verification()

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.context["doublons"]), 2)
        self.assertFalse(response.context["confirmation_autorisee"])
        self.assertEqual(Patient.objects.count(), 2)

    def test_confirmation_refusee_avant_consultation(self):
        self.creer_candidat()
        self.lancer_verification()

        response = self.client.post(
            reverse("creer_patient"),
            {"confirmer_creation": "1"},
        )

        self.assertEqual(response.status_code, 200)
        self.assertFalse(response.context["confirmation_autorisee"])
        self.assertEqual(Patient.objects.count(), 1)

    def test_confirmation_autorisee_apres_consultation_de_tous_les_candidats(self):
        candidat1 = self.creer_candidat()
        candidat2 = self.creer_candidat()

        response = self.lancer_verification()
        jeton = response.context["jeton_verification"]

        for candidat in (candidat1, candidat2):
            url = reverse(
                "detail_patient",
                kwargs={"id_patient": candidat.id_patient},
            )
            response = self.client.get(
                f"{url}?{urlencode({'verification_doublon': jeton})}"
            )
            self.assertEqual(response.status_code, 200)

        response = self.client.get(reverse("creer_patient"))

        self.assertTrue(response.context["confirmation_autorisee"])

        response = self.client.post(
            reverse("creer_patient"),
            {"confirmer_creation": "1"},
        )

        self.assertEqual(response.status_code, 302)
        self.assertEqual(Patient.objects.count(), 3)

    def test_nouveau_candidat_reinitialise_la_verification(self):
        self.creer_candidat()

        response = self.lancer_verification()
        ancien_jeton = response.context["jeton_verification"]

        candidat2 = self.creer_candidat()

        response = self.client.post(
            reverse("creer_patient"),
            {"confirmer_creation": "1"},
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.context["doublons"]), 2)
        self.assertFalse(response.context["confirmation_autorisee"])
        self.assertNotEqual(
            response.context["jeton_verification"],
            ancien_jeton,
        )
        self.assertEqual(Patient.objects.count(), 2)

    def test_aucun_dossier_n_est_cree_avant_confirmation(self):
        self.creer_candidat()

        response = self.lancer_verification()

        self.assertEqual(response.status_code, 200)
        self.assertEqual(Patient.objects.count(), 1)

    def test_suppression_du_candidat_annule_la_verification(self):
        candidat = self.creer_candidat()
        self.lancer_verification()

        candidat.delete()

        response = self.client.post(
            reverse("creer_patient"),
            {"confirmer_creation": "1"},
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.context["doublons"], [])
        self.assertNotIn("patient_doublons_en_attente", self.client.session)
        self.assertEqual(Patient.objects.count(), 0)

    def test_confirmation_sans_session_est_refusee(self):
        response = self.client.post(
            reverse("creer_patient"),
            {"confirmer_creation": "1"},
        )

        self.assertEqual(response.status_code, 302)
        self.assertRedirects(response, reverse("creer_patient"))
        self.assertEqual(Patient.objects.count(), 0)
        self.assertNotIn("patient_doublons_en_attente", self.client.session)

    def test_jeton_invalide_ne_valide_pas_la_consultation(self):
        candidat = self.creer_candidat()
        response = self.lancer_verification()

        url = reverse(
            "detail_patient",
            kwargs={"id_patient": candidat.id_patient},
        )

        self.client.get(
            f"{url}?verification_doublon=faux-jeton"
        )

        response = self.client.get(reverse("creer_patient"))

        self.assertFalse(response.context["confirmation_autorisee"])
        self.assertEqual(
            self.client.session["patient_doublons_en_attente"]["consultes"],
            [],
        )
        self.assertEqual(Patient.objects.count(), 1)
from django.db.models.deletion import ProtectedError
from .models import Visite

class PatientVisitTests(TestCase):
    def setUp(self):
        self.agent = User.objects.create_user(
            username="agent_visites",
            password="TestPass123!",
            role=User.Role.ACCUEIL,
        )
        self.patient = Patient.objects.create(
            nom="Diallo",
            prenom="Aminata",
            date_naissance=date(1998, 5, 12),
            sexe="F",
            telephone="76123456",
        )
        self.url = reverse(
            "enregistrer_visite",
            kwargs={"id_patient": self.patient.id_patient},
        )
        self.client.force_login(self.agent)

    def donnees_visite(self, **modifications):
        donnees = {
            "service": "CURATIVE",
            "assurance": "Aucune",
            "motif_urgence": "",
        }
        donnees.update(modifications)
        return donnees

    def test_visite_normale_enregistree_avec_patient_et_agent(self):
        response = self.client.post(
            self.url,
            self.donnees_visite(),
        )

        self.assertRedirects(
            response,
            reverse(
                "detail_patient",
                kwargs={"id_patient": self.patient.id_patient},
            ),
        )
        visite = Visite.objects.get()

        self.assertEqual(visite.patient, self.patient)
        self.assertEqual(visite.agent_reception, self.agent)
        self.assertEqual(visite.service, "CURATIVE")
        self.assertFalse(visite.urgence)

    def test_visite_urgente_avec_motif_enregistree(self):
        response = self.client.post(
            self.url,
            self.donnees_visite(
                urgence="on",
                motif_urgence="Douleurs abdominales intenses",
            ),
        )

        self.assertEqual(response.status_code, 302)
        visite = Visite.objects.get()
        self.assertTrue(visite.urgence)
        self.assertEqual(
            visite.motif_urgence,
            "Douleurs abdominales intenses",
        )

    def test_visite_urgente_sans_motif_refusee(self):
        response = self.client.post(
            self.url,
            self.donnees_visite(urgence="on"),
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(Visite.objects.count(), 0)
        self.assertIn(
            "motif_urgence",
            response.context["form"].errors,
        )
        self.assertContains(
            response,
            "Le motif est obligatoire pour une visite en urgence.",
        )

    def test_visite_sans_service_refusee(self):
        donnees = self.donnees_visite()
        donnees.pop("service")

        response = self.client.post(self.url, donnees)

        self.assertEqual(response.status_code, 200)
        self.assertEqual(Visite.objects.count(), 0)
        self.assertIn("service", response.context["form"].errors)

    def test_soignant_ne_peut_pas_enregistrer_une_visite(self):
        soignant = User.objects.create_user(
            username="soignant_visites",
            password="TestPass123!",
            role=User.Role.SOIGNANT,
        )
        self.client.force_login(soignant)

        response = self.client.post(
            self.url,
            self.donnees_visite(),
        )

        self.assertEqual(response.status_code, 403)
        self.assertEqual(Visite.objects.count(), 0)

    def test_patient_avec_visite_ne_peut_pas_etre_supprime(self):
        Visite.objects.create(
            patient=self.patient,
            agent_reception=self.agent,
            service="CURATIVE",
        )

        with self.assertRaises(ProtectedError):
            self.patient.delete()

        self.assertTrue(Patient.objects.filter(
            id_patient=self.patient.id_patient
        ).exists())

class PatientDetailInterfaceTests(TestCase):
    def setUp(self):
        self.patient = Patient.objects.create(
            nom="Diallo",
            prenom="Aminata",
            date_naissance=date(1998, 5, 12),
            sexe="F",
            telephone="76123456",
        )
        self.url = reverse(
            "detail_patient",
            kwargs={"id_patient": self.patient.id_patient},
        )

    def connecter(self, role):
        user = User.objects.create_user(
            username=role.lower(),
            password="TestPass123!",
            role=role,
        )
        self.client.force_login(user)

    def test_qr_code_est_genere_et_affiche(self):
        import base64
        from io import BytesIO
        from PIL import Image

        self.connecter(User.Role.ACCUEIL)
        response = self.client.get(self.url)

        self.assertEqual(response.status_code, 200)
        qr_data = response.context["qr_code_data"]
        self.assertTrue(qr_data.startswith("data:image/png;base64,"))

        image_bytes = base64.b64decode(qr_data.split(",", 1)[1])
        image = Image.open(BytesIO(image_bytes))
        self.assertEqual(image.format, "PNG")
        self.assertContains(response, 'alt="QR code du dossier patient"')

    def test_agent_accueil_voit_bouton_enregistrement_visite(self):
        self.connecter(User.Role.ACCUEIL)

        response = self.client.get(self.url)

        self.assertContains(response, "Enregistrer une visite")

    def test_soignant_ne_voit_pas_bouton_enregistrement_visite(self):
        self.connecter(User.Role.SOIGNANT)

        response = self.client.get(self.url)

        self.assertEqual(response.status_code, 200)
        self.assertNotContains(response, "Enregistrer une visite")

class PatientSearchInterfaceTests(TestCase):
    def setUp(self):
        self.accueil = User.objects.create_user(
            username="accueil_recherche",
            password="TestPassword123!",
            role=User.Role.ACCUEIL,
        )
        self.soignant = User.objects.create_user(
            username="soignant_recherche",
            password="TestPassword123!",
            role=User.Role.SOIGNANT,
        )
        self.patient = Patient.objects.create(
            nom="Traore",
            prenom="Aminata",
            date_naissance=date(1998, 5, 12),
            sexe="F",
            telephone="76000001",
        )

    def test_recherche_vide_ne_liste_aucun_patient(self):
        self.client.force_login(self.soignant)
        response = self.client.get(reverse("rechercher_patients"))

        self.assertEqual(response.status_code, 200)
        self.assertNotContains(response, self.patient.numero_dossier)
        self.assertContains(response, "Saisissez un nom")

    def test_bouton_creation_visible_pour_accueil(self):
        self.client.force_login(self.accueil)
        response = self.client.get(reverse("rechercher_patients"))

        self.assertContains(response, "Nouveau patient")

    def test_bouton_creation_absent_pour_soignant(self):
        self.client.force_login(self.soignant)
        response = self.client.get(reverse("rechercher_patients"))

        self.assertNotContains(response, "Nouveau patient")
