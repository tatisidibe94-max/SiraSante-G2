from secrets import token_urlsafe

from django.test import TestCase
from django.urls import reverse

from .models import User


class LoginTests(TestCase):
    def test_empty_fields(self):
        response = self.client.post(reverse("login"), {})
        self.assertEqual(set(response.context["form"].errors), {"username", "password"})

    def test_sessions_by_role(self):
        self.assertEqual(len(User.Role), 6)
        for role in User.Role:
            with self.subTest(role=role):
                password = token_urlsafe()
                user = User.objects.create_user(role, password=password, role=role)
                response = self.client.post(reverse("login"), {
                    "username": role, "password": password,
                }, follow=True)
                self.assertRedirects(response, reverse("home"))
                self.assertContains(response, user.planned_section or "Zone médicale")
                self.assertIn("no-store", response["Cache-Control"])
                self.assertEqual(self.client.get(reverse("logout")).status_code, 200)
                self.assertRedirects(self.client.post(reverse("logout")), reverse("login"))
                for name in ("home", "medical_demo", "create_account"):
                    self.assertRedirects(self.client.get(reverse(name)),
                                         reverse("login") + "?next=" + reverse(name))
