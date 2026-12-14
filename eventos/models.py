from django.db import models
from django.core.exceptions import ValidationError
# Create your models here.
class Lugar(models.Model):
    nombre = models.CharField(max_length=20)

    def __str__(self):
        return self.nombre

def validar_tamaño_archivo(archivo):
    limite = 5 * 1024 * 1024
    if archivo.size > limite:
        raise ValidationError("El archivo no puede superar los 5MB")
class Evento(models.Model):
    nombre = models.CharField(max_length=200, unique=True)
    direccion = models.CharField(max_length=100)
    aforo = models.PositiveIntegerField()
    lugar = models.ForeignKey(Lugar, on_delete=models.SET_NULL, null=True)
    imagen = models.ImageField(upload_to='eventos/', blank=True, validators=[validar_tamaño_archivo])

    def __str__(self):
        return self.nombre

class Contacto(models.Model):
    asunto = models.CharField(max_length=100, null=True)
    nombre = models.CharField(max_length=200, unique=True)
    email = models.EmailField()
    mensaje = models.TextField()
    telefono = models.CharField(max_length=12)
    fecha_creacion = models.DateTimeField(null=True)
    usuario_creacion = models.ForeignKey('auth.User', on_delete=models.SET_NULL, null=True)

    def __str__(self):
        return f"{self.nombre} - {self.email}"

