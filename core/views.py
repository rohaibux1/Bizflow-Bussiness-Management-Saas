"""
core/views.py
Every page in BizFlow is a Python function here.
URL → view function → render(template) → browser.
"""

from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.models import User
from django.contrib import messages
from django.db.models import Sum, Count, Q
from django.utils import timezone
import datetime

from .models import Customer, Product, Invoice, InvoiceItem, Expense
from .forms import (
    RegisterForm, CustomerForm, ProductForm,
    InvoiceForm, InvoiceItemFormSet, ExpenseForm, UserEditForm,
)


# ══════════════════════════════════════════════════════════════════════════════
# AUTH
# ══════════════════════════════════════════════════════════════════════════════

def login_view(request):
    """Show login form (GET) or authenticate user (POST)."""
    if request.user.is_authenticated:
        return redirect('dashboard')
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('dashboard')
        else:
            messages.error(request, "Invalid username or password.")
    else:
        form = AuthenticationForm()
    return render(request, 'core/login.html', {'form': form})


def logout_view(request):
    """Log the user out and redirect to login."""
    logout(request)
    return redirect('login')


def register_view(request):
    """Create a new user account."""
    if request.user.is_authenticated:
        return redirect('dashboard')
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, f"Welcome, {user.first_name}! Your account is ready.")
            return redirect('dashboard')
    else:
        form = RegisterForm()
    return render(request, 'core/register.html', {'form': form})


# ══════════════════════════════════════════════════════════════════════════════
# DASHBOARD
# ══════════════════════════════════════════════════════════════════════════════

@login_required
def dashboard(request):
    """Home page — summary KPIs and recent activity."""
    today    = timezone.now().date()
    month_start = today.replace(day=1)

    total_customers = Customer.objects.count()
    total_products  = Product.objects.count()
    total_invoices  = Invoice.objects.count()

    # Revenue: sum of paid invoices this month
    revenue_this_month = sum(
        inv.total for inv in Invoice.objects.filter(
            status='paid', issue_date__gte=month_start
        )
    )

    # Expenses this month
    expenses_this_month = Expense.objects.filter(
        date__gte=month_start
    ).aggregate(total=Sum('amount'))['total'] or 0

    recent_invoices = Invoice.objects.select_related('customer').order_by('-created_at')[:5]
    recent_expenses = Expense.objects.order_by('-date')[:5]

    overdue_count = Invoice.objects.filter(
        status__in=['sent', 'draft'], due_date__lt=today
    ).count()

    context = {
        'total_customers':      total_customers,
        'total_products':       total_products,
        'total_invoices':       total_invoices,
        'revenue_this_month':   revenue_this_month,
        'expenses_this_month':  expenses_this_month,
        'recent_invoices':      recent_invoices,
        'recent_expenses':      recent_expenses,
        'overdue_count':        overdue_count,
    }
    return render(request, 'core/dashboard.html', context)


# ══════════════════════════════════════════════════════════════════════════════
# CUSTOMERS
# ══════════════════════════════════════════════════════════════════════════════

@login_required
def customer_list(request):
    """List all customers; optional search by name/email."""
    q = request.GET.get('q', '')
    customers = Customer.objects.all()
    if q:
        customers = customers.filter(Q(name__icontains=q) | Q(email__icontains=q))
    return render(request, 'core/customer_list.html', {'customers': customers, 'q': q})


@login_required
def customer_create(request):
    """Create a new customer."""
    if request.method == 'POST':
        form = CustomerForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Customer created successfully.")
            return redirect('customer_list')
    else:
        form = CustomerForm()
    return render(request, 'core/customer_form.html', {'form': form, 'title': 'Add Customer'})


@login_required
def customer_edit(request, pk):
    """Edit an existing customer."""
    customer = get_object_or_404(Customer, pk=pk)
    if request.method == 'POST':
        form = CustomerForm(request.POST, instance=customer)
        if form.is_valid():
            form.save()
            messages.success(request, "Customer updated.")
            return redirect('customer_list')
    else:
        form = CustomerForm(instance=customer)
    return render(request, 'core/customer_form.html', {'form': form, 'title': 'Edit Customer'})


@login_required
def customer_delete(request, pk):
    """Confirm and delete a customer."""
    customer = get_object_or_404(Customer, pk=pk)
    if request.method == 'POST':
        customer.delete()
        messages.success(request, "Customer deleted.")
        return redirect('customer_list')
    return render(request, 'core/confirm_delete.html', {
        'object': customer,
        'object_type': 'Customer',
        'cancel_url': reverse('customer_list'),
    })


# ══════════════════════════════════════════════════════════════════════════════
# PRODUCTS
# ══════════════════════════════════════════════════════════════════════════════

@login_required
def product_list(request):
    q = request.GET.get('q', '')
    products = Product.objects.all()
    if q:
        products = products.filter(name__icontains=q)
    return render(request, 'core/product_list.html', {'products': products, 'q': q})


@login_required
def product_create(request):
    if request.method == 'POST':
        form = ProductForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Product added.")
            return redirect('product_list')
    else:
        form = ProductForm()
    return render(request, 'core/product_form.html', {'form': form, 'title': 'Add Product'})


@login_required
def product_edit(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        form = ProductForm(request.POST, instance=product)
        if form.is_valid():
            form.save()
            messages.success(request, "Product updated.")
            return redirect('product_list')
    else:
        form = ProductForm(instance=product)
    return render(request, 'core/product_form.html', {'form': form, 'title': 'Edit Product'})


@login_required
def product_delete(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        product.delete()
        messages.success(request, "Product deleted.")
        return redirect('product_list')
    return render(request, 'core/confirm_delete.html', {
        'object': product,
        'object_type': 'Product',
        'cancel_url': reverse('product_list'),
    })


# ══════════════════════════════════════════════════════════════════════════════
# INVOICES
# ══════════════════════════════════════════════════════════════════════════════

@login_required
def invoice_list(request):
    invoices = Invoice.objects.select_related('customer').all()
    return render(request, 'core/invoice_list.html', {'invoices': invoices})


@login_required
def invoice_create(request):
    """Create invoice + multiple line items using an inline formset."""
    if request.method == 'POST':
        form    = InvoiceForm(request.POST)
        formset = InvoiceItemFormSet(request.POST)
        if form.is_valid() and formset.is_valid():
            invoice = form.save(commit=False)
            invoice.created_by = request.user
            invoice.save()
            formset.instance = invoice
            formset.save()
            messages.success(request, f"Invoice INV-{invoice.pk:04d} created.")
            return redirect('invoice_list')
    else:
        form    = InvoiceForm()
        formset = InvoiceItemFormSet()
    return render(request, 'core/invoice_form.html', {
        'form': form, 'formset': formset, 'title': 'New Invoice',
    })


@login_required
def invoice_edit(request, pk):
    invoice = get_object_or_404(Invoice, pk=pk)
    if request.method == 'POST':
        form    = InvoiceForm(request.POST, instance=invoice)
        formset = InvoiceItemFormSet(request.POST, instance=invoice)
        if form.is_valid() and formset.is_valid():
            form.save()
            formset.save()
            messages.success(request, "Invoice updated.")
            return redirect('invoice_list')
    else:
        form    = InvoiceForm(instance=invoice)
        formset = InvoiceItemFormSet(instance=invoice)
    return render(request, 'core/invoice_form.html', {
        'form': form, 'formset': formset, 'title': 'Edit Invoice',
    })


@login_required
def invoice_detail(request, pk):
    invoice = get_object_or_404(Invoice, pk=pk)
    return render(request, 'core/invoice_detail.html', {'invoice': invoice})


@login_required
def invoice_delete(request, pk):
    invoice = get_object_or_404(Invoice, pk=pk)
    if request.method == 'POST':
        invoice.delete()
        messages.success(request, "Invoice deleted.")
        return redirect('invoice_list')
    return render(request, 'core/confirm_delete.html', {
        'object': invoice,
        'object_type': 'Invoice',
        'cancel_url': reverse('invoice_list'),
    })


# ══════════════════════════════════════════════════════════════════════════════
# EXPENSES
# ══════════════════════════════════════════════════════════════════════════════

@login_required
def expense_list(request):
    expenses = Expense.objects.all()
    total    = expenses.aggregate(t=Sum('amount'))['t'] or 0
    return render(request, 'core/expense_list.html', {'expenses': expenses, 'total': total})


@login_required
def expense_create(request):
    if request.method == 'POST':
        form = ExpenseForm(request.POST)
        if form.is_valid():
            exp = form.save(commit=False)
            exp.added_by = request.user
            exp.save()
            messages.success(request, "Expense recorded.")
            return redirect('expense_list')
    else:
        form = ExpenseForm()
    return render(request, 'core/expense_form.html', {'form': form, 'title': 'Add Expense'})


@login_required
def expense_edit(request, pk):
    expense = get_object_or_404(Expense, pk=pk)
    if request.method == 'POST':
        form = ExpenseForm(request.POST, instance=expense)
        if form.is_valid():
            form.save()
            messages.success(request, "Expense updated.")
            return redirect('expense_list')
    else:
        form = ExpenseForm(instance=expense)
    return render(request, 'core/expense_form.html', {'form': form, 'title': 'Edit Expense'})


@login_required
def expense_delete(request, pk):
    expense = get_object_or_404(Expense, pk=pk)
    if request.method == 'POST':
        expense.delete()
        messages.success(request, "Expense deleted.")
        return redirect('expense_list')
    return render(request, 'core/confirm_delete.html', {
        'object': expense,
        'object_type': 'Expense',
        'cancel_url': reverse('expense_list'),
    })


# ══════════════════════════════════════════════════════════════════════════════
# REPORTS
# ══════════════════════════════════════════════════════════════════════════════

@login_required
def reports(request):
    """Summary statistics for revenue, expenses and customers."""
    invoices_paid = Invoice.objects.filter(status='paid')
    total_revenue = sum(inv.total for inv in invoices_paid)

    total_expenses = Expense.objects.aggregate(t=Sum('amount'))['t'] or 0
    net_profit     = total_revenue - total_expenses

    # Revenue by invoice status
    by_status = {}
    for code, label in Invoice.STATUS_CHOICES:
        qs  = Invoice.objects.filter(status=code)
        amt = sum(inv.total for inv in qs)
        by_status[label] = {'count': qs.count(), 'total': amt}

    # Expenses by category
    by_category = []
    for code, label in Expense.CATEGORY_CHOICES:
        agg = Expense.objects.filter(category=code).aggregate(t=Sum('amount'))
        by_category.append({'label': label, 'total': agg['t'] or 0})

    # Top 5 customers by revenue
    top_customers = []
    for customer in Customer.objects.all():
        rev = sum(inv.total for inv in customer.invoices.filter(status='paid'))
        top_customers.append({'customer': customer, 'revenue': rev})
    top_customers = sorted(top_customers, key=lambda x: x['revenue'], reverse=True)[:5]

    context = {
        'total_revenue':   total_revenue,
        'total_expenses':  total_expenses,
        'net_profit':      net_profit,
        'by_status':       by_status,
        'by_category':     by_category,
        'top_customers':   top_customers,
    }
    return render(request, 'core/reports.html', context)


# ══════════════════════════════════════════════════════════════════════════════
# TEAM (User Management)
# ══════════════════════════════════════════════════════════════════════════════

@login_required
def team_list(request):
    """List all users — staff-only in production; open here for learning."""
    users = User.objects.all().order_by('date_joined')
    return render(request, 'core/team_list.html', {'users': users})


@login_required
def team_add(request):
    """Admin can register a new team member."""
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Team member added.")
            return redirect('team_list')
    else:
        form = RegisterForm()
    return render(request, 'core/team_form.html', {'form': form, 'title': 'Add Team Member'})


@login_required
def team_edit(request, pk):
    member = get_object_or_404(User, pk=pk)
    if request.method == 'POST':
        form = UserEditForm(request.POST, instance=member)
        if form.is_valid():
            form.save()
            messages.success(request, "User updated.")
            return redirect('team_list')
    else:
        form = UserEditForm(instance=member)
    return render(request, 'core/team_form.html', {'form': form, 'title': 'Edit Member'})


@login_required
def team_delete(request, pk):
    member = get_object_or_404(User, pk=pk)
    if request.method == 'POST':
        if member == request.user:
            messages.error(request, "You cannot delete your own account.")
            return redirect('team_list')
        member.delete()
        messages.success(request, "User removed.")
        return redirect('team_list')
    return render(request, 'core/confirm_delete.html', {
        'object': member,
        'object_type': 'User',
        'cancel_url': reverse('team_list'),
    })
