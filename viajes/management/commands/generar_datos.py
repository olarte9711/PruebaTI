from django.core.management.base import BaseCommand
from django.utils import timezone
from viajes.models import Vehiculo
from decimal import Decimal
import random
from datetime import timedelta


class Command(BaseCommand):
    help = 'Genera 50 registros aleatorios de vehículos'

    def handle(self, *args, **options):
        tipos_vehiculo = ['Turbo', 'Sencillo', 'Eléctrico']
        clientes = [
            'Empresa ABC', 'Transportes XYZ', 'Logística 123', 
            'Delivery Express', 'Carga Rápida', 'Mensajería Plus',
            'Distribuidora Norte', 'Servicios Sur', 'Transporte Central',
            'Logística Global'
        ]
        
        observaciones = [
            'Entrega exitosa',
            'Retraso por tráfico',
            'Cliente no disponible',
            'Entrega parcial',
            'Reintento programado',
            'Entrega completada',
            'Sin observaciones',
            'Requiere seguimiento',
            'Entrega urgente',
            ''
        ]
        
        # Limpiar datos existentes (opcional, comentar si no se desea)
        # Vehiculo.objects.all().delete()
        
        for i in range(50):
            # Generar fechas aleatorias con timezone
            fecha_base = timezone.now() - timedelta(days=random.randint(1, 365))
            fecha_inicio = fecha_base - timedelta(hours=random.randint(1, 8))
            fecha_fin = fecha_inicio + timedelta(hours=random.randint(1, 12))
            
            # Generar placa aleatoria (formato colombiano)
            letras = ''.join(random.choices('ABCDEFGHIJKLMNOPQRSTUVWXYZ', k=3))
            numeros = ''.join(random.choices('0123456789', k=3))
            placa = f"{letras}{numeros}"
            
            vehiculo = Vehiculo.objects.create(
                codigo=f"VH-{str(i+1).zfill(4)}",
                placa=placa,
                tipo_vehiculo=random.choice(tipos_vehiculo),
                fecha_inicio=fecha_inicio,
                fecha_fin=fecha_fin,
                numero_entregas=random.randint(1, 50),
                facturacion=Decimal(str(random.uniform(100000, 5000000))).quantize(Decimal('0.01')),
                observacion=random.choice(observaciones),
                cliente=random.choice(clientes),
                validado=random.choice([True, False])
            )
            
            self.stdout.write(
                self.style.SUCCESS(f'✓ Creado: {vehiculo.codigo} - {vehiculo.placa}')
            )
        
        self.stdout.write(
            self.style.SUCCESS(f'\n✓ Se generaron 50 registros exitosamente')
        )
