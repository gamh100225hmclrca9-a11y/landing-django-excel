
from pathlib import Path

from django.conf import settings
from django.shortcuts import render
from openpyxl import load_workbook


def index(request):
    ruta_excel = Path(settings.BASE_DIR) / 'calificaciones_demo.xlsx'

    alumnos = []

    libro = load_workbook(
        filename=ruta_excel,
        data_only=True
    )

    hoja = libro.active

    for fila in hoja.iter_rows(min_row=2, values_only=True):

        if not fila or not fila[1]:
            continue

        numero = fila[0]
        nombre = fila[1]
        grado = fila[2]

        calificacion1 = fila[3]
        calificacion2 = fila[4]
        calificacion3 = fila[5]

        calificaciones = [
            calificacion1,
            calificacion2,
            calificacion3
        ]

        if not all(
            isinstance(n, (int, float))
            for n in calificaciones
        ):
            continue

        promedio = round(sum(calificaciones) / 3, 2)

        estatus = 'Aprobado' if promedio >= 6 else 'Reprobado'

        alumnos.append({
            'numero': numero,
            'nombre': nombre,
            'grado': grado,
            'calificacion1': calificacion1,
            'calificacion2': calificacion2,
            'calificacion3': calificacion3,
            'promedio': promedio,
            'estatus': estatus
        })

    libro.close()

    contexto = {
        'alumnos': alumnos,
        'total_alumnos': len(alumnos)
    }

    return render(request, 'index.html', contexto)
