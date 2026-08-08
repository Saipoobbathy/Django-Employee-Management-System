from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Employee
from .forms import EmployeeForm

def home(request):
    """
    Home Page View: Displays welcome banner and quick action links.
    """
    total_employees = Employee.objects.count()
    context = {
        'total_employees': total_employees
    }
    return render(request, 'employees/home.html', context)

def employee_list(request):
    """
    READ Operation: Displays all employees in a table format.
    """
    employees = Employee.objects.all()
    context = {
        'employees': employees
    }
    return render(request, 'employees/employee_list.html', context)

def employee_create(request):
    """
    CREATE Operation: Handles adding a new employee.
    """
    if request.method == 'POST':
        form = EmployeeForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Employee added successfully!")
            return redirect('employee_list')
    else:
        form = EmployeeForm()
    
    context = {
        'form': form
    }
    return render(request, 'employees/employee_form.html', context)

def employee_update(request, pk):
    """
    UPDATE Operation: Handles updating an existing employee.
    """
    employee = get_object_or_404(Employee, pk=pk)
    if request.method == 'POST':
        form = EmployeeForm(request.POST, instance=employee)
        if form.is_valid():
            form.save()
            messages.success(request, "Employee updated successfully!")
            return redirect('employee_list')
    else:
        form = EmployeeForm(instance=employee)
    
    context = {
        'form': form,
        'employee': employee
    }
    return render(request, 'employees/employee_update.html', context)

def employee_delete(request, pk):
    """
    DELETE Operation: Displays confirmation before deleting an employee.
    """
    employee = get_object_or_404(Employee, pk=pk)
    if request.method == 'POST':
        employee_name = employee.employee_name
        employee.delete()
        messages.success(request, "Employee deleted successfully!")
        return redirect('employee_list')
    
    context = {
        'employee': employee
    }
    return render(request, 'employees/employee_confirm_delete.html', context)
