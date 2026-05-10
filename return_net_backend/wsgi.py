import os
from django.core.wsgi import get_wsgi_application

# Telling the server to use your settings file in the root
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'settings')

application = get_wsgi_application()