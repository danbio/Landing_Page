"""
ASGI config for alvo_concursos project.
"""

import os

from django.core.asgi import get_asgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'alvo_concursos.settings')

application = get_asgi_application()
