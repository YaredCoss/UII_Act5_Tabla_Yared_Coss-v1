from django.db import models

# Create your models here.
class Cliente(models.Model):
    nombre = models.CharField(max_length=50)
    apellido = models.CharField(max_length=50)
    correo = models.EmailField(unique=True)
    fecha_nacimiento = models.DateField()

    # es para el administrador servidor admin
    def __str__(self):
        return f"{self.nombre} {self.apellido}"  