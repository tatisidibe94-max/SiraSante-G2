from django.contrib.auth import get_user_model
from django.test import TestCase

from .models import ConnexionUtilisateur

User = get_user_model()


class ConnexionUtilisateurTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username="employe_test",
            password="TestPass123!",
            role=User.Role.MEDECIN_CHEF,
        )

    def test_login_creates_connection_record(self):
        authenticated = self.client.login(
            username="employe_test",
            password="TestPass123!",
        )

        self.assertTrue(authenticated)
        self.assertEqual(ConnexionUtilisateur.objects.count(), 1)

        connexion = ConnexionUtilisateur.objects.get(
            utilisateur=self.user
        )
        self.assertIsNotNone(connexion.date_connexion)
        self.assertIsNone(connexion.date_deconnexion)
        self.assertTrue(connexion.session_key)

    def test_logout_records_disconnection(self):
        self.client.login(
            username="employe_test",
            password="TestPass123!",
        )

        connexion = ConnexionUtilisateur.objects.get(
            utilisateur=self.user
        )

        self.client.logout()
        connexion.refresh_from_db()

        self.assertIsNotNone(connexion.date_deconnexion)
        self.assertGreaterEqual(
            connexion.date_deconnexion,
            connexion.date_connexion,
        )
