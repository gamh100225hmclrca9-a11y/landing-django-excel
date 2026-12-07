from django.db import migrations, models


class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [
        migrations.CreateModel(
            name="Alumno",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("nombre", models.CharField(max_length=150)),
                ("grado", models.CharField(default="3ero", max_length=20)),
                ("primer_parcial", models.DecimalField(decimal_places=1, max_digits=4)),
                ("segundo_parcial", models.DecimalField(decimal_places=1, max_digits=4)),
                ("tercer_parcial", models.DecimalField(decimal_places=1, max_digits=4)),
                ("creado", models.DateTimeField(auto_now_add=True)),
            ],
            options={"verbose_name": "alumno", "verbose_name_plural": "alumnos", "ordering": ["nombre"]},
        ),
    ]
