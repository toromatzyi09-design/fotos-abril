from django.db import models


class Foto(models.Model):
    archivo = models.CharField(max_length=100)
    miniatura = models.CharField(max_length=100)
    nombre_original = models.CharField(max_length=255, blank=True)
    autor = models.CharField(max_length=80, blank=True)
    creada = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-creada"]

    def __str__(self):
        return f"{self.archivo} ({self.autor or 'invitado'})"
