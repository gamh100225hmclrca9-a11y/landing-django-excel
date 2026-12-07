from django.db import models
from decimal import Decimal, ROUND_HALF_UP


class Alumno(models.Model):
    nombre = models.CharField(max_length=150)
    grado = models.CharField(max_length=20, default="3ero")
    primer_parcial = models.DecimalField(max_digits=4, decimal_places=1)
    segundo_parcial = models.DecimalField(max_digits=4, decimal_places=1)
    tercer_parcial = models.DecimalField(max_digits=4, decimal_places=1)
    creado = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["nombre"]
        verbose_name = "alumno"
        verbose_name_plural = "alumnos"

    @property
    def promedio(self):
        total = (self.primer_parcial + self.segundo_parcial + self.tercer_parcial) / Decimal("3")
        return total.quantize(Decimal("0.1"), rounding=ROUND_HALF_UP)

    @property
    def estatus(self):
        return "Aprobado" if self.promedio >= Decimal("6.0") else "Reprobado"

    def __str__(self):
        return f"{self.nombre} — {self.grado}"
