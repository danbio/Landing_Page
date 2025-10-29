# landing/apps.py
from django.apps import AppConfig  # Configuração do aplicativo Landing


# Configuração do aplicativo Landing, definindo nome e verbose_name
class LandingConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'landing'
    verbose_name = 'Landing Page'
