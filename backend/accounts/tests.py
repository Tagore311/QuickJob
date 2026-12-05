from django.test import TestCase
from django.urls import reverse
from django.contrib.auth.models import User


class AccountPageTests(TestCase):
    def test_register_page_loads(self):
        response = self.client.get(reverse('register'))
        self.assertEqual(response.status_code, 200)

    def test_login_page_loads(self):
        response = self.client.get(reverse('login'))
        self.assertEqual(response.status_code, 200)

    def test_profile_requires_login(self):
        response = self.client.get(reverse('profile'))
        self.assertEqual(response.status_code, 302)

    def test_register_creates_user(self):
        response = self.client.post(reverse('register'), {
            'username': 'quickjobuser', 'first_name': 'Quick', 'last_name': 'User',
            'email': 'quick@example.com', 'password1': 'StrongPass123!',
            'password2': 'StrongPass123!',
        })
        self.assertTrue(User.objects.filter(username='quickjobuser').exists())
        self.assertEqual(response.status_code, 302)
