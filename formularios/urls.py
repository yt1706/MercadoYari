from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ProductoViewSet

# Crear router
router = DefaultRouter()

# Registrar ViewSet
router.register(r'productos', ProductoViewSet, basename='producto')

# URLs
urlpatterns = [
    path('api/', include(router.urls)),
]