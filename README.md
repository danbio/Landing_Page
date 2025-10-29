# 🎯 Alvo Concursos - Landing Page Django

Landing page de captação de leads desenvolvida com **Django 5.2**, **Bootstrap 5.3** e **melhores práticas** de desenvolvimento seguindo documentação oficial.

## 🚀 Stack Tecnológica

- **Backend:** Django 5.2.7
- **Frontend:** Bootstrap 5.3.2 (CDN)
- **Forms:** Django Crispy Forms 2.3 + Crispy Bootstrap5 2024.10
- **Configuration:** Python Decouple 3.8
- **Static Files:** Whitenoise 6.8.2 (compressão + cache)
- **Image Processing:** Pillow 10.4.0
- **Production Server:** Gunicorn 23.0.0
- **Database:** SQLite (dev) / PostgreSQL (prod) via psycopg2-binary 2.9.10

## ✨ Refatorações Implementadas

### 🔒 Segurança e Configuração
- ✅ **Python Decouple** para gestão de variáveis de ambiente
- ✅ `.env` e `.env.example` configurados
- ✅ `SECRET_KEY`, `DEBUG`, `ALLOWED_HOSTS` via environment
- ✅ Settings de segurança para produção (HSTS, SSL redirect, secure cookies)
- ✅ `.gitignore` completo (previne commit de `.env`, `db.sqlite3`, etc.)

### 🎨 Views e URLs
- ✅ **Class-Based Views (CBVs)** seguindo Django best practices:
  - `HomeView(TemplateView)` - página principal
  - `LeadSubmitView(FormView)` - captação de leads
  - `ContactSubmitView(FormView)` - mensagens de contato
- ✅ Captura de metadados (IP, User-Agent, Referrer)
- ✅ URLs atualizadas para CBVs

### �️ Admin Customizado
- ✅ Actions personalizadas em massa:
  - Marcar leads como convertidos/ativos
  - Marcar mensagens como lidas/respondidas
- ✅ Fieldsets organizados
- ✅ Paginação (50 itens/página)
- ✅ Filtros e buscas otimizados

### 📄 Templates Modularizados
- ✅ `base.html` com includes e sistema de mensagens
- ✅ `includes/_header.html` (navbar Bootstrap responsiva)
- ✅ `includes/_footer.html` (footer completo com social media)
- ✅ Sistema de mensagens Django integrado

## 📋 Pré-requisitos

- Python 3.10+
- pip
- Ambiente virtual (venv)

## 🔧 Instalação e Configuração

### 1. Clone e Configure Ambiente Virtual

```powershell
cd Landing_Page
python -m venv .venv
.venv\Scripts\activate
```

### 2. Instale as Dependências

```powershell
pip install -r requirements.txt
```

### 3. Configure Variáveis de Ambiente

Copie `.env.example` para `.env`:

```powershell
Copy-Item .env.example .env
```

Edite `.env` e configure:

```env
SECRET_KEY=sua-chave-secreta-forte-aqui
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
```

**⚠️ GERE UMA SECRET_KEY FORTE:**

```powershell
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

### 4. Execute as Migrações

```powershell
python manage.py migrate
```

### 5. Crie um Superusuário

```powershell
python manage.py createsuperuser
```

### 6. Execute o Servidor de Desenvolvimento

```powershell
python manage.py runserver
```

Acesse:
- **Site:** http://127.0.0.1:8000/
- **Admin:** http://127.0.0.1:8000/admin/

## 📁 Estrutura do Projeto (Atualizada)

```
Landing_Page/
├── alvo_concursos/              # Projeto Django
│   ├── settings.py              # ✅ Refatorado com Decouple + Whitenoise
│   ├── urls.py
│   └── wsgi.py
│
├── landing/                     # App principal
│   ├── models.py                # Lead, ContactMessage
│   ├── forms.py                 # LeadForm, ContactForm (crispy)
│   ├── views.py                 # ✅ Refatorado para CBVs
│   ├── admin.py                 # ✅ Enhanced com actions customizadas
│   └── urls.py                  # ✅ Atualizado para CBVs
│
├── templates/
│   ├── base.html                # ✅ Refatorado com includes
│   ├── includes/
│   │   ├── _header.html         # ✅ Navbar responsiva
│   │   └── _footer.html         # ✅ Footer com social media
│   └── landing/
│       ├── index.html
│       └── components/
│
├── static/                      # Arquivos estáticos
│   ├── css/
│   └── js/
│
├── staticfiles/                 # Output do collectstatic (produção)
│
├── .env                         # ✅ Variáveis de ambiente (NÃO COMMITAR!)
├── .env.example                 # ✅ Template de configuração
├── .gitignore                   # ✅ Completo
├── requirements.txt             # ✅ Atualizado com prod dependencies
└── manage.py
```

## 🎯 Funcionalidades

### ✅ Captação de Leads
- Formulário com validação (Django Crispy Forms)
- Armazenamento com metadados (IP, User-Agent, Referrer)
- Feedback visual com Django Messages
- Class-Based Views (FormView pattern)

### ✅ Contato
- Formulário de mensagens
- Admin com filtros (lida/respondida)
- Actions em massa

### ✅ Admin Customizado
Acesse `/admin/` e gerencie:

#### Leads:
- ✅ Filtros: status, conversão, data
- ✅ Busca: nome, email, telefone
- ✅ Actions: marcar como convertido, marcar como ativo
- ✅ Paginação: 50 itens/página
- ✅ Ordenação: mais recentes primeiro

#### Mensagens de Contato:
- ✅ Filtros: lida, respondida, data
- ✅ Busca: nome, email, assunto
- ✅ Actions: marcar como lida, marcar como respondida
- ✅ Visualização de mensagens completas

### ✅ Elementos de Conversão
- Countdown Timer (24h auto-reset)
- Social Proof (notificações em tempo real)
- Urgency Banners
- FAQ
- Multiple CTAs

## 📊 Models

### Lead
```python
class Lead(models.Model):
    name = models.CharField(max_length=255)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=20, blank=True)
    
    # Metadados de tracking
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    user_agent = models.TextField(blank=True)
    referrer = models.URLField(blank=True)
    
    # Status
    is_active = models.BooleanField(default=True)
    converted_to_customer = models.BooleanField(default=False)
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
```

### ContactMessage
```python
class ContactMessage(models.Model):
    name = models.CharField(max_length=255)
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    message = models.TextField()
    
    # Status
    is_read = models.BooleanField(default=False)
    is_replied = models.BooleanField(default=False)
    
    # Timestamp
    created_at = models.DateTimeField(auto_now_add=True)
```

## 🎨 Forms (Crispy Bootstrap5)

### LeadForm
```python
class LeadForm(forms.ModelForm):
    class Meta:
        model = Lead
        fields = ['name', 'email', 'phone']
        # Renderizado com Bootstrap 5 via Crispy
```

### ContactForm
```python
class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ['name', 'email', 'subject', 'message']
```

## 🔒 Segurança (Django Best Practices)

### Desenvolvimento (.env com DEBUG=True):
- Logs detalhados
- Debug toolbar disponível
- ALLOWED_HOSTS flexível

### Produção (.env com DEBUG=False):
- ✅ `SECRET_KEY` via environment
- ✅ `SECURE_SSL_REDIRECT = True`
- ✅ `SESSION_COOKIE_SECURE = True`
- ✅ `CSRF_COOKIE_SECURE = True`
- ✅ `SECURE_HSTS_SECONDS = 31536000` (1 ano)
- ✅ `SECURE_HSTS_INCLUDE_SUBDOMAINS = True`
- ✅ `SECURE_HSTS_PRELOAD = True`
- ✅ `X_FRAME_OPTIONS = 'DENY'`
- ✅ Whitenoise para servir estáticos com headers de cache

## 🚀 Deploy (Produção)

### 1. Variáveis de Ambiente de Produção

Edite `.env` para produção:

```env
SECRET_KEY=<gere-nova-chave-forte-aqui>
DEBUG=False
ALLOWED_HOSTS=seudominio.com,www.seudominio.com

# Database (PostgreSQL)
DATABASE_URL=postgresql://user:password@host:5432/database_name

# Email (exemplo Gmail)
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=seu-email@gmail.com
EMAIL_HOST_PASSWORD=sua-senha-app
DEFAULT_FROM_EMAIL=Alvo Concursos <seu-email@gmail.com>

# Security (já configurado automaticamente quando DEBUG=False)
# SECURE_SSL_REDIRECT, HSTS, etc. ativados via settings.py
```

### 2. Instalar Dependências

```bash
pip install -r requirements.txt
```

### 3. Coletar Arquivos Estáticos

```bash
python manage.py collectstatic --noinput
```

Whitenoise servirá os arquivos de `staticfiles/` com:
- Compressão Gzip/Brotli
- Cache headers (1 ano)
- Hashing de arquivos

### 4. Executar com Gunicorn

```bash
gunicorn alvo_concursos.wsgi:application --bind 0.0.0.0:8000 --workers 3
```

### 5. Configurar Nginx (Recomendado)

```nginx
server {
    listen 80;
    server_name seudominio.com www.seudominio.com;
    
    # Redirect HTTP to HTTPS
    return 301 https://$server_name$request_uri;
}

server {
    listen 443 ssl http2;
    server_name seudominio.com www.seudominio.com;
    
    ssl_certificate /path/to/cert.pem;
    ssl_certificate_key /path/to/key.pem;
    
    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
    
    # Whitenoise já serve static files via Django
}
```

### 6. Checklist de Deploy ✅

- [ ] `DEBUG=False` no `.env`
- [ ] `SECRET_KEY` nova e forte
- [ ] `ALLOWED_HOSTS` configurado
- [ ] Database PostgreSQL configurada
- [ ] `collectstatic` executado
- [ ] HTTPS configurado (SSL/TLS)
- [ ] Email SMTP configurado
- [ ] Backup do banco configurado
- [ ] Logs sendo monitorados
- [ ] Firewall configurado (apenas 80, 443, SSH)

## 📦 Dependências (requirements.txt)

```txt
Django==5.2
python-decouple==3.8
django-crispy-forms==2.3
crispy-bootstrap5==2024.10
Pillow==10.4.0
gunicorn==23.0.0
whitenoise==6.8.2
psycopg2-binary==2.9.10
```

### Principais Bibliotecas:

- **Django 5.2**: Framework web Python
- **python-decouple**: Gestão de configuração via .env
- **django-crispy-forms + crispy-bootstrap5**: Renderização de forms com Bootstrap 5
- **Pillow**: Processamento de imagens
- **gunicorn**: WSGI HTTP Server para produção
- **whitenoise**: Servir arquivos estáticos com cache e compressão
- **psycopg2-binary**: Adapter PostgreSQL

## 🎨 Personalização

### Cores da Marca

Defina em `/static/css/custom.css`:

```css
:root {
  --alvo-orange: #FF6B00;
  --alvo-orange-dark: #E55D00;
  --alvo-black: #1a1a1a;
  --alvo-gray: #6c757d;
}
```

### Modificar Templates

- **Header:** `templates/includes/_header.html`
- **Footer:** `templates/includes/_footer.html`
- **Home:** `templates/landing/index.html`
- **Base:** `templates/base.html`

### Adicionar Novos Componentes

1. Crie arquivo em `templates/landing/components/meu_componente.html`
2. Inclua no template: `{% include 'landing/components/meu_componente.html' %}`


## 🔌 Integrações Recomendadas

### Email Marketing
- **Mailchimp:** Sincronizar leads automaticamente
- **SendGrid:** Emails transacionais
- **Active Campaign:** Automação de marketing

### Analytics
- **Google Analytics 4:** Rastreamento de conversões
- **Google Tag Manager:** Gerenciamento de tags
- **Hotjar:** Mapas de calor e gravações de sessão
- **Facebook Pixel:** Retargeting e conversões

### CRM
- **RD Station:** CRM e automação de marketing
- **HubSpot:** Gestão completa de leads
- **Pipedrive:** Pipeline de vendas

### Pagamentos (Futuro)
- **Stripe:** Pagamentos internacionais
- **Mercado Pago:** Pagamentos Brasil
- **PagSeguro:** Gateway brasileiro

## 🧪 Testes

### Rodar Todos os Testes

```powershell
python manage.py test
```

### Rodar Testes de um App

```powershell
python manage.py test landing
```

### Cobertura de Testes

```powershell
pip install coverage
coverage run --source='.' manage.py test
coverage report
coverage html  # Gera relatório em htmlcov/
```

## 🐛 Troubleshooting

### Erro: "No module named 'crispy_forms'"
```powershell
pip install django-crispy-forms crispy-bootstrap5
```

### Erro: "Static files not found"
```powershell
python manage.py collectstatic --noinput
```

### Erro: "CSRF verification failed"
Certifique-se de que o formulário inclui `{% csrf_token %}` e que o middleware `CsrfViewMiddleware` está ativo.

### Erro: "Invalid HTTP_HOST header"
Adicione o domínio em `ALLOWED_HOSTS` no `.env`:
```env
ALLOWED_HOSTS=seudominio.com,www.seudominio.com,localhost
```

### Servidor não inicia
```powershell
# Verifique se a porta 8000 está livre
netstat -ano | findstr :8000

# Force kill do processo (substitua PID)
taskkill /PID <numero_pid> /F
```

## 📈 Métricas e KPIs

### Acompanhar no Admin:
- Total de leads capturados (por período)
- Taxa de conversão lead → cliente
- Origem do tráfego (referrer)
- Mensagens de contato não respondidas

### Google Analytics (Configurar):
- Taxa de conversão (leads/visitantes)
- Taxa de rejeição
- Tempo médio na página
- Funil de conversão

### Relatórios Disponíveis:
```python
# No Django Admin, você pode:
# 1. Filtrar leads por data de criação
# 2. Exportar dados (via django-import-export - opcional)
# 3. Ver gráficos de crescimento (via django-admin-charts - opcional)
```

## 📚 Comandos Úteis Django

### Criar Superusuário
```powershell
python manage.py createsuperuser
```

### Resetar Banco de Dados
```powershell
Remove-Item db.sqlite3
python manage.py migrate
python manage.py createsuperuser
```

### Ver SQL das Migrations
```powershell
python manage.py sqlmigrate landing 0001
```

### Shell Interativo
```powershell
python manage.py shell
```

Exemplo:
```python
from landing.models import Lead
Lead.objects.all()
Lead.objects.filter(is_active=True).count()
```

### Validar Projeto
```powershell
python manage.py check
```

## 🤝 Contribuindo

1. Fork o projeto
2. Crie uma branch: `git checkout -b feature/minha-feature`
3. Commit: `git commit -m 'Add: minha feature'`
4. Push: `git push origin feature/minha-feature`
5. Abra um Pull Request

### Padrões de Commit:
- `Add:` nova funcionalidade
- `Fix:` correção de bug
- `Refactor:` refatoração de código
- `Docs:` documentação
- `Style:` formatação, CSS
- `Test:` testes

## 📝 Licença

Projeto proprietário - **Alvo Concursos Públicos © 2025**

Todos os direitos reservados.

## 👥 Suporte e Contato

- **Email:** contato@alvoconcursos.com.br
- **WhatsApp:** (11) 9 9999-9999
- **Site:** [www.alvoconcursos.com.br](https://www.alvoconcursos.com.br)

## 📖 Recursos e Documentação

- [Django 5.2 Docs](https://docs.djangoproject.com/en/5.2/)
- [Bootstrap 5.3 Docs](https://getbootstrap.com/docs/5.3/)
- [Crispy Forms Docs](https://django-crispy-forms.readthedocs.io/)
- [Python Decouple](https://github.com/HBNetwork/python-decouple)
- [Whitenoise Docs](https://whitenoise.readthedocs.io/)

---

**Desenvolvido com ❤️ para preparação de concurseiros**

**Stack:** Django 5.2 | Bootstrap 5.3 | PostgreSQL | Whitenoise | Gunicorn

**Última atualização:** 2025 | **Versão:** 2.0.0 (Refatorado)#   L a n d i n g _ P a g e  
 