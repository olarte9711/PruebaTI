"""
URL configuration for PruebaTI project.
"""
from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views
from viajes import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('login/', auth_views.LoginView.as_view(template_name='viajes/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('', views.lista_viajes, name='lista_viajes'),
    path('api/toggle-validado/<int:vehiculo_id>/', views.toggle_validado, name='toggle_validado'),
    path('exportar/', views.exportar_datos, name='exportar_datos'),
]
