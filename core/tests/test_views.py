from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.auth.models import User
from core.models import RoomType, Room

class ViewTests(TestCase):
    """Тесты для проверки HTTP-ответов, прав доступа и редиректов."""
    
    def setUp(self):
        self.client = Client()
        self.room_type = RoomType.objects.create(name='Standard', base_price=5000, capacity=2)
        self.room = Room.objects.create(number='101', room_type=self.room_type, floor=1)
        self.user = User.objects.create_user(username='guest', password='password123')

    def test_home_page_accessible_to_guest(self):
        """Гость (аноним) может открыть главную страницу (200 OK)."""
        response = self.client.get(reverse('room_list'))
        self.assertEqual(response.status_code, 200)

    def test_room_detail_accessible(self):
        """Детальная страница номера открывается (200 OK)."""
        response = self.client.get(reverse('room_detail', args=[self.room.pk]))
        self.assertEqual(response.status_code, 200)

    def test_booking_redirects_anonymous(self):
        """Гость не может забронировать номер — его перекидывает на логин (302)."""
        response = self.client.post(reverse('book_room', args=[self.room.pk]), {})
        self.assertEqual(response.status_code, 302)
        self.assertIn('/login/', response.url)

    def test_logged_in_user_can_book(self):
        """Авторизованный пользователь успешно бронирует номер."""
        self.client.login(username='guest', password='password123')
        response = self.client.post(reverse('book_room', args=[self.room.pk]), {
            'check_in': '2024-06-01', 'check_out': '2024-06-05'
        })
        # После успешной брони должен быть редирект на главную
        self.assertEqual(response.status_code, 302)
        self.assertRedirects(response, reverse('room_list'))
        
        # Проверяем, что бронь создалась в БД
        from core.models import Booking
        self.assertEqual(Booking.objects.count(), 1)

    def test_search_functionality(self):
        """Проверяем работу поиска."""
        response = self.client.get(reverse('room_list'), {'q': '101'})
        self.assertContains(response, '101')
        
        response = self.client.get(reverse('room_list'), {'q': 'Люкс'})
        self.assertNotContains(response, '101') # Номер 101 не должен найтись по слову Люкс