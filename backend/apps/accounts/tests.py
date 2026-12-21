"""
Automated tests for Marina Stores authentication,
registration, and password management.
"""

from django.contrib.auth import get_user_model
from django.urls import reverse

from rest_framework import status
from rest_framework.test import APITestCase


User = get_user_model()


class AuthenticationTests(APITestCase):
    """
    Tests for JWT authentication, registration,
    and password management.
    """

    def setUp(self):
        self.password = "TestPassword123!"

        self.user = User.objects.create_user(
            username="testemployee",
            email="testemployee@example.com",
            password=self.password,
        )

        self.login_url = reverse("accounts:token_obtain_pair")
        self.refresh_url = reverse("accounts:token_refresh")
        self.profile_url = reverse("accounts:current_user")
        self.register_url = reverse("accounts:register")
        self.change_password_url = reverse(
            "accounts:change_password"
        )

    # --------------------------------------------------
    # LOGIN TESTS
    # --------------------------------------------------

    def test_successful_login(self):
        response = self.client.post(
            self.login_url,
            {
                "username": "testemployee",
                "password": self.password,
            },
            format="json",
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK,
        )
        self.assertIn("access", response.data)
        self.assertIn("refresh", response.data)

    def test_login_with_invalid_credentials(self):
        response = self.client.post(
            self.login_url,
            {
                "username": "testemployee",
                "password": "WrongPassword123!",
            },
            format="json",
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_401_UNAUTHORIZED,
        )

    # --------------------------------------------------
    # TOKEN REFRESH TESTS
    # --------------------------------------------------

    def test_successful_token_refresh(self):
        login_response = self.client.post(
            self.login_url,
            {
                "username": "testemployee",
                "password": self.password,
            },
            format="json",
        )

        refresh_token = login_response.data["refresh"]

        response = self.client.post(
            self.refresh_url,
            {"refresh": refresh_token},
            format="json",
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK,
        )
        self.assertIn("access", response.data)

    # --------------------------------------------------
    # USER PROFILE TESTS
    # --------------------------------------------------

    def test_profile_requires_authentication(self):
        response = self.client.get(self.profile_url)

        self.assertEqual(
            response.status_code,
            status.HTTP_401_UNAUTHORIZED,
        )

    def test_authenticated_user_can_access_profile(self):
        login_response = self.client.post(
            self.login_url,
            {
                "username": "testemployee",
                "password": self.password,
            },
            format="json",
        )

        access_token = login_response.data["access"]

        self.client.credentials(
            HTTP_AUTHORIZATION=f"Bearer {access_token}"
        )

        response = self.client.get(self.profile_url)

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK,
        )
        self.assertEqual(
            response.data["username"],
            "testemployee",
        )
        self.assertTrue(
            response.data["is_authenticated"]
        )

    # --------------------------------------------------
    # REGISTRATION TESTS
    # --------------------------------------------------

    def test_anonymous_user_cannot_register(self):
        response = self.client.post(
            self.register_url,
            {},
            format="json",
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_401_UNAUTHORIZED,
        )

    def test_employee_cannot_register(self):
        self.client.force_authenticate(user=self.user)

        response = self.client.post(
            self.register_url,
            {},
            format="json",
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_403_FORBIDDEN,
        )

    def test_superuser_can_register_account(self):
        admin = User.objects.create_superuser(
            username="testadmin",
            email="testadmin@example.com",
            password="AdminPassword123!",
        )

        self.client.force_authenticate(user=admin)

        response = self.client.post(
            self.register_url,
            {
                "username": "newemployee",
                "email": "newemployee@example.com",
                "first_name": "New",
                "last_name": "Employee",
                "password": "StrongPassword123!",
            },
            format="json",
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_201_CREATED,
        )

        new_user = User.objects.get(
            username="newemployee"
        )

        self.assertTrue(
            new_user.check_password(
                "StrongPassword123!"
            )
        )
        self.assertFalse(new_user.is_staff)
        self.assertFalse(new_user.is_superuser)

    def test_registration_rejects_weak_password(self):
        admin = User.objects.create_superuser(
            username="testadmin",
            email="testadmin@example.com",
            password="AdminPassword123!",
        )

        self.client.force_authenticate(user=admin)

        response = self.client.post(
            self.register_url,
            {
                "username": "weakuser",
                "email": "weakuser@example.com",
                "first_name": "Weak",
                "last_name": "User",
                "password": "weak",
            },
            format="json",
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_400_BAD_REQUEST,
        )

        self.assertFalse(
            User.objects.filter(
                username="weakuser"
            ).exists()
        )

    # --------------------------------------------------
    # PASSWORD CHANGE TESTS
    # --------------------------------------------------

    def test_successful_password_change(self):
        self.client.force_authenticate(user=self.user)

        response = self.client.post(
            self.change_password_url,
            {
                "current_password": self.password,
                "new_password": "NewStrongPassword123!",
                "confirm_password": "NewStrongPassword123!",
            },
            format="json",
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK,
        )

        self.user.refresh_from_db()

        self.assertTrue(
            self.user.check_password(
                "NewStrongPassword123!"
            )
        )

    def test_password_change_rejects_wrong_current_password(self):
        self.client.force_authenticate(user=self.user)

        response = self.client.post(
            self.change_password_url,
            {
                "current_password": "WrongPassword123!",
                "new_password": "NewStrongPassword123!",
                "confirm_password": "NewStrongPassword123!",
            },
            format="json",
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_400_BAD_REQUEST,
        )

    def test_password_change_rejects_mismatched_passwords(self):
        self.client.force_authenticate(user=self.user)

        response = self.client.post(
            self.change_password_url,
            {
                "current_password": self.password,
                "new_password": "NewStrongPassword123!",
                "confirm_password": "DifferentPassword123!",
            },
            format="json",
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_400_BAD_REQUEST,
        )

    def test_password_change_rejects_weak_password(self):
        self.client.force_authenticate(user=self.user)

        response = self.client.post(
            self.change_password_url,
            {
                "current_password": self.password,
                "new_password": "weak",
                "confirm_password": "weak",
            },
            format="json",
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_400_BAD_REQUEST,
        )

    def test_anonymous_user_cannot_change_password(self):
        response = self.client.post(
            self.change_password_url,
            {
                "current_password": self.password,
                "new_password": "NewStrongPassword123!",
                "confirm_password": "NewStrongPassword123!",
            },
            format="json",
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_401_UNAUTHORIZED,
        )
