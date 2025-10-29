from django.contrib import admin  # Importa o módulo de administração do Django
# Importa as funções necessárias para definir URLs, path é usada para definir rotas e include para incluir outras configurações de URLs
from django.urls import path, include
# Importa as configurações do projeto para servir arquivos estáticos e de mídia durante o desenvolvimento
from django.conf import settings
# Importa funções para servir arquivos estáticos e de mídia durante o desenvolvimento
from django.conf.urls.static import static
from django.http import HttpResponse

# Define as rotas principais do projeto
urlpatterns = [
    # Rota para o painel de administração do Django
    path('admin/', admin.site.urls),
    # Inclui as URLs do aplicativo 'landing' na rota raiz. Todas as URLs definidas em landing/urls.py estarão acessíveis a partir da raiz do site
    path('', include('landing.urls')),
    # Rota para Service Worker (evita erro 404)
    path('sw.js', lambda request: HttpResponse(
        open('sw.js', 'r').read(), 
        content_type='application/javascript'
    )),
]

# Adiciona configurações para servir arquivos de mídia e estáticos durante o desenvolvimento
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL,
                          document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL,
                          document_root=settings.STATIC_ROOT)
