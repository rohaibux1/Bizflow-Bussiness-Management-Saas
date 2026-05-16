"""
core/forms.py
All forms used in BizFlow.
ModelForms auto-generate fields from models, reducing repetition.
"""

from django import forms
from django.forms import inlineformset_factory
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Customer, Product, Invoice, InvoiceItem, Expense


# ──────────────────────────────────────────────────────────────────────────────
# AUTH
# ──────────────────────────────────────────────────────────────────────────────
class RegisterForm(UserCreationForm):
    """Extends Django's built-in form to add email + name."""
    first_name  = forms.CharField(max_length=50,  required=True)
    last_name   = forms.CharField(max_length=50,  required=True)
    email       = forms.EmailField(required=True)

    class Meta:
        model  = User
        fields = ('username', 'first_name', 'last_name', 'email', 'password1', 'password2')


# ──────────────────────────────────────────────────────────────────────────────
# CUSTOMER
# ──────────────────────────────────────────────────────────────────────────────
class CustomerForm(forms.ModelForm):
    class Meta:
        model  = Customer
        fields = ['name', 'email', 'phone', 'address']
        widgets = {
            'address': forms.Textarea(attrs={'rows': 3}),
        }

    def clean_email(self):
        email = self.cleaned_data.get('email')
        qs = Customer.objects.filter(email=email)
        if self.instance.pk:           # Editing: exclude self
            qs = qs.exclude(pk=self.instance.pk)
        if qs.exists():
            raise forms.ValidationError("A customer with this email already exists.")
        return email


# ──────────────────────────────────────────────────────────────────────────────
# PRODUCT
# ──────────────────────────────────────────────────────────────────────────────
class ProductForm(forms.ModelForm):
    class Meta:
        model  = Product
        fields = ['name', 'description', 'price', 'stock']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 3}),
        }

    def clean_price(self):
        price = self.cleaned_data.get('price')
        if price is not None and price <= 0:
            raise forms.ValidationError("Price must be greater than zero.")
        return price


# ──────────────────────────────────────────────────────────────────────────────
# INVOICE
# ──────────────────────────────────────────────────────────────────────────────
class InvoiceForm(forms.ModelForm):
    class Meta:
        model  = Invoice
        fields = ['customer', 'status', 'issue_date', 'due_date', 'notes']
        widgets = {
            'issue_date': forms.DateInput(attrs={'type': 'date'}),
            'due_date':   forms.DateInput(attrs={'type': 'date'}),
            'notes':      forms.Textarea(attrs={'rows': 3}),
        }

    def clean(self):
        cleaned = super().clean()
        issue = cleaned.get('issue_date')
        due   = cleaned.get('due_date')
        if issue and due and due < issue:
            raise forms.ValidationError("Due date cannot be before the issue date.")
        return cleaned


class InvoiceItemForm(forms.ModelForm):
    class Meta:
        model  = InvoiceItem
        fields = ['product', 'quantity', 'unit_price']


# InlineFormSet: lets us add multiple InvoiceItem rows to one Invoice form.
# extra=1 means one blank row appears by default; can_delete=True shows a delete checkbox.
InvoiceItemFormSet = inlineformset_factory(
    Invoice,
    InvoiceItem,
    form=InvoiceItemForm,
    extra=1,
    can_delete=True,
    min_num=1,
    validate_min=True,
)


# ──────────────────────────────────────────────────────────────────────────────
# EXPENSE
# ──────────────────────────────────────────────────────────────────────────────
class ExpenseForm(forms.ModelForm):
    class Meta:
        model  = Expense
        fields = ['title', 'amount', 'category', 'date', 'notes']
        widgets = {
            'date':  forms.DateInput(attrs={'type': 'date'}),
            'notes': forms.Textarea(attrs={'rows': 3}),
        }

    def clean_amount(self):
        amount = self.cleaned_data.get('amount')
        if amount is not None and amount <= 0:
            raise forms.ValidationError("Amount must be greater than zero.")
        return amount


# ──────────────────────────────────────────────────────────────────────────────
# TEAM — edit an existing user profile
# ──────────────────────────────────────────────────────────────────────────────
class UserEditForm(forms.ModelForm):
    class Meta:
        model  = User
        fields = ['first_name', 'last_name', 'email', 'is_active', 'is_staff']
