from django.urls import path
from django.views.generic import TemplateView

urlpatterns = [
    path('new/', TemplateView.as_view(template_name='orders/new.html'), name='new_order'),
]