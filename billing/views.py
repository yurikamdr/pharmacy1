from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.db.models import Sum
from .models import Patient, Customer, Product, Bill, BillItem
from .forms import PatientForm, CustomerForm, ProductForm, BillForm, BillItemForm
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.shortcuts import render, redirect
from .forms import RegisterForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin

class PatientCreateView(LoginRequiredMixin):
    model = Patient
    ...



@login_required
def dashboard(request):
    return render(request, 'billing/dashboard.html')


def logout_view(request):
    logout(request)
    return redirect('login')  # or redirect to homepage

# --- Patient CRUD ---
def patient_list(request):
    patients = Patient.objects.all().order_by('name')
    return render(request, 'billing/patient_list.html', {'patients': patients})

def patient_detail(request, patient_id):
    patient = get_object_or_404(Patient, id=patient_id)
    return render(request, 'billing/patient_detail.html', {'patient': patient})

from django.contrib.auth.decorators import login_required

@login_required
def add_patient(request):
    if request.method == 'POST':
        form = PatientForm(request.POST)
        if form.is_valid():
            patient = form.save()
            messages.success(request, f'Patient "{patient.name}" added successfully.')
            return redirect('patient_detail', patient_id=patient.id)
    else:
        form = PatientForm()
    return render(request, 'billing/patient_form.html', {'form': form, 'title': 'Add Patient'})

def edit_patient(request, patient_id):
    patient = get_object_or_404(Patient, id=patient_id)
    if request.method == 'POST':
        form = PatientForm(request.POST, instance=patient)
        if form.is_valid():
            form.save()
            messages.success(request, f'Patient "{patient.name}" updated successfully.')
            return redirect('patient_detail', patient_id=patient.id)
    else:
        form = PatientForm(instance=patient)
    return render(request, 'billing/patient_form.html', {'form': form, 'title': 'Edit Patient'})

def delete_patient(request, patient_id):
    patient = get_object_or_404(Patient, id=patient_id)
    if request.method == 'POST':
        patient.delete()
        messages.success(request, f'Patient "{patient.name}" deleted successfully.')
        return redirect('patient_list')
    return render(request, 'billing/confirm_delete.html', {'object': patient, 'title': 'Delete Patient'})

# --- Customer CRUD ---
def customer_list(request):
    customers = Customer.objects.all().order_by('name')
    return render(request, 'billing/customer_list.html', {'customers': customers})

def customer_detail(request, customer_id):
    customer = get_object_or_404(Customer, id=customer_id)
    return render(request, 'billing/customer_detail.html', {'customer': customer})

def add_customer(request):
    if request.method == 'POST':
        form = CustomerForm(request.POST)
        if form.is_valid():
            customer = form.save()
            messages.success(request, f'Customer "{customer.name}" added successfully.')
            return redirect('customer_detail', customer_id=customer.id)
    else:
        form = CustomerForm()
    return render(request, 'billing/customer_form.html', {'form': form, 'title': 'Add Customer'})

def edit_customer(request, customer_id):
    customer = get_object_or_404(Customer, id=customer_id)
    if request.method == 'POST':
        form = CustomerForm(request.POST, instance=customer)
        if form.is_valid():
            form.save()
            messages.success(request, f'Customer "{customer.name}" updated successfully.')
            return redirect('customer_detail', customer_id=customer.id)
    else:
        form = CustomerForm(instance=customer)
    return render(request, 'billing/customer_form.html', {'form': form, 'title': 'Edit Customer'})

def delete_customer(request, customer_id):
    customer = get_object_or_404(Customer, id=customer_id)
    if request.method == 'POST':
        customer.delete()
        messages.success(request, f'Customer "{customer.name}" deleted successfully.')
        return redirect('customer_list')
    return render(request, 'billing/confirm_delete.html', {'object': customer, 'title': 'Delete Customer'})

# --- Product CRUD ---
def product_list(request):
    products = Product.objects.all().order_by('name')
    return render(request, 'billing/product_list.html', {'products': products})

def product_detail(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    return render(request, 'billing/product_detail.html', {'product': product})

def add_product(request):
    if request.method == 'POST':
        form = ProductForm(request.POST)
        if form.is_valid():
            product = form.save()
            messages.success(request, f'Product "{product.name}" added successfully.')
            return redirect('product_detail', product_id=product.id)
    else:
        form = ProductForm()
    return render(request, 'billing/product_form.html', {'form': form, 'title': 'Add Product'})

def edit_product(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    if request.method == 'POST':
        form = ProductForm(request.POST, instance=product)
        if form.is_valid():
            form.save()
            messages.success(request, f'Product "{product.name}" updated successfully.')
            return redirect('product_detail', product_id=product.id)
    else:
        form = ProductForm(instance=product)
    return render(request, 'billing/product_form.html', {'form': form, 'title': 'Edit Product'})

def delete_product(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    if request.method == 'POST':
        product.delete()
        messages.success(request, f'Product "{product.name}" deleted successfully.')
        return redirect('product_list')
    return render(request, 'billing/confirm_delete.html', {'object': product, 'title': 'Delete Product'})

from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.db.models import Sum
from .models import Patient, Customer, Product, Bill, BillItem
from .forms import BillForm, BillItemForm

# --- List all bills ---
def bill_list(request):
    bills = Bill.objects.all().order_by('-date')
    return render(request, 'billing/bill_list.html', {'bills': bills})

# --- Show bill details ---
def bill_detail(request, bill_id):
    bill = get_object_or_404(Bill, id=bill_id)
    bill_items = bill.items.all()
    return render(request, 'billing/bill_detail.html', {
        'bill': bill,
        'bill_items': bill_items,
    })

# --- Create a new bill ---
def add_bill(request):
    if request.method == 'POST':
        form = BillForm(request.POST)
        if form.is_valid():
            bill = form.save()
            messages.success(request, f'Bill #{bill.id} created.')
            return redirect('edit_bill', bill_id=bill.id)
    else:
        form = BillForm()
    return render(request, 'billing/bill_form.html', {'form': form, 'title': 'Create Bill'})

# --- Edit an existing bill and add items ---
def edit_bill(request, bill_id):
    bill = get_object_or_404(Bill, id=bill_id)
    if request.method == 'POST':
        form = BillForm(request.POST, instance=bill)
        if form.is_valid():
            form.save()
            messages.success(request, f'Bill #{bill.id} updated.')
            return redirect('bill_detail', bill_id=bill.id)
    else:
        form = BillForm(instance=bill)

    bill_items = bill.items.all()
    item_form = BillItemForm()

    context = {
        'form': form,
        'bill': bill,
        'bill_items': bill_items,
        'item_form': item_form,
        'title': f'Edit Bill #{bill.id}',
    }
    return render(request, 'billing/bill_edit.html', context)

# --- Add item (product) to bill ---
def add_bill_item(request, bill_id):
    bill = get_object_or_404(Bill, id=bill_id)
    if request.method == 'POST':
        form = BillItemForm(request.POST)
        if form.is_valid():
            bill_item = form.save(commit=False)
            bill_item.bill = bill
            bill_item.save()  # line_total calculated automatically
            messages.success(request, f'Added "{bill_item.product.name}" to bill.')
        else:
            messages.error(request, 'Failed to add item.')
    return redirect('edit_bill', bill_id=bill.id)

# --- Delete item from bill ---
def delete_bill_item(request, bill_id, item_id):
    bill = get_object_or_404(Bill, id=bill_id)
    item = get_object_or_404(BillItem, id=item_id, bill=bill)
    if request.method == 'POST':
        item.delete()
        messages.success(request, 'Item removed from bill.')
        return redirect('edit_bill', bill_id=bill.id)
    return render(request, 'billing/confirm_delete.html', {'object': item, 'title': 'Delete Bill Item'})

# --- Delete an entire bill ---
def delete_bill(request, bill_id):
    bill = get_object_or_404(Bill, id=bill_id)
    if request.method == 'POST':
        bill.delete()
        messages.success(request, f'Bill #{bill_id} deleted.')
        return redirect('bill_list')
    return render(request, 'billing/confirm_delete.html', {'object': bill, 'title': 'Delete Bill'})

def register_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')  # redirect if already logged in

    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = RegisterForm()
    return render(request, 'billing/register.html', {'form': form})


def login_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('dashboard')
    else:
        form = AuthenticationForm()
    return render(request, 'billing/login.html', {'form': form})


@login_required
def logout_view(request):
    logout(request)
    return redirect('login')
