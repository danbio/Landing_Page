from django.contrib import messages
from django.views.generic import FormView, TemplateView
from django.urls import reverse_lazy
from .models import Lead
from .forms import LeadForm


class HomeView(TemplateView):
    template_name = 'landing/index.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['lead_form'] = LeadForm()
        context['total_students'] = '50.000'
        context['total_approved'] = '12.500'
        context['approval_rate'] = '89'
        context['active_today'] = '1.247'
        return context


class LeadSubmitView(FormView):
    form_class = LeadForm
    template_name = 'landing/index.html'
    success_url = reverse_lazy('landing:home')

    def form_valid(self, form):
        lead = form.save(commit=False)
        lead.ip_address = self.get_client_ip()
        lead.user_agent = self.request.META.get('HTTP_USER_AGENT', '')
        lead.save()

        messages.success(
            self.request,
            f'Obrigado, {lead.name}! Entraremos em contato em breve.'
        )
        return super().form_valid(form)

    def form_invalid(self, form):
        messages.error(
            self.request,
            'Erro ao enviar formulário. Verifique os dados e tente novamente.'
        )
        return super().form_invalid(form)

    def get_client_ip(self):
        x_forwarded_for = self.request.META.get('HTTP_X_FORWARDED_FOR')
        if x_forwarded_for:
            ip = x_forwarded_for.split(',')[0]
        else:
            ip = self.request.META.get('REMOTE_ADDR')
        return ip

