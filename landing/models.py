from django.db import models
from django.utils import timezone


class Lead(models.Model):
    """Modelo para capturar leads da landing page"""
    
    name = models.CharField('Nome Completo', max_length=200)
    email = models.EmailField('E-mail', unique=True)
    phone = models.CharField('Telefone', max_length=20, blank=True, null=True)
    
    # Metadados
    ip_address = models.GenericIPAddressField('IP', blank=True, null=True)
    user_agent = models.TextField('User Agent', blank=True, null=True)
    referrer = models.CharField('Referrer', max_length=500, blank=True, null=True)
    
    # Controle
    created_at = models.DateTimeField('Data de Cadastro', default=timezone.now)
    updated_at = models.DateTimeField('Última Atualização', auto_now=True)
    is_active = models.BooleanField('Ativo', default=True)
    
    # Marketing
    received_welcome_email = models.BooleanField('Recebeu Email de Boas-vindas', default=False)
    converted_to_customer = models.BooleanField('Converteu em Cliente', default=False)
    conversion_date = models.DateTimeField('Data de Conversão', blank=True, null=True)
    
    class Meta:
        verbose_name = 'Lead'
        verbose_name_plural = 'Leads'
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['-created_at']),
            models.Index(fields=['email']),
        ]
    
    def __str__(self):
        return f"{self.name} - {self.email}"
    
    def get_city_state(self):
        """Retorna cidade/estado baseado no IP (placeholder)"""
        # Em produção, usar biblioteca de geolocalização
        cities = [
            'São Paulo - SP',
            'Rio de Janeiro - RJ',
            'Brasília - DF',
            'Belo Horizonte - MG',
            'Curitiba - PR',
            'Salvador - BA',
            'Fortaleza - CE',
            'Recife - PE'
        ]
        import random
        return random.choice(cities)


class ContactMessage(models.Model):
    """Modelo para mensagens de contato"""
    
    name = models.CharField('Nome', max_length=200)
    email = models.EmailField('E-mail')
    subject = models.CharField('Assunto', max_length=200)
    message = models.TextField('Mensagem')
    
    created_at = models.DateTimeField('Data', default=timezone.now)
    is_read = models.BooleanField('Lido', default=False)
    is_replied = models.BooleanField('Respondido', default=False)
    
    class Meta:
        verbose_name = 'Mensagem de Contato'
        verbose_name_plural = 'Mensagens de Contato'
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.name} - {self.subject}"
