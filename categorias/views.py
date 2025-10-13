from django.shortcuts import render
from django.http import JsonResponse #Es como decirle a Django: "Devuelve esto como JSON"
from .models import Categoria #ir a buscar nuestro modelo
import json
from django.views.decorators.csrf import csrf_exempt

#listar categorias
@csrf_exempt
def categoria_list(request):
    categorias = Categoria.objects.all()  # ← 4 espacios
    data = []
    for categoria in categorias:            # ← 4 espacios
        data.append({                      # ← 8 espacios
            'id': categoria.id,
            'nombre': categoria.nombre
        })
    return JsonResponse(data, safe=False)  # ← 4 espacios

@csrf_exempt
def categoria_create(request):
    data = json.loads(request.body)
    categoria = Categoria.objects.create(
        nombre=data['nombre'],
        descripcion=data.get('descripcion', '')
    )
    return JsonResponse({
        'id': categoria.id,
        'nombre': categoria.nombre,
        'descripcion': categoria.descripcion
    }, status=201)

@csrf_exempt
def categoria_update(request, pk):
    try:
        categoria = Categoria.objects.get(pk=pk)
    except Categoria.DoesNotExist:
        return JsonResponse({'error': 'Categoría no encontrada'}, status=404)
    
    data = json.loads(request.body)
    categoria.nombre = data.get('nombre', categoria.nombre)
    categoria.descripcion = data.get('descripcion', categoria.descripcion)
    categoria.save()
    
    return JsonResponse({
        'id': categoria.id,
        'nombre': categoria.nombre,
        'descripcion': categoria.descripcion
    })

@csrf_exempt
def categoria_toggle_status(request, pk):
    try:
        categoria = Categoria.objects.get(pk=pk)
    except Categoria.DoesNotExist:
        return JsonResponse({'error': 'Categoría no encontrada'}, status=404)
    
    categoria.activa = not categoria.activa
    categoria.save()
    
    return JsonResponse({
        'id': categoria.id,
        'nombre': categoria.nombre,
        'activa': categoria.activa,
        'message': f'Categoría {"activada" if categoria.activa else "desactivada"}'
    })