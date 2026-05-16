"""bizflow/wsgi.py — WSGI entry point for production servers."""
import os
from django.core.wsgi import get_wsgi_application
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'bizflow.settings')
application = get_wsgi_application()
