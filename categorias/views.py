from django.shortcuts import render
from django.http import JsonResponse #Es como decirle a Django: "Devuelve esto como JSON"
from .models import Categoria #ir a buscar nuestro modelo
import json
from django.views.decorators.csrf import csrf_exempt

#listar categorias
@csrf_exempt
def categoria_list(request):
    print("🔍 DEBUG: Iniciando lista de categorías")
    categorias = Categoria.objects.all()  # ← 4 espacios
    print(f"🔍 DEBUG: Encontradas {len(categorias)} categorías")
    data = []
    for categoria in categorias:            # ← 4 espacios
        print(f"🔍 DEBUG: Procesando categoría: {categoria.nombre}")
        data.append({                      # ← 8 espacios
            'id': categoria.id,
            'nombre': categoria.nombre
        })
    print(f"🔍 DEBUG: Datos finales: {data}")
    return JsonResponse(data, safe=False)  # ← 4 espacios

@csrf_exempt
def categoria_create(request):
    print("🔍 DEBUG: Recibiendo petición POST")
    print(f"🔍 DEBUG: Request body: {request.body}")
    data = json.loads(request.body)
    print(f"🔍 DEBUG: Datos parseados: {data}")
    print(f"🔍 DEBUG: Nombre: {data['nombre']}")
    print(f"🔍 DEBUG: Descripción: {data.get('descripcion', '')}")
    categoria = Categoria.objects.create(
        nombre=data['nombre'],
        descripcion=data.get('descripcion', '')
    )
    print(f"🔍 DEBUG: Categoría creada con ID: {categoria.id}")
    
    response_data = {
        'id': categoria.id,
        'nombre': categoria.nombre,
        'descripcion': categoria.descripcion
    }
    print(f"🔍 DEBUG: Respuesta: {response_data}")
    return JsonResponse(response_data, status=201)

@csrf_exempt
def categoria_update(request, pk):
    print(f"🔍 DEBUG: Actualizando categoría ID: {pk}")
    try:
        categoria = Categoria.objects.get(pk=pk)
        print(f"🔍 DEBUG: Categoría encontrada: {categoria.nombre}")
    except Categoria.DoesNotExist:
        print(f"🔍 DEBUG: ERROR - Categoría {pk} no encontrada")
        return JsonResponse({'error': 'Categoría no encontrada'}, status=404)
    
    data = json.loads(request.body)
    print(f"🔍 DEBUG: Datos recibidos: {data}")
    categoria.nombre = data.get('nombre', categoria.nombre)
    categoria.descripcion = data.get('descripcion', categoria.descripcion)
    print(f"🔍 DEBUG: Nuevo nombre: {categoria.nombre}")
    print(f"🔍 DEBUG: Nueva descripción: {categoria.descripcion}")

    categoria.save()
    print("🔍 DEBUG: Categoría guardada exitosamente")

    return JsonResponse({
        'id': categoria.id,
        'nombre': categoria.nombre,
        'descripcion': categoria.descripcion
    })

@csrf_exempt
def categoria_toggle_status(request, pk):
    print(f"🔍 DEBUG: Cambiando estado de categoría ID: {pk}")
    try:
        categoria = Categoria.objects.get(pk=pk)
        print(f"🔍 DEBUG: Categoría encontrada: {categoria.nombre}")
        print(f"🔍 DEBUG: Estado actual: {categoria.activa}")
    except Categoria.DoesNotExist:
        print(f"🔍 DEBUG: ERROR - Categoría {pk} no encontrada")
        return JsonResponse({'error': 'Categoría no encontrada'}, status=404)
    
    categoria.activa = not categoria.activa
    print(f"🔍 DEBUG: Nuevo estado: {categoria.activa}")
    categoria.save()
    print("🔍 DEBUG: Estado cambiado exitosamente")
    
    return JsonResponse({
        'id': categoria.id,
        'nombre': categoria.nombre,
        'activa': categoria.activa,
        'message': f'Categoría {"activada" if categoria.activa else "desactivada"}'
    })