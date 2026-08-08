from django.test import TestCase, Client
from django.urls import reverse
from .models import Employee

class EmployeeCRUDTestCase(TestCase):
    def setUp(self):
        self.client = Client()
        self.employee = Employee.objects.create(
            employee_name="Test User",
            department="QA",
            designation="Tester",
            email="test@example.com",
            phone_number="9876543210",
            salary=35000.00,
            date_of_joining="2024-01-01"
        )

    def test_home_view(self):
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'employees/home.html')

    def test_employee_list_view(self):
        response = self.client.get(reverse('employee_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Test User")
        self.assertTemplateUsed(response, 'employees/employee_list.html')

    def test_employee_create_view(self):
        response = self.client.post(reverse('employee_create'), {
            'employee_name': 'New Employee',
            'department': 'DevOps',
            'designation': 'Engineer',
            'email': 'new@example.com',
            'phone_number': '1234567890',
            'salary': 60000.00,
            'date_of_joining': '2024-05-01'
        })
        self.assertEqual(response.status_code, 302) # Redirects to employee_list
        self.assertTrue(Employee.objects.filter(employee_name='New Employee').exists())

    def test_employee_update_view(self):
        response = self.client.post(reverse('employee_update', args=[self.employee.employee_id]), {
            'employee_name': 'Test User Updated',
            'department': 'QA',
            'designation': 'Lead Tester',
            'email': 'test@example.com',
            'phone_number': '9876543210',
            'salary': 45000.00,
            'date_of_joining': '2024-01-01'
        })
        self.assertEqual(response.status_code, 302)
        self.employee.refresh_from_db()
        self.assertEqual(self.employee.employee_name, 'Test User Updated')

    def test_employee_delete_view(self):
        response = self.client.post(reverse('employee_delete', args=[self.employee.employee_id]))
        self.assertEqual(response.status_code, 302)
        self.assertFalse(Employee.objects.filter(pk=self.employee.employee_id).exists())
