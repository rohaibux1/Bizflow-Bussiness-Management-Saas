"""
bizflow/urls.py
Root URL configuration — includes Django admin and forwards all other
requests to the 'core' app's URL file.
"""

from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('core.urls')),          # Everything else handled by core
]
