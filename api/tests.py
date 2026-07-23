from django.contrib.auth import get_user_model
from django.test import TestCase


class StudentAuthModelTest(TestCase):
    def test_google_style_user_model_has_required_fields(self):
        user_model = get_user_model()

        self.assertTrue(hasattr(user_model, 'email'))
        self.assertTrue(hasattr(user_model, 'google_id'))
        self.assertTrue(hasattr(user_model, 'avatar_url'))
        self.assertTrue(hasattr(user_model, 'provider'))
