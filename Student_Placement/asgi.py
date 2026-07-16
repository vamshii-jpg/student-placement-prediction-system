"""
ASGI config for Student_Placement project.
"""

import os

from django.core.asgi import get_asgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'Student_Placement.settings')

application = get_asgi_application()
