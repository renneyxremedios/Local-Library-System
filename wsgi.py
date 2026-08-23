import os
from django.core.wsgi import get_wsgi_application

# This tells Django to look for settings.py in the same root folder
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'settings')

application = get_wsgi_application()