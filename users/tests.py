from django.contrib.auth import get_user_model
from rest_framework import status
from rest_framework.test import APITestCase

from companies.models import Company


class AuthViewsTests(APITestCase):
    def setUp(self):
        self.company = Company.objects.create(name="Empresa 1", document="123")
        self.user = get_user_model().objects.create_user(
            username="admin",
            password="secret123",
            company=self.company,
            role="ADMIN",
        )

    def test_login_returns_user_data(self):
        response = self.client.post(
            "/api/auth/login/",
            {"username": "admin", "password": "secret123"},
            format="json",
            secure=True,
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["user"]["username"], "admin")

    def test_me_returns_authenticated_user(self):
        self.client.force_authenticate(user=self.user)

        response = self.client.get("/api/auth/me/", secure=True)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["username"], "admin")

    def test_token_login_returns_token_and_user(self):
        response = self.client.post(
            "/api/auth/token/",
            {"username": "admin", "password": "secret123"},
            format="json",
            secure=True,
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn("token", response.data)
        self.assertEqual(response.data["user"]["username"], "admin")
