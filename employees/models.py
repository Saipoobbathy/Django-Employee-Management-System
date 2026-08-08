from django.db import models
from django.core.exceptions import ValidationError

class Employee(models.Model):
    # Employee ID: Primary Key auto-incrementing integer
    employee_id = models.AutoField(primary_key=True)
    
    # Employee Name: CharField up to 100 characters
    employee_name = models.CharField(max_length=100, verbose_name="Employee Name")
    
    # Department: CharField up to 100 characters
    department = models.CharField(max_length=100, verbose_name="Department")
    
    # Designation: CharField up to 100 characters
    designation = models.CharField(max_length=100, verbose_name="Designation")
    
    # Email: EmailField with built-in email validation
    email = models.EmailField(verbose_name="Email Address")
    
    # Phone Number: CharField up to 15 characters
    phone_number = models.CharField(max_length=15, verbose_name="Phone Number")
    
    # Salary: DecimalField supporting values up to 99,999,999.99
    salary = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Salary")
    
    # Date of Joining: DateField
    date_of_joining = models.DateField(verbose_name="Date of Joining")

    def clean(self):
        # Custom model validation
        if self.salary is not None and self.salary <= 0:
            raise ValidationError({'salary': 'Salary must be a positive number.'})

    def __str__(self):
        return f"{self.employee_name} ({self.department} - {self.designation})"

    class Meta:
        ordering = ['employee_id']
        verbose_name = "Employee"
        verbose_name_plural = "Employees"
