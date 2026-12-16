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
class M1AccountCreationTests(TestCase):
    def setUp(self):
        self.admin = User.objects.create_superuser(
            username="administrateur",
            password="AdminPass123!",
            role=User.Role.MEDECIN_CHEF
        )
    def test_admin_can_create_personnel_account(self):
        self.client.force_login(self.admin)
        response = self.client.post(reverse("create_account"), {
            "first_name": "Aminata",
            "last_name": "Diallo",
            "username": "aminata",
            "role": User.Role.ACCUEIL,
            "password1": "PersonnelPass123!",
            "password2": "PersonnelPass123!",
        })
        self.assertEqual(response.status_code, 302)
        user = User.objects.get(username="aminata")
        self.assertEqual(user.first_name, "Aminata")
        self.assertEqual(user.role, User.Role.ACCUEIL)
        self.assertTrue(user.check_password("PersonnelPass123!"))
    def test_duplicate_username_is_rejected(self):
        self.client.force_login(self.admin)
        response = self.client.post(reverse("create_account"), {
            "first_name": "Autre",
            "last_name": "Personne",
            "username": "administrateur",
            "role": User.Role.CAISSIER,
            "password1": "PersonnelPass123!",
            "password2": "PersonnelPass123!",
        })
        self.assertEqual(response.status_code, 200)
        self.assertEqual(User.objects.filter(username="administrateur").count(), 1)
    def test_non_admin_cannot_create_personnel_account(self):
        user = User.objects.create_user(
            username="agent",
            password="AgentPass123!",
            role=User.Role.ACCUEIL
        )
        self.client.force_login(user)
        response = self.client.get(reverse("create_account"))
        self.assertEqual(response.status_code, 403)
class M1RoleAuthorizationTests(TestCase):
    def setUp(self):
        self.admin = User.objects.create_superuser(
            username="admin_roles",
            password="AdminPass123!",
            role=User.Role.MEDECIN_CHEF
        )
        self.doctor = User.objects.create_user(
            username="medecin_roles",
            password="DoctorPass123!",
            role=User.Role.MEDECIN_CHEF
        )
        self.cashier = User.objects.create_user(
            username="caissier_roles",
            password="CashierPass123!",
            role=User.Role.CAISSIER
        )
        self.reception = User.objects.create_user(
            username="accueil_roles",
            password="AccueilPass123!",
            role=User.Role.ACCUEIL
        )
    def test_doctor_can_open_medical_page(self):
        self.client.force_login(self.doctor)
        response = self.client.get(reverse("medical_demo"))
        self.assertEqual(response.status_code, 200)
    def test_cashier_cannot_open_medical_page(self):
        self.client.force_login(self.cashier)
        response = self.client.get(reverse("medical_demo"))
        self.assertEqual(response.status_code, 403)
    def test_reception_cannot_open_medical_page(self):
        self.client.force_login(self.reception)
        response = self.client.get(reverse("medical_demo"))
        self.assertEqual(response.status_code, 403)
    def test_admin_can_access_role_editing_form(self):
        self.client.force_login(self.admin)
        url = reverse(
            "admin:accounts_user_change",
            args=[self.reception.pk]
        )
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Rôle")
