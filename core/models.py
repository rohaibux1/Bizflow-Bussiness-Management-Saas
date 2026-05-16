"""
core/models.py
Defines ALL database tables for BizFlow:
  Customer, Product, Invoice, InvoiceItem, Expense
"""

from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone


# ──────────────────────────────────────────────────────────────────────────────
# CUSTOMER
# ──────────────────────────────────────────────────────────────────────────────
class Customer(models.Model):
    name        = models.CharField(max_length=200)
    email       = models.EmailField(unique=True)
    phone       = models.CharField(max_length=30, blank=True)
    address     = models.TextField(blank=True)
    created_at  = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

    class Meta:
        ordering = ['name']


# ──────────────────────────────────────────────────────────────────────────────
# PRODUCT
# ──────────────────────────────────────────────────────────────────────────────
class Product(models.Model):
    name        = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    price       = models.DecimalField(max_digits=10, decimal_places=2)
    stock       = models.PositiveIntegerField(default=0)
    created_at  = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

    class Meta:
        ordering = ['name']


# ──────────────────────────────────────────────────────────────────────────────
# INVOICE  (one invoice → many InvoiceItems)
# ──────────────────────────────────────────────────────────────────────────────
class Invoice(models.Model):
    STATUS_CHOICES = [
        ('draft',    'Draft'),
        ('sent',     'Sent'),
        ('paid',     'Paid'),
        ('overdue',  'Overdue'),
    ]

    customer    = models.ForeignKey(Customer, on_delete=models.PROTECT, related_name='invoices')
    created_by  = models.ForeignKey(User,     on_delete=models.SET_NULL, null=True, blank=True)
    status      = models.CharField(max_length=10, choices=STATUS_CHOICES, default='draft')
    issue_date  = models.DateField(default=timezone.now)
    due_date    = models.DateField()
    notes       = models.TextField(blank=True)
    created_at  = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"INV-{self.pk:04d} — {self.customer.name}"

    @property
    def total(self):
        """Sum of all line-item totals."""
        return sum(item.line_total for item in self.items.all())

    class Meta:
        ordering = ['-created_at']


class InvoiceItem(models.Model):
    invoice     = models.ForeignKey(Invoice, on_delete=models.CASCADE, related_name='items')
    product     = models.ForeignKey(Product, on_delete=models.PROTECT)
    quantity    = models.PositiveIntegerField(default=1)
    unit_price  = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"{self.product.name} × {self.quantity}"

    @property
    def line_total(self):
        return self.quantity * self.unit_price


# ──────────────────────────────────────────────────────────────────────────────
# EXPENSE
# ──────────────────────────────────────────────────────────────────────────────
class Expense(models.Model):
    CATEGORY_CHOICES = [
        ('rent',      'Rent / Utilities'),
        ('salaries',  'Salaries'),
        ('supplies',  'Supplies'),
        ('marketing', 'Marketing'),
        ('travel',    'Travel'),
        ('other',     'Other'),
    ]

    title       = models.CharField(max_length=200)
    amount      = models.DecimalField(max_digits=10, decimal_places=2)
    category    = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='other')
    date        = models.DateField(default=timezone.now)
    notes       = models.TextField(blank=True)
    added_by    = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    created_at  = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} (${self.amount})"

    class Meta:
        ordering = ['-date']
