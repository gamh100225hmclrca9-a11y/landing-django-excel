from django.contrib import admin
from .models import Alumno


@admin.register(Alumno)
class AlumnoAdmin(admin.ModelAdmin):
    list_display = (
        "nombre", "grado", "primer_parcial", "segundo_parcial",
        "tercer_parcial", "ver_promedio", "ver_estatus"
    )
    search_fields = ("nombre",)
    list_filter = ("grado",)

    @admin.display(description="Promedio")
    def ver_promedio(self, obj):
        return obj.promedio

    @admin.display(description="Estatus")
    def ver_estatus(self, obj):
        return obj.estatus
