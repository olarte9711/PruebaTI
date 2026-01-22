from django import forms
from .models import Vehiculo


class FiltroViajesForm(forms.Form):
    placa = forms.CharField(
        required=False,
        max_length=20,
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Buscar por placa'})
    )
    fecha_inicio_desde = forms.DateTimeField(
        required=False,
        widget=forms.DateTimeInput(attrs={
            'class': 'form-control',
            'type': 'datetime-local'
        })
    )
    fecha_inicio_hasta = forms.DateTimeField(
        required=False,
        widget=forms.DateTimeInput(attrs={
            'class': 'form-control',
            'type': 'datetime-local'
        })
    )
    validado = forms.ChoiceField(
        required=False,
        choices=[('', 'Todos'), ('True', 'Validado'), ('False', 'No Validado')],
        widget=forms.Select(attrs={'class': 'form-control'})
    )
