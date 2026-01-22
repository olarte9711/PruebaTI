from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login
from django.http import JsonResponse, HttpResponse
from django.db.models import Q
from django.utils import timezone
from datetime import datetime
import csv
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment
from .models import Vehiculo
from .forms import FiltroViajesForm


@login_required
def lista_viajes(request):
    """Vista principal que lista los registros con filtros"""
    viajes = Vehiculo.objects.all()
    form = FiltroViajesForm(request.GET)
    
    # Aplicar filtros
    if form.is_valid():
        placa = form.cleaned_data.get('placa')
        fecha_inicio_desde = form.cleaned_data.get('fecha_inicio_desde')
        fecha_inicio_hasta = form.cleaned_data.get('fecha_inicio_hasta')
        validado = form.cleaned_data.get('validado')
        
        if placa:
            viajes = viajes.filter(placa__icontains=placa)
        
        if fecha_inicio_desde:
            viajes = viajes.filter(fecha_inicio__gte=fecha_inicio_desde)
        
        if fecha_inicio_hasta:
            viajes = viajes.filter(fecha_inicio__lte=fecha_inicio_hasta)
        
        if validado:
            viajes = viajes.filter(validado=(validado == 'True'))
    
    # Ordenar por fecha_inicio descendente
    viajes = viajes.order_by('-fecha_inicio')
    
    context = {
        'viajes': viajes,
        'form': form,
    }
    return render(request, 'viajes/lista_viajes.html', context)


@login_required
def toggle_validado(request, vehiculo_id):
    """API para cambiar el estado de validado"""
    if request.method not in ['POST', 'PATCH']:
        return JsonResponse({'error': 'Método no permitido'}, status=405)
    
    try:
        vehiculo = Vehiculo.objects.get(id=vehiculo_id)
        vehiculo.validado = not vehiculo.validado
        vehiculo.save()
        return JsonResponse({
            'success': True,
            'validado': vehiculo.validado
        })
    except Vehiculo.DoesNotExist:
        return JsonResponse({'error': 'Vehículo no encontrado'}, status=404)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)


@login_required
def exportar_datos(request):
    """Exportar datos filtrados a Excel o CSV"""
    formato = request.GET.get('formato', 'excel')
    viajes = Vehiculo.objects.all()
    form = FiltroViajesForm(request.GET)
    
    # Aplicar los mismos filtros
    if form.is_valid():
        placa = form.cleaned_data.get('placa')
        fecha_inicio_desde = form.cleaned_data.get('fecha_inicio_desde')
        fecha_inicio_hasta = form.cleaned_data.get('fecha_inicio_hasta')
        validado = form.cleaned_data.get('validado')
        
        if placa:
            viajes = viajes.filter(placa__icontains=placa)
        if fecha_inicio_desde:
            viajes = viajes.filter(fecha_inicio__gte=fecha_inicio_desde)
        if fecha_inicio_hasta:
            viajes = viajes.filter(fecha_inicio__lte=fecha_inicio_hasta)
        if validado:
            viajes = viajes.filter(validado=(validado == 'True'))
    
    viajes = viajes.order_by('-fecha_inicio')
    
    if formato == 'csv':
        response = HttpResponse(content_type='text/csv; charset=utf-8')
        response['Content-Disposition'] = 'attachment; filename="viajes.csv"'
        
        writer = csv.writer(response)
        writer.writerow([
            'Código', 'Placa', 'Tipo Vehículo', 'Fecha Inicio', 
            'Fecha Fin', 'Número Entregas', 'Facturación', 
            'Cliente', 'Validado'
        ])
        
        for viaje in viajes:
            writer.writerow([
                viaje.codigo,
                viaje.placa,
                viaje.tipo_vehiculo,
                viaje.fecha_inicio.strftime('%Y-%m-%d %H:%M:%S'),
                viaje.fecha_fin.strftime('%Y-%m-%d %H:%M:%S'),
                viaje.numero_entregas,
                viaje.facturacion,
                viaje.cliente,
                'Sí' if viaje.validado else 'No'
            ])
        
        return response
    
    else:  # Excel
        wb = openpyxl.Workbook()
        ws = wb.active
        ws.title = "Viajes"
        
        # Encabezados
        headers = [
            'Código', 'Placa', 'Tipo Vehículo', 'Fecha Inicio', 
            'Fecha Fin', 'Número Entregas', 'Facturación', 
            'Cliente', 'Validado'
        ]
        
        # Estilo para encabezados
        header_fill = PatternFill(start_color="366092", end_color="366092", fill_type="solid")
        header_font = Font(bold=True, color="FFFFFF")
        
        for col_num, header in enumerate(headers, 1):
            cell = ws.cell(row=1, column=col_num)
            cell.value = header
            cell.fill = header_fill
            cell.font = header_font
            cell.alignment = Alignment(horizontal="center", vertical="center")
        
        # Datos
        for row_num, viaje in enumerate(viajes, 2):
            ws.cell(row=row_num, column=1, value=viaje.codigo)
            ws.cell(row=row_num, column=2, value=viaje.placa)
            ws.cell(row=row_num, column=3, value=viaje.tipo_vehiculo)
            ws.cell(row=row_num, column=4, value=viaje.fecha_inicio.strftime('%Y-%m-%d %H:%M:%S'))
            ws.cell(row=row_num, column=5, value=viaje.fecha_fin.strftime('%Y-%m-%d %H:%M:%S'))
            ws.cell(row=row_num, column=6, value=viaje.numero_entregas)
            ws.cell(row=row_num, column=7, value=float(viaje.facturacion))
            ws.cell(row=row_num, column=8, value=viaje.cliente)
            ws.cell(row=row_num, column=9, value='Sí' if viaje.validado else 'No')
        
        # Ajustar ancho de columnas
        for col in ws.columns:
            max_length = 0
            column = col[0].column_letter
            for cell in col:
                try:
                    if len(str(cell.value)) > max_length:
                        max_length = len(str(cell.value))
                except:
                    pass
            adjusted_width = min(max_length + 2, 50)
            ws.column_dimensions[column].width = adjusted_width
        
        response = HttpResponse(
            content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
        )
        response['Content-Disposition'] = 'attachment; filename="viajes.xlsx"'
        wb.save(response)
        return response
