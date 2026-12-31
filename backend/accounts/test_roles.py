from django.test import Client, TestCase
from django.urls import reverse

from .models import User


class RolesTests(TestCase):
    def setUp(self):
        self.chef = User.objects.create_user("chef", role=User.Role.MEDECIN_CHEF)
        self.agent = User.objects.create_user("agent", role=User.Role.ACCUEIL)
        self.client.force_login(self.chef)
        self.url = reverse("change_role", args=[self.agent.pk])

    def test_matrix(self):
        for role in User.Role:
            with self.subTest(role=role):
                actor = User.objects.create_user(role, role=role)
                self.client.force_login(actor)
                allowed = role == User.Role.MEDECIN_CHEF
                for name in ("personnel", "create_account", "medical_demo"):
                    response = self.client.get(reverse(name))
                    if allowed:
                        self.assertEqual(response.status_code, 200)
                    else:
                        self.assertContains(response, "Accès refusé", status_code=403)
                if not allowed:
                    self.assertEqual(self.client.post(reverse("create_account")).status_code, 403)
                    self.assertEqual(self.client.post(self.url, {
                        "role": "MEDECIN_CHEF", "previous": "ACCUEIL",
                    }).status_code, 403)
        self.agent.refresh_from_db()
        self.assertEqual(self.agent.role, "ACCUEIL")

    def test_existing_session_follows_role(self):
        session = Client()
        session.force_login(self.agent)
        for role in reversed(User.Role.values):
            response = self.client.post(self.url, {
                "role": role, "previous": self.agent.role, "is_superuser": "1",
            })
            self.assertRedirects(response, reverse("personnel"))
            self.agent.refresh_from_db()
            self.assertEqual(self.agent.role, role)
            self.assertFalse(self.agent.is_superuser)
            self.assertEqual(session.get(reverse("personnel")).status_code,
                             200 if role == "MEDECIN_CHEF" else 403)

    def test_protected_accounts(self):
        staff = User.objects.create_user("staff", role="ACCUEIL", is_staff=True)
        admin = User.objects.create_user("admin", role="ACCUEIL", is_superuser=True)
        for user in (self.chef, staff, admin):
            response = self.client.post(reverse("change_role", args=[user.pk]), {
                "role": "CAISSIER", "previous": user.role,
            })
            self.assertEqual(response.status_code, 403)

    def test_invalid_stale_or_missing_authorization(self):
        self.assertEqual(self.client.get(self.url).status_code, 405)
        for role, previous in (("ADMIN", "ACCUEIL"), ("CAISSIER", "SOIGNANT")):
            self.client.post(self.url, {"role": role, "previous": previous})
            self.agent.refresh_from_db()
            self.assertEqual(self.agent.role, "ACCUEIL")
        csrf = Client(enforce_csrf_checks=True)
        csrf.force_login(self.chef)
        self.assertEqual(csrf.post(self.url).status_code, 403)
        self.client.post(reverse("logout"))
        self.assertEqual(self.client.post(self.url).status_code, 302)
        self.assertEqual(self.client.get(reverse("personnel")).status_code, 302)
