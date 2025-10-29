from django.urls import path
from . import views

app_name = 'landing'

urlpatterns = [
    path('', views.HomeView.as_view(), name='home'),
    path('submit-lead/', views.LeadSubmitView.as_view(), name='submit_lead'),
]
