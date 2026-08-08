from django import forms
from .models import Employee
import re

class EmployeeForm(forms.ModelForm):
    class Meta:
        model = Employee
        fields = [
            'employee_name',
            'department',
            'designation',
            'email',
            'phone_number',
            'salary',
            'date_of_joining',
        ]
        widgets = {
            'employee_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. Rahul Sharma'}),
            'department': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. IT'}),
            'designation': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. Software Developer'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'e.g. rahul@example.com'}),
            'phone_number': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. 9876543210'}),
            'salary': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'e.g. 45000', 'step': '0.01'}),
            'date_of_joining': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
        }
        labels = {
            'employee_name': 'Employee Name',
            'department': 'Department',
            'designation': 'Designation',
            'email': 'Email Address',
            'phone_number': 'Phone Number',
            'salary': 'Salary',
            'date_of_joining': 'Date of Joining',
        }

    def clean_employee_name(self):
        name = self.cleaned_data.get('employee_name')
        if not name or not name.strip():
            raise forms.ValidationError("Employee name cannot be empty.")
        return name.strip()

    def clean_department(self):
        dept = self.cleaned_data.get('department')
        if not dept or not dept.strip():
            raise forms.ValidationError("Department cannot be empty.")
        return dept.strip()

    def clean_designation(self):
        desig = self.cleaned_data.get('designation')
        if not desig or not desig.strip():
            raise forms.ValidationError("Designation cannot be empty.")
        return desig.strip()

    def clean_phone_number(self):
        phone = self.cleaned_data.get('phone_number')
        if not phone or not phone.strip():
            raise forms.ValidationError("Phone number cannot be empty.")
        # Basic check to ensure phone number contains valid characters (digits, +, -, space)
        phone_stripped = phone.strip()
        if not re.match(r'^[0-9+\-\s]{7,15}$', phone_stripped):
            raise forms.ValidationError("Please enter a valid phone number (digits only, 7 to 15 characters).")
        return phone_stripped

    def clean_salary(self):
        salary = self.cleaned_data.get('salary')
        if salary is None:
            raise forms.ValidationError("Salary cannot be empty.")
        if salary <= 0:
            raise forms.ValidationError("Salary must be a valid positive number.")
        return salary
