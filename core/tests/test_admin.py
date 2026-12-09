from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.auth.models import User
from django.core.files.uploadedfile import SimpleUploadedFile
from core.models import RoomType, Room
import io
import openpyxl

class AdminTests(TestCase):
    """Тесты для административной панели и безопасности."""
    
    def setUp(self):
        self.client = Client()
        self.admin = User.objects.create_superuser(username='admin', password='password123')
        self.user = User.objects.create_user(username='user', password='password123')
        self.room_type = RoomType.objects.create(name='Standard', base_price=5000, capacity=2)
        self.room = Room.objects.create(number='101', room_type=self.room_type, floor=1)

    def test_xlsx_report_download(self):
        """Админ может скачать XLSX-отчет."""
        self.client.login(username='admin', password='password123')
        response = self.client.post(reverse('admin:report_view'), {
            'table_Room': 'on',
            'field_Room_id': 'on',
            'field_Room_number': 'on',
        })
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response['Content-Type'], 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
        
        # Проверяем содержимое файла (открываем через openpyxl)
        wb = openpyxl.load_workbook(io.BytesIO(response.content))
        sheet = wb['Room']
        self.assertEqual(sheet.cell(row=1, column=1).value, 'id') # Заголовок
        self.assertEqual(sheet.cell(row=2, column=2).value, '101') # Данные номера

    def test_xlsx_report_denied_for_regular_user(self):
        """Обычный пользователь не может скачать отчет (редирект на логин админки)."""
        self.client.login(username='user', password='password123')
        response = self.client.get(reverse('admin:report_view'))
        self.assertEqual(response.status_code, 302)

    def test_password_is_hashed(self):
        """Проверяем, что пароль в БД хранится в виде хэша, а не в открытом виде."""
        self.assertNotEqual(self.user.password, 'password123')
        self.assertTrue(self.user.password.startswith('pbkdf2_sha256$'))