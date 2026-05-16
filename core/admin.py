"""
core/admin.py
Registers every model so it appears in Django's /admin/ panel.
"""

from django.contrib import admin
from .models import Customer, Product, Invoice, InvoiceItem, Expense


class InvoiceItemInline(admin.TabularInline):
    model  = InvoiceItem
    extra  = 1


@admin.register(Invoice)
class InvoiceAdmin(admin.ModelAdmin):
    list_display  = ('__str__', 'customer', 'status', 'issue_date', 'due_date')
    list_filter   = ('status',)
    inlines       = [InvoiceItemInline]


admin.site.register(Customer)
admin.site.register(Product)
admin.site.register(Expense)

admin.site.site_header = "BizFlow Admin"
admin.site.site_title  = "BizFlow"
