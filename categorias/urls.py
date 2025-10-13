from django.urls import path
from . import views

urlpatterns = [
    path('categorias/', views.categoria_list, name='categoria-list'),
    path('categorias/create/', views.categoria_create, name='categoria-create'),
    path('categorias/<int:pk>/', views.categoria_update, name='categoria-update'),
    path('categorias/<int:pk>/toggle/', views.categoria_toggle_status, name='categoria-toggle'),
]
