from django import forms
from .models import Alumno


class AlumnoForm(forms.ModelForm):
    class Meta:
        model = Alumno
        fields = ["nombre", "grado", "primer_parcial", "segundo_parcial", "tercer_parcial"]
        widgets = {
            "nombre": forms.TextInput(attrs={"placeholder": "Nombre completo"}),
            "grado": forms.TextInput(attrs={"placeholder": "3ero"}),
            "primer_parcial": forms.NumberInput(attrs={"min": "0", "max": "10", "step": "0.1"}),
            "segundo_parcial": forms.NumberInput(attrs={"min": "0", "max": "10", "step": "0.1"}),
            "tercer_parcial": forms.NumberInput(attrs={"min": "0", "max": "10", "step": "0.1"}),
        }

    def clean(self):
        cleaned = super().clean()
        for field in ("primer_parcial", "segundo_parcial", "tercer_parcial"):
            value = cleaned.get(field)
            if value is not None and not 0 <= value <= 10:
                self.add_error(field, "La calificación debe estar entre 0 y 10.")
        return cleaned


class ImportarExcelForm(forms.Form):
    archivo = forms.FileField(
        label="Selecciona el archivo Excel (.xlsx)",
        help_text="Debe incluir las columnas: Nombre del alumno, Grado, Primer parcial, Segundo parcial y Tercer parcial."
    )

    def clean_archivo(self):
        archivo = self.cleaned_data["archivo"]
        if not archivo.name.lower().endswith(".xlsx"):
            raise forms.ValidationError("El archivo debe tener formato .xlsx.")
        if archivo.size > 5 * 1024 * 1024:
            raise forms.ValidationError("El archivo no debe superar 5 MB.")
        return archivo
