# Sistema de Gestión de Viajes de Vehículos

Aplicación web desarrollada en Django para gestionar registros de viajes de vehículos con funcionalidades de filtrado, exportación y validación.

## Características

- ✅ Gestión de registros de viajes de vehículos
- ✅ Sistema de autenticación de usuarios
- ✅ Filtros avanzados (Placa, Rango de fechas, Estado de validación)
- ✅ Exportación a Excel y CSV
- ✅ API para cambiar estado de validación sin recargar página
- ✅ Interfaz moderna con Bootstrap 5
- ✅ Estilos CSS separados y organizados

## Requisitos Previos

- Python 3.8 o superior
- pip (gestor de paquetes de Python)

## Instalación

**⚠️ IMPORTANTE: Sigue los pasos en orden. No saltes ningún paso.**

1. **Clonar o descargar el proyecto**

2. **Crear un entorno virtual (recomendado)**
```bash
python -m venv venv
source venv/bin/activate  # En Windows: venv\Scripts\activate
```

**Nota:** Asegúrate de activar el entorno virtual antes de ejecutar cualquier comando de Django. Verás `(venv)` al inicio de tu línea de comandos cuando esté activado.

3. **Instalar dependencias**
```bash
pip install -r requirements.txt
```

4. **Realizar migraciones (OBLIGATORIO antes de generar datos)**
```bash
# Crear las migraciones
python manage.py makemigrations

# Aplicar las migraciones (crea las tablas en la base de datos)
python manage.py migrate
```

**⚠️ ERROR COMÚN:** Si intentas ejecutar `generar_datos` sin haber ejecutado las migraciones, obtendrás el error `no such table: viajes_vehiculo`. **Siempre ejecuta `makemigrations` y `migrate` primero.**

5. **Crear un superusuario**
```bash
python manage.py createsuperuser
```
Seguir las instrucciones para crear el usuario administrador.

**Credenciales de ejemplo:**
- Usuario: `admin`
- Contraseña: `admin123` (o la que configure)

6. **Generar datos de prueba (SOLO después de ejecutar las migraciones)**
```bash
python manage.py generar_datos
```
Este comando creará 50 registros aleatorios de vehículos.

**⚠️ IMPORTANTE:** Este comando solo funcionará si las migraciones ya fueron aplicadas (paso 4).

## Ejecución

**⚠️ Asegúrate de tener el entorno virtual activado antes de ejecutar el servidor.**

1. **Activar el entorno virtual (si no está activado)**
```bash
source venv/bin/activate  # En Windows: venv\Scripts\activate
```

2. **Iniciar el servidor de desarrollo**
```bash
python manage.py runserver
```

3. **Acceder a la aplicación**
- Aplicación principal: http://127.0.0.1:8000/
- Panel de administración: http://127.0.0.1:8000/admin/
- Login: http://127.0.0.1:8000/login/

## Uso

### Login
1. Acceder a http://127.0.0.1:8000/login/
2. Ingresar las credenciales del superusuario creado

### Lista de Viajes
- La página principal muestra todos los registros ordenados por fecha de inicio (más recientes primero)
- La tabla NO muestra el campo "observación" según los requerimientos

### Filtros
- **Placa**: Búsqueda parcial por placa del vehículo
- **Rango de Fechas**: Filtrar por fecha de inicio (desde/hasta)
- **Estado de Validación**: Filtrar por validado/no validado

### Exportación
- **Excel**: Exportar datos filtrados a formato .xlsx
- **CSV**: Exportar datos filtrados a formato .csv
- Los filtros aplicados se mantienen en la exportación

### Validación
- Hacer clic en el botón "Validado"/"No Validado" para cambiar el estado
- La acción se realiza mediante AJAX sin recargar la página
- El estado se actualiza automáticamente

## Estructura del Proyecto

```
PruebaTI/
├── manage.py
├── requirements.txt
├── README.md
├── PruebaTI/
│   ├── settings.py
│   ├── urls.py
│   └── ...
└── viajes/
    ├── models.py          # Modelo Vehiculo
    ├── views.py           # Vistas y lógica de negocio
    ├── forms.py           # Formularios de filtrado
    ├── admin.py           # Configuración del admin
    ├── static/
    │   └── viajes/
    │       └── css/
    │           ├── base.css    # Estilos principales
    │           └── login.css   # Estilos de login
    ├── management/
    │   └── commands/
    │       └── generar_datos.py  # Comando para generar datos
    └── templates/
        └── viajes/
            ├── base.html
            ├── login.html
            └── lista_viajes.html
```

## Modelo de Datos

### Vehiculo
- `codigo`: Texto (identificador único)
- `placa`: Texto
- `tipo_vehiculo`: Texto (Turbo, Sencillo, Eléctrico)
- `fecha_inicio`: DateTime
- `fecha_fin`: DateTime
- `numero_entregas`: Integer
- `facturacion`: Decimal
- `observacion`: TextField (no se muestra en la tabla)
- `cliente`: CharField (máx 100)
- `validado`: Boolean (default=False)

## Comandos Útiles

**⚠️ Recuerda activar el entorno virtual antes de ejecutar estos comandos.**

```bash
# Activar entorno virtual
source venv/bin/activate  # En Windows: venv\Scripts\activate

# Crear migraciones
python manage.py makemigrations

# Aplicar migraciones (OBLIGATORIO antes de generar datos)
python manage.py migrate

# Generar datos de prueba (SOLO después de migrate)
python manage.py generar_datos

# Crear superusuario
python manage.py createsuperuser

# Acceder al shell de Django
python manage.py shell

# Iniciar servidor de desarrollo
python manage.py runserver
```

**Orden correcto para primera instalación:**
1. `makemigrations` → Crea los archivos de migración
2. `migrate` → Aplica las migraciones y crea las tablas
3. `createsuperuser` → Crea el usuario administrador
4. `generar_datos` → Genera datos de prueba (opcional)
5. `runserver` → Inicia el servidor

## Tecnologías Utilizadas

- **Django 4.2.7**: Framework web
- **Bootstrap 5.3.0**: Framework CSS
- **openpyxl 3.1.2**: Generación de archivos Excel
- **SQLite**: Base de datos (incluida en Python)

## Optimizaciones

- Consultas optimizadas usando `order_by('-fecha_inicio')`
- Índices en campos de búsqueda frecuente (placa, fecha_inicio, validado)
- Uso de `select_related` y `prefetch_related` cuando es necesario
- Paginación preparada para grandes volúmenes de datos

## Archivos CSS

Los estilos están organizados en archivos CSS separados:
- `viajes/static/viajes/css/base.css`: Estilos generales de la aplicación
- `viajes/static/viajes/css/login.css`: Estilos específicos de la página de login

Los templates HTML no contienen estilos embebidos, todos los estilos están en los archivos CSS.

## Notas

- La base de datos SQLite se crea automáticamente en `db.sqlite3`
- El comando `generar_datos` puede ejecutarse múltiples veces (no elimina datos existentes por defecto)
- **IMPORTANTE:** Siempre ejecuta `makemigrations` y `migrate` antes de `generar_datos`
- Si obtienes el error `no such table: viajes_vehiculo`, significa que no ejecutaste las migraciones
- Para producción, cambiar `DEBUG = False` en `settings.py` y configurar `ALLOWED_HOSTS`
- Los archivos estáticos se sirven automáticamente en modo desarrollo
- Recuerda activar el entorno virtual (`source venv/bin/activate`) antes de ejecutar cualquier comando

## Autor

Desarrollado como prueba técnica para gestión de viajes de vehículos.
