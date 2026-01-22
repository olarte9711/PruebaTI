from django.db import models
from django.core.validators import MinValueValidator
from decimal import Decimal


class Vehiculo(models.Model):
    TIPO_CHOICES = [
        ('Turbo', 'Turbo'),
        ('Sencillo', 'Sencillo'),
        ('Eléctrico', 'Eléctrico'),
    ]
    
    codigo = models.CharField(max_length=100)
    placa = models.CharField(max_length=20)
    tipo_vehiculo = models.CharField(max_length=20, choices=TIPO_CHOICES)
    fecha_inicio = models.DateTimeField()
    fecha_fin = models.DateTimeField()
    numero_entregas = models.IntegerField(validators=[MinValueValidator(0)])
    facturacion = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(Decimal('0.00'))])
    observacion = models.TextField(blank=True, null=True)
    cliente = models.CharField(max_length=100)
    validado = models.BooleanField(default=False)
    
    class Meta:
        ordering = ['-fecha_inicio']
        verbose_name = 'Vehículo'
        verbose_name_plural = 'Vehículos'
        indexes = [
            models.Index(fields=['placa']),
            models.Index(fields=['fecha_inicio']),
            models.Index(fields=['validado']),
        ]
    
    def __str__(self):
        return f"{self.codigo} - {self.placa}"
