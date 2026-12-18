from django.db import migrations, models


class Migration(migrations.Migration):
    initial = True
    dependencies = []

    operations = [
        migrations.CreateModel(
            name="Foto",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("archivo", models.CharField(max_length=100)),
                ("miniatura", models.CharField(max_length=100)),
                ("nombre_original", models.CharField(blank=True, max_length=255)),
                ("autor", models.CharField(blank=True, max_length=80)),
                ("creada", models.DateTimeField(auto_now_add=True)),
            ],
            options={"ordering": ["-creada"]},
        ),
    ]
