from secrets import token_urlsafe

from django.test import TestCase
from django.urls import reverse

from .models import User


class PersonnelTests(TestCase):
    def setUp(self):
        self.chef = User.objects.create_user("chef", role=User.Role.MEDECIN_CHEF)
        self.client.force_login(self.chef)

    def test_required_fields(self):
        response = self.client.post(reverse("create_account"), {})
        self.assertEqual(set(response.context["form"].errors), {
            "first_name", "last_name", "username", "role", "password1", "password2",
        })

    def test_create_each_role_without_technical_rights(self):
        for role in User.Role:
            with self.subTest(role=role):
                password = token_urlsafe()
                response = self.client.post(reverse("create_account"), {
                    "first_name": "Agent", "last_name": "Exemple", "username": role,
                    "role": role, "password1": password, "password2": password,
                    "is_staff": "on", "is_superuser": "on",
                })
                self.assertRedirects(response, reverse("create_account"))
                agent = User.objects.get(username=role)
                self.assertEqual(agent.role, role)
                self.assertFalse(agent.is_staff or agent.is_superuser)
                self.assertTrue(agent.check_password(password))
