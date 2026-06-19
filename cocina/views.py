from django.shortcuts import render

# Create your views here.

from rest_framework import viewsets

from .models import Categoria, Receta, Ingrediente
from .serializers import (
    CategoriaSerializer,
    RecetaSerializer,
    IngredienteSerializer
)


class CategoriaViewSet(viewsets.ModelViewSet):
    queryset = Categoria.objects.all()
    serializer_class = CategoriaSerializer


class RecetaViewSet(viewsets.ModelViewSet):
    queryset = Receta.objects.all()
    serializer_class = RecetaSerializer

    filterset_fields = [
        'categoria',
        'dificultad'
    ]


class IngredienteViewSet(viewsets.ModelViewSet):
    queryset = Ingrediente.objects.all()
    serializer_class = IngredienteSerializer

    filterset_fields = [
        'receta'
    ]