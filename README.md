# DJANGO_LOTERIA_CRUD

Aplicación Django para registrar y administrar números de lotería con operaciones CRUD completas.

## Descripción

Esta aplicación permite:

- Crear registros de lotería con número y fecha.
- Listar los registros existentes.
- Ver detalles de cada registro.
- Editar registros existentes.
- Eliminar registros con confirmación.

## Instalación

1. Crear y activar un entorno virtual:

```bash
python -m venv .venv
.venv\Scripts\activate   # Windows
source .venv/bin/activate # macOS / Linux
```

2. Instalar dependencias:

```bash
pip install django
```

3. Ejecutar migraciones:

```bash
python manage.py migrate
```

4. Iniciar el servidor:

```bash
python manage.py runserver
```

5. Abrir en el navegador:

```text
http://127.0.0.1:8000/loteria/
```

## Notas

- El panel de administración está disponible en `/admin/`.
- El archivo `db.sqlite3` se incluye en `.gitignore` para evitar subir la base de datos local.
