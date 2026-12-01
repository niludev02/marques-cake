from django.test import TestCase
from django.urls import reverse
from django.contrib.auth import get_user_model


class DashboardAuthenticationTests(TestCase):
    def setUp(self):
        get_user_model().objects.create_user(
            username='admin',
            password='cake-pass-123',
        )

    def test_dashboard_redirects_anonymous_users_to_login(self):
        response = self.client.get(reverse('dashboard:index'))

        self.assertRedirects(
            response,
            f"{reverse('usuarios:login')}?next={reverse('dashboard:index')}",
        )

    def test_login_grants_access_to_dashboard(self):
        self.client.post(
            reverse('usuarios:login'),
            {'username': 'admin', 'password': 'cake-pass-123'},
        )

        response = self.client.get(reverse('dashboard:index'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'admin')

    def test_login_page_has_credentials_form(self):
        response = self.client.get(reverse('usuarios:login'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'id_username')
        self.assertContains(response, 'id_password')
