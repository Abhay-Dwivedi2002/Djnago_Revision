from django.shortcuts import render, get_object_or_404
from .models import Employee
from .forms import EmployeeForm
# Create your views here.


def employee_detail(request,id):

    employee= get_object_or_404(Employee, id=id)
    
    context = {
        'employee':employee,
    }

    return render(request, 'employee_detail.html',context)


def add_employee(request):
    form = EmployeeForm()

    context = {
        'form': form,
    }
    return render(request, 'add_employee.html', context)