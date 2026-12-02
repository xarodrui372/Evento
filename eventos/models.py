from django.db import models

# Create your models here.
class Evento(models.Model):
    nombre = models.CharField(max_length=200, unique=True)
    direccion = models.CharField(max_length=100)
    aforo = models.PositiveIntegerField()

    def __str__(self):
        return self.nombre

