from django import forms
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, Field, Submit, HTML
from .models import Lead, ContactMessage


class LeadForm(forms.ModelForm):
    # Formulário para captura de leads

    class Meta:
        model = Lead
        fields = ['name', 'email', 'phone']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control form-control-lg',
                'placeholder': 'Seu nome completo'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control form-control-lg',
                'placeholder': 'Seu melhor e-mail'
            }),
            'phone': forms.TextInput(attrs={
                'class': 'form-control form-control-lg',
                'placeholder': 'WhatsApp com DDD'
            }),
        }

    # Configuração do Crispy Forms para o LeadForm
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)  # Inicializa o formulário pai
        self.helper = FormHelper()  # Cria uma instância do FormHelper
        self.helper.form_method = 'post'    # Define o método do formulário como POST
        self.helper.form_id = 'lead-form'   # Define o ID do formulário
        # Atributos adicionais do formulário
        self.helper.attrs = {'data-form-type': 'lead'}

class ContactForm(forms.ModelForm):
    """Formulário de contato"""

    class Meta:
        model = ContactMessage
        # Campos do formulário de contato
        fields = ['name', 'email', 'subject', 'message']
        widgets = {
            'name': forms.TextInput(attrs={  # Campo de texto para o nome
                'class': 'form-control',    # Classe CSS para estilização
                'placeholder': 'Seu nome'   # Placeholder para o campo
            }),
            'email': forms.EmailInput(attrs={   # Campo de email para o email
                'class': 'form-control',    # Classe CSS para estilização
                'placeholder': 'Seu e-mail'  # Placeholder para o campo
            }),
            'subject': forms.TextInput(attrs={  # Campo de texto para o assunto
                'class': 'form-control',    # Classe CSS para estilização
                'placeholder': 'Assunto'    # Placeholder para o campo
            }),
            'message': forms.Textarea(attrs={   # Área de texto para a mensagem
                'class': 'form-control',    # Classe CSS para estilização
                'placeholder': 'Sua mensagem',  # Placeholder para o campo
                'rows': 5               # Número de linhas da área de texto
            }),
        }

