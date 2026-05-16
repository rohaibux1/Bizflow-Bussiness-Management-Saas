"""
core/urls.py
Maps every URL path to the matching view function.
Pattern: path('url/', views.function_name, name='nickname')
The 'name' lets templates use {% url 'nickname' %} instead of hard-coding URLs.
"""

from django.urls import path
from . import views

urlpatterns = [

    # ── AUTH ──────────────────────────────────────────────────────────────────
    path('',          views.login_view,    name='login'),
    path('login/',    views.login_view,    name='login'),
    path('logout/',   views.logout_view,   name='logout'),
    path('register/', views.register_view, name='register'),

    # ── DASHBOARD ─────────────────────────────────────────────────────────────
    path('dashboard/', views.dashboard, name='dashboard'),

    # ── CUSTOMERS ─────────────────────────────────────────────────────────────
    path('customers/',               views.customer_list,   name='customer_list'),
    path('customers/add/',           views.customer_create, name='customer_create'),
    path('customers/<int:pk>/edit/', views.customer_edit,   name='customer_edit'),
    path('customers/<int:pk>/delete/', views.customer_delete, name='customer_delete'),

    # ── PRODUCTS ──────────────────────────────────────────────────────────────
    path('products/',               views.product_list,   name='product_list'),
    path('products/add/',           views.product_create, name='product_create'),
    path('products/<int:pk>/edit/', views.product_edit,   name='product_edit'),
    path('products/<int:pk>/delete/', views.product_delete, name='product_delete'),

    # ── INVOICES ──────────────────────────────────────────────────────────────
    path('invoices/',                views.invoice_list,   name='invoice_list'),
    path('invoices/add/',            views.invoice_create, name='invoice_create'),
    path('invoices/<int:pk>/',       views.invoice_detail, name='invoice_detail'),
    path('invoices/<int:pk>/edit/',  views.invoice_edit,   name='invoice_edit'),
    path('invoices/<int:pk>/delete/', views.invoice_delete, name='invoice_delete'),

    # ── EXPENSES ──────────────────────────────────────────────────────────────
    path('expenses/',               views.expense_list,   name='expense_list'),
    path('expenses/add/',           views.expense_create, name='expense_create'),
    path('expenses/<int:pk>/edit/', views.expense_edit,   name='expense_edit'),
    path('expenses/<int:pk>/delete/', views.expense_delete, name='expense_delete'),

    # ── REPORTS ───────────────────────────────────────────────────────────────
    path('reports/', views.reports, name='reports'),

    # ── TEAM ──────────────────────────────────────────────────────────────────
    path('team/',               views.team_list,   name='team_list'),
    path('team/add/',           views.team_add,    name='team_add'),
    path('team/<int:pk>/edit/', views.team_edit,   name='team_edit'),
    path('team/<int:pk>/delete/', views.team_delete, name='team_delete'),
]
