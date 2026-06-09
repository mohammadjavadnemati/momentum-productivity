from django.urls import path
from . import views
from django.views.generic import RedirectView

urlpatterns = [

    path('', RedirectView.as_view(url='/accounts/login/')),
    path('accounts/register/', views.register_view, name='register'),
    path('dashboard/', views.dashboard_view, name='dashboard'),
]
