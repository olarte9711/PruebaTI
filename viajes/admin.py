from django.contrib import admin
from .models import Vehiculo


@admin.register(Vehiculo)
class VehiculoAdmin(admin.ModelAdmin):
    list_display = ('codigo', 'placa', 'tipo_vehiculo', 'fecha_inicio', 'cliente', 'validado')
    list_filter = ('tipo_vehiculo', 'validado', 'fecha_inicio')
    search_fields = ('codigo', 'placa', 'cliente')
    date_hierarchy = 'fecha_inicio'
