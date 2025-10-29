from pathlib import Path  # Caminho para manipulação de diretórios
# Leitura de variáveis de ambiente e manipulação de listas, Csv é usado para converter strings separadas por vírgulas em listas
from decouple import config, Csv

# Construa caminhos dentro do projeto como este: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent


# Configurações rápidas de desenvolvimento - inadequadas para produção
# Veja https://docs.djangoproject.com/en/5.2/howto/deployment/checklist/

# AVISO DE SEGURANÇA: mantenha a chave secreta usada em produção em segredo!
SECRET_KEY = config('SECRET_KEY')

# AVISO DE SEGURANÇA: não execute com debug ativado em produção!
DEBUG = config('DEBUG', default=False, cast=bool)

# Hosts permitidos
ALLOWED_HOSTS = config(
    'ALLOWED_HOSTS', default='localhost,127.0.0.1', cast=Csv())


# Definição de aplicativos
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',

    # Aplicativos de terceiros
    'crispy_forms',  # usado para melhorar a renderização de formulários
    'crispy_bootstrap5',  # usado para integrar o Crispy Forms com Bootstrap 5

    # Aplicativos locais
    'landing',
]

MIDDLEWARE = [
    # Middleware de segurança, responsável por várias melhorias de segurança, como proteção contra ataques de clickjacking e SSL
    'django.middleware.security.SecurityMiddleware',
    # Servir arquivos estáticos através do Whitenoise
    'whitenoise.middleware.WhiteNoiseMiddleware',
    # Gerenciamento de sessões de usuários, usando cookies para rastrear sessões
    'django.contrib.sessions.middleware.SessionMiddleware',
    # Funcionalidades comuns, tais como redirecionamentos de URL e manipulação de cabeçalhos
    'django.middleware.common.CommonMiddleware',
    # Proteção contra CSRF. CSRF (Cross-Site Request Forgery) é um tipo de ataque malicioso onde comandos não autorizados são transmitidos a partir de um usuário em quem a aplicação web confia
    'django.middleware.csrf.CsrfViewMiddleware',
    # Autenticação de usuários, responsável por associar usuários a suas sessões e negar acesso a usuários não autenticados
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    # Gerenciamento de mensagens, usado para exibir mensagens temporárias aos usuários
    'django.contrib.messages.middleware.MessageMiddleware',
    # Proteção contra clickjacking, clickjacking é uma técnica maliciosa usada para enganar um usuário a clicar em algo diferente do que ele percebe, potencialmente revelando informações confidenciais ou permitindo o controle de seu computador enquanto clica em elementos aparentemente inofensivos
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

# Configuração de URLs raiz, informando onde o Django deve procurar as definições de URLs principais
ROOT_URLCONF = 'alvo_concursos.urls'

# Configuração de templates, informando ao Django onde encontrar os arquivos de templates HTML
TEMPLATES = [
    {
        # Usado para renderizar templates Django
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        # Diretório global de templates. Base_DIR é a raiz do projeto
        'DIRS': [BASE_DIR / 'templates'],
        # Habilita a busca de templates dentro dos diretórios "templates" de cada aplicativo instalado
        'APP_DIRS': True,
        # Contexto adicional para os templates
        'OPTIONS': {
            'context_processors': [
                # usado para adicionar variáveis de depuração ao contexto do template
                'django.template.context_processors.debug',
                # usado para adicionar informações sobre a solicitação ao contexto do template
                'django.template.context_processors.request',
                # usado para adicionar informações sobre o usuário autenticado ao contexto do template
                'django.contrib.auth.context_processors.auth',
                # usado para adicionar mensagens de feedback ao contexto do template
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

#  Aplicação WSGI. WSGI (Web Server Gateway Interface) é uma especificação que define uma interface padrão entre servidores web e aplicações web escritas em Python
WSGI_APPLICATION = 'alvo_concursos.wsgi.application'


# Banco de dados
# https://docs.djangoproject.com/en/5.2/ref/settings/#databases

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}


# Validação de senha
# https://docs.djangoproject.com/en/5.2/ref/settings/#auth-password-validators

AUTH_PASSWORD_VALIDATORS = [
    {   # Valida se a senha não é muito semelhante a outros atributos do usuário
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {   # Verifica se a senha atende a um comprimento mínimo
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {   # Verifica se a senha não é uma senha comum, tipo "123456" ou "password"
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {   # Verifica se a senha não é totalmente numérica. O padrão é que senhas tenham pelo menos um caractere não numérico
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]


# Internacionalização
# https://docs.djangoproject.com/en/5.2/topics/i18n/

LANGUAGE_CODE = 'pt-br'  # Definindo o idioma padrão para Português do Brasil

TIME_ZONE = 'America/Sao_Paulo'  # Definindo o fuso horário para São Paulo, Brasil

USE_I18N = True  # Habilita a internacionalização, permitindo que o Django suporte múltiplos idiomas

USE_TZ = True   # Habilita o suporte a fusos horários


# Arquivos estáticos (CSS, JavaScript, Imagens)
# https://docs.djangoproject.com/en/5.2/howto/static-files/

STATIC_URL = 'static/'
# Pasta para arquivos estáticos durante o desenvolvimento
STATICFILES_DIRS = [BASE_DIR / 'static']
# Pasta para arquivos estáticos em produção
STATIC_ROOT = BASE_DIR / 'staticfiles'

# Configuração do Whitenoise para servir arquivos estáticos
STORAGES = {
    "default": {
        "BACKEND": "django.core.files.storage.FileSystemStorage",
    },
    "staticfiles": {
        "BACKEND": "whitenoise.storage.CompressedManifestStaticFilesStorage",
    },
}

MEDIA_URL = 'media/'  # URL base para arquivos de mídia (uploads de usuários)
# Pasta para armazenar arquivos de mídia enviados pelos usuários
MEDIA_ROOT = BASE_DIR / 'media'

# Tipo de campo de chave primária padrão
# https://docs.djangoproject.com/en/5.2/ref/settings/#default-auto-field

# Usado para definir o tipo padrão de campo para chaves primárias em modelos Django
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# Configuração do Crispy Forms
CRISPY_ALLOWED_TEMPLATE_PACKS = "bootstrap5"
CRISPY_TEMPLATE_PACK = "bootstrap5"

# Configuração de Email
EMAIL_BACKEND = config(
    'EMAIL_BACKEND',
    # Durante o desenvolvimento, os emails são impressos no console
    default='django.core.mail.backends.console.EmailBackend'
)
EMAIL_HOST = config('EMAIL_HOST', default='localhost')  # Servidor SMTP
EMAIL_PORT = config('EMAIL_PORT', default=25,
                    cast=int)  # Porta do servidor SMTP
# Usuário do servidor SMTP
EMAIL_HOST_USER = config('EMAIL_HOST_USER', default='')
EMAIL_HOST_PASSWORD = config(
    'EMAIL_HOST_PASSWORD', default='')  # Senha do servidor SMTP
EMAIL_USE_TLS = config('EMAIL_USE_TLS', default=False, cast=bool)

# Configurações de segurança (Produção)
if not DEBUG:
    SECURE_SSL_REDIRECT = True  # Redireciona todas as requisições HTTP para HTTPS
    # Garante que o cookie de sessão só seja transmitido via HTTPS
    SESSION_COOKIE_SECURE = True
    CSRF_COOKIE_SECURE = True   # Garante que o cookie CSRF só seja transmitido via HTTPS
    SECURE_BROWSER_XSS_FILTER = True  # Habilita o filtro XSS do navegador
    SECURE_CONTENT_TYPE_NOSNIFF = True  # Protege contra ataques de tipo MIME sniffing
    X_FRAME_OPTIONS = 'DENY'  # Protege contra clickjacking
    # Habilita HTTP Strict Transport Security (HSTS) por um ano
    SECURE_HSTS_SECONDS = 31536000
    SECURE_HSTS_INCLUDE_SUBDOMAINS = True  # Inclui subdomínios na política HSTS
    SECURE_HSTS_PRELOAD = True  # Habilita a lista de pré-carregamento HSTS por navegadores
