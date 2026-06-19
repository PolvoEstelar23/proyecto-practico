from django.db import models

# Create your models here.

from django.db import models


class Categoria(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField()

    def __str__(self):
        return self.nombre


class Receta(models.Model):
    nombre = models.CharField(max_length=150)
    descripcion = models.TextField()
    tiempo_preparacion = models.IntegerField()
    dificultad = models.CharField(max_length=20)

    categoria = models.ForeignKey(
        Categoria,
        on_delete=models.CASCADE,
        related_name='recetas'
    )

    def __str__(self):
        return self.nombre


class Ingrediente(models.Model):
    nombre = models.CharField(max_length=100)
    cantidad = models.FloatField()
    unidad_medida = models.CharField(max_length=30)

    receta = models.ForeignKey(
        Receta,
        on_delete=models.CASCADE,
        related_name='ingredientes'
    )

    def __str__(self):
        return self.nombre