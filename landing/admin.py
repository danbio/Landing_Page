from django.contrib import admin
from .models import Lead, ContactMessage


# Registro do modelo Lead no admin do Django com personalizações
@admin.register(Lead)
class LeadAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'phone',
                    'created_at', 'is_active', 'converted_to_customer']
    list_filter = ['is_active', 'converted_to_customer',
                   'received_welcome_email', 'created_at']
    search_fields = ['name', 'email', 'phone']
    readonly_fields = ['created_at', 'updated_at',
                       'ip_address', 'user_agent', 'referrer']
    date_hierarchy = 'created_at'
    list_per_page = 50
    actions = ['mark_as_converted', 'mark_as_active']

    fieldsets = (
        ('Informações Básicas', {
            'fields': ('name', 'email', 'phone')
        }),
        ('Metadados', {
            'fields': ('ip_address', 'user_agent', 'referrer'),
            'classes': ('collapse',)
        }),
        ('Status', {
            'fields': ('is_active', 'received_welcome_email', 'converted_to_customer', 'conversion_date')
        }),
        ('Datas', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

    # Ações personalizadas no admin
    @admin.action(description='Marcar como convertido')
    def mark_as_converted(self, request, queryset):
        from django.utils import timezone
        queryset.update(converted_to_customer=True,
                        conversion_date=timezone.now())
        self.message_user(
            request, f'{queryset.count()} leads marcados como convertidos.')

    @admin.action(description='Marcar como ativo')
    def mark_as_active(self, request, queryset):
        queryset.update(is_active=True)
        self.message_user(
            request, f'{queryset.count()} leads marcados como ativos.')

@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'subject',
                    'created_at', 'is_read', 'is_replied']
    list_filter = ['is_read', 'is_replied', 'created_at']
    search_fields = ['name', 'email', 'subject', 'message']
    readonly_fields = ['created_at']
    date_hierarchy = 'created_at'
    list_per_page = 50
    actions = ['mark_as_read', 'mark_as_replied']

    @admin.action(description='Marcar como lida')
    def mark_as_read(self, request, queryset):
        queryset.update(is_read=True)
        self.message_user(
            request, f'{queryset.count()} mensagens marcadas como lidas.')

    @admin.action(description='Marcar como respondida')
    def mark_as_replied(self, request, queryset):
        queryset.update(is_replied=True)
        self.message_user(
            request, f'{queryset.count()} mensagens marcadas como respondidas.')

