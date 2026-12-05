from django.test import TestCase
from django.urls import reverse
from django.contrib.auth import get_user_model

User = get_user_model()


class M1AuthenticationTests(TestCase):
    def setUp(self):
        self.doctor = User.objects.create_user(
            username="medecin", password="TestPass123!",
            role=User.Role.MEDECIN_CHEF
        )
        self.cashier = User.objects.create_user(
            username="caissier", password="TestPass123!",
            role=User.Role.CAISSIER
        )
        self.reception = User.objects.create_user(
            username="accueil", password="TestPass123!",
            role=User.Role.ACCUEIL
        )

    def test_password_is_hashed(self):
        self.assertNotEqual(self.doctor.password, "TestPass123!")
        self.assertTrue(self.doctor.check_password("TestPass123!"))

    def test_login_with_correct_credentials(self):
        response = self.client.post(reverse("login"), {
            "username": "medecin", "password": "TestPass123!"
        })
        self.assertEqual(response.status_code, 302)

    def test_wrong_password_shows_generic_message(self):
        response = self.client.post(reverse("login"), {
            "username": "medecin", "password": "wrong-password"
        })
        self.assertContains(response, "Identifiant ou mot de passe incorrect.")

    def test_cashier_cannot_open_medical_page(self):
        self.client.force_login(self.cashier)
        response = self.client.get(reverse("medical_demo"))
        self.assertEqual(response.status_code, 403)

    def test_reception_cannot_open_medical_page(self):
        self.client.force_login(self.reception)
        response = self.client.get(reverse("medical_demo"))
        self.assertEqual(response.status_code, 403)

    def test_doctor_can_open_medical_page(self):
        self.client.force_login(self.doctor)
        response = self.client.get(reverse("medical_demo"))
        self.assertEqual(response.status_code, 200)

    def test_inactive_user_cannot_login(self):
        self.doctor.is_active = False
        self.doctor.save()
        response = self.client.post(reverse("login"), {
            "username": "medecin", "password": "TestPass123!"
        })
        self.assertNotEqual(response.status_code, 302)
