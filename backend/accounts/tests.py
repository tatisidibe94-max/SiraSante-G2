from django.test import TestCase
from django.urls import reverse
from django.contrib.auth import get_user_model
User = get_user_model()
class M1AuthenticationTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username="accueil",
            password="TestPass123!",
            role=User.Role.ACCUEIL
        )
    def test_password_is_hashed(self):
        self.assertNotEqual(self.user.password, "TestPass123!")
        self.assertTrue(self.user.check_password("TestPass123!"))
    def test_login_with_correct_credentials(self):
        response = self.client.post(reverse("login"), {
            "username": "accueil",
            "password": "TestPass123!"
        })
        self.assertEqual(response.status_code, 302)
    def test_wrong_password_shows_generic_message(self):
        response = self.client.post(reverse("login"), {
            "username": "accueil",
            "password": "wrong-password"
        })
        self.assertContains(
            response,
            "Identifiant ou mot de passe incorrect."
        )
    def test_inactive_user_cannot_login(self):
        self.user.is_active = False
        self.user.save()
        response = self.client.post(reverse("login"), {
            "username": "accueil",
            "password": "TestPass123!"
        })
        self.assertNotEqual(response.status_code, 302)
