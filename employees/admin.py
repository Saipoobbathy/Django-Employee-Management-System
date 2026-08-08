from django.contrib import admin
from .models import Employee

@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = (
        'employee_id',
        'employee_name',
        'department',
        'designation',
        'email',
        'salary',
        'date_of_joining'
    )
    search_fields = ('employee_name', 'department', 'designation', 'email')
    list_filter = ('department', 'designation')
