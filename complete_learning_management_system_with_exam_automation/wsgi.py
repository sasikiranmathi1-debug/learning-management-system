"""
WSGI config for complete_learning_management_system_with_exam_automation project.

It exposes the WSGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/6.0/howto/deployment/wsgi/
"""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'complete_learning_management_system_with_exam_automation.settings')

application = get_wsgi_application()
