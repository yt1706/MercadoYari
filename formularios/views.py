from django.shortcuts import render
from rest_framework import viewsets #Hace el CRUD automaticamente
from .models import Producto
from .serializers import ProductoSerializer

# Create your views here.

class ProductoViewSet(viewsets.ModelViewSet):
    """
    ViewSet para manejar operaciones CRUD de Producto
    """
    queryset = Producto.objects.all()
    serializer_class = ProductoSerializer
