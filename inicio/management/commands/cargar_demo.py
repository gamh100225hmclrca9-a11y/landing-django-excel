from pathlib import Path
from decimal import Decimal
from django.core.management.base import BaseCommand
from openpyxl import load_workbook
from inicio.models import Alumno


class Command(BaseCommand):
    help = "Carga los registros del archivo calificaciones_demo.xlsx si la tabla está vacía."

    def handle(self, *args, **options):
        if Alumno.objects.exists():
            self.stdout.write(self.style.WARNING("Ya existen alumnos; no se agregaron duplicados."))
            return
        archivo = Path(__file__).resolve().parents[3] / "calificaciones_demo.xlsx"
        if not archivo.exists():
            self.stdout.write(self.style.ERROR("No se encontró calificaciones_demo.xlsx en la raíz del proyecto."))
            return
        hoja = load_workbook(archivo, data_only=True).active
        registros = []
        for fila in hoja.iter_rows(min_row=2, values_only=True):
            if not fila[1]:
                continue
            registros.append(Alumno(
                nombre=str(fila[1]).strip(), grado=str(fila[2] or "3ero"),
                primer_parcial=Decimal(str(fila[3])),
                segundo_parcial=Decimal(str(fila[4])),
                tercer_parcial=Decimal(str(fila[5])),
            ))
        Alumno.objects.bulk_create(registros)
        self.stdout.write(self.style.SUCCESS(f"Se cargaron {len(registros)} alumnos."))
