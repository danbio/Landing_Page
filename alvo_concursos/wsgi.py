"""
WSGI config for alvo_concursos project.
"""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'alvo_concursos.settings')

application = get_wsgi_application()
