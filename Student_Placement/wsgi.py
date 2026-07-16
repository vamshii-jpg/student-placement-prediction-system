"""
WSGI config for Student_Placement project.
"""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'Student_Placement.settings')

application = get_wsgi_application()
