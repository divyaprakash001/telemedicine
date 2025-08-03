from rest_framework.test import APITestCase
from rest_framework import status
from django.contrib.auth import get_user_model

User = get_user_model()

class UserTests(APITestCase):

    def test_user_registration(self):
        """Test user registration API"""
        data = {"username": "newuser", "email": "test@example.com", "password": "pass123", "role": "patient"}
        response = self.client.post("/api/users/", data)

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data["username"], "newuser")

    def test_user_login(self):
        """Test login API with JWT"""
        User.objects.create_user(username="loginuser", password="pass123", role="doctor")
        response = self.client.post("/api/token/", {"username": "loginuser", "password": "pass123"})

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn("access", response.data)
        self.assertIn("refresh", response.data)
