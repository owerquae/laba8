from django.test import TestCase
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from core.models import RoomType, Room, Booking, Review
from datetime import date

class ModelTests(TestCase):
    """Тесты для проверки моделей и их связей."""
    
    def setUp(self):
        # Создаем тестовые данные перед каждым тестом
        self.user = User.objects.create_user(username='testuser', password='password123')
        self.room_type = RoomType.objects.create(name='Standard', base_price=5000, capacity=2)
        self.room = Room.objects.create(number='101', room_type=self.room_type, floor=1)

    def test_model_creation(self):
        """Проверяем, что все модели корректно создаются и сохраняются в БД."""
        self.assertEqual(RoomType.objects.count(), 1)
        self.assertEqual(Room.objects.count(), 1)
        
        booking = Booking.objects.create(
            user=self.user, room=self.room, 
            check_in=date(2024, 1, 1), check_out=date(2024, 1, 5), total_price=20000
        )
        self.assertEqual(Booking.objects.count(), 1)
        
        review = Review.objects.create(user=self.user, room=self.room, text="Отличный номер!")
        self.assertEqual(Review.objects.count(), 1)
        # Проверяем ManyToMany связь (лайки)
        review.likes.add(self.user)
        self.assertEqual(review.likes.count(), 1)

    def test_foreign_keys(self):
        """Проверяем корректность связей ForeignKey."""
        # Номер привязан к категории
        self.assertEqual(self.room.room_type, self.room_type)
        # У категории есть обратная связь на номера
        self.assertEqual(self.room_type.rooms.count(), 1)

    def test_timestamps(self):
        """Проверяем, что created_at и updated_at заполняются автоматически."""
        self.assertIsNotNone(self.room.created_at)
        self.assertIsNotNone(self.room.updated_at)

    def test_uniqueness(self):
        """Проверяем валидацию уникальности (нельзя создать два номера с одним номером)."""
        with self.assertRaises(Exception): # В Django при save() без full_clean() вылетит IntegrityError
            Room.objects.create(number='101', room_type=self.room_type, floor=2)