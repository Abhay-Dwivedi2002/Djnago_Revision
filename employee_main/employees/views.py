from django.shortcuts import render, get_object_or_404,redirect
from .models import Employee
from .forms import EmployeeForm
from django.contrib.auth.decorators import login_required, permission_required
# Create your views here.


def employee_detail(request,id):

    employee= get_object_or_404(Employee, id=id)
    
    context = {
        'employee':employee,
    }

    return render(request, 'employee_detail.html',context)

@login_required
@permission_required('employees.add_employee', raise_exception=True)
def add_employee(request):

    if request.method == 'POST':
        # print(request.POST)
        form = EmployeeForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
        else:
            print(form.errors)

    form = EmployeeForm()

    context = {
        'form': form,
    }
    return render(request, 'add_employee.html', context)


def edit_employee(request,id):

    valid_employee = get_object_or_404(Employee ,id= id)

    if request.method == "POST":
        form = EmployeeForm(request.POST,request.FILES,instance=valid_employee)
        if form.is_valid():
            form.save()
            return redirect("employee_detail", id=valid_employee.id)
        else:
            print(form.errors)


    # print(valid_employee)
    form = EmployeeForm(instance= valid_employee)
    context={
        'form': form,
        'id': id
    }
    return render(request,'edit_employee.html',context)





