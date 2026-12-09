from django.test import TestCase
from django.contrib.auth.models import User
from core.forms import RegisterForm, BookingForm, ReviewForm

class FormTests(TestCase):
    """Тесты для проверки валидности форм."""
    
    def test_register_form_valid(self):
        """Корректные данные для регистрации."""
        form_data = {
            'username': 'newuser', 'email': 'test@test.com',
            'password1': 'ComplexPass123!', 'password2': 'ComplexPass123!'
        }
        form = RegisterForm(data=form_data)
        self.assertTrue(form.is_valid())
        user = form.save()
        self.assertEqual(user.username, 'newuser')

    def test_register_form_invalid(self):
        """Некорректные данные (пароли не совпадают)."""
        form_data = {
            'username': 'newuser', 'email': 'test@test.com',
            'password1': 'ComplexPass123!', 'password2': 'DifferentPass!'
        }
        form = RegisterForm(data=form_data)
        self.assertFalse(form.is_valid())
        self.assertIn('password2', form.errors) # Ошибка должна быть у поля password2

    def test_booking_form_valid(self):
        """Валидная форма бронирования (даты в формате YYYY-MM-DD)."""
        form = BookingForm(data={'check_in': '2024-05-01', 'check_out': '2024-05-05'})
        self.assertTrue(form.is_valid())

    def test_review_form_valid(self):
        """Валидная форма отзыва."""
        form = ReviewForm(data={'text': 'Хороший номер'})
        self.assertTrue(form.is_valid())