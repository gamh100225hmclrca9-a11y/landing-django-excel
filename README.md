# Portal de calificaciones CECyTEM

Este proyecto conserva la estructura Django del ZIP de referencia: `config/`, aplicación `inicio/`, plantillas dentro de `inicio/templates/` y recursos estáticos dentro de `inicio/static/`.

## Funciones
- Registro, edición y eliminación de alumnos.
- Calificaciones de tres parciales.
- Promedio y estatus calculados automáticamente (aprobado desde 6.0).
- Importación de Excel `.xlsx` a la base de datos.
- Exportación del listado a Excel.
- Buscador y filtro por estatus.
- Administración en `/admin/`.

## Ejecutar localmente
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py cargar_demo
python manage.py runserver
```
Visita `http://127.0.0.1:8000/`.

## Excel
El archivo `calificaciones_demo.xlsx` se encuentra en la raíz. Para importar otro libro, usa la opción **Importar Excel** del panel. Las columnas requeridas son `Nombre del alumno`, `Primer parcial`, `Segundo parcial`, `Tercer parcial`; `Grado` es opcional. La importación agrega registros nuevos y no borra los anteriores.

## Publicar en Render
- Sube el proyecto a GitHub sin `venv/`, `db.sqlite3` ni `staticfiles/`.
- Build Command: `./build.sh`
- Start Command: `gunicorn config.wsgi:application`
- Para conservar los registros en producción configura PostgreSQL; SQLite en el disco efímero de Render puede perder cambios al reiniciar o desplegar.
- Configura `DEBUG=False` y una `SECRET_KEY` privada como variables de entorno.
