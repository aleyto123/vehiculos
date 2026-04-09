from django.db import models

# Entidad 2: Dueños
class Dueno(models.Model):
    nombre = models.CharField(max_length=100)
    licencia = models.CharField(max_length=50)

    def __str__(self):
        return self.nombre


# Entidad 1: Vehículos (relacionado con dueño)
class Vehiculo(models.Model):
    marca = models.CharField(max_length=50)
    modelo = models.CharField(max_length=50)
    anio = models.IntegerField()
    dueno = models.ForeignKey(Dueno, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.marca} {self.modelo}"