from django.urls import path
from . import views

app_name = 'ordenes'

urlpatterns = [
    # Clientes
    path('clientes/',               views.lista_clientes,   name='lista_clientes'),
    path('clientes/nuevo/',         views.crear_cliente,    name='crear_cliente'),
    path('clientes/<int:pk>/editar/',   views.editar_cliente,  name='editar_cliente'),
    path('clientes/<int:pk>/eliminar/', views.eliminar_cliente, name='eliminar_cliente'),

    # Vehículos
    path('vehiculos/',              views.lista_vehiculos,  name='lista_vehiculos'),
    path('vehiculos/nuevo/',        views.crear_vehiculo,   name='crear_vehiculo'),
    path('vehiculos/<int:pk>/editar/',   views.editar_vehiculo,  name='editar_vehiculo'),
    path('vehiculos/<int:pk>/eliminar/', views.eliminar_vehiculo, name='eliminar_vehiculo'),

    # Mecánicos
    path('mecanicos/',              views.lista_mecanicos,  name='lista_mecanicos'),
    path('mecanicos/nuevo/',        views.crear_mecanico,   name='crear_mecanico'),
    path('mecanicos/<int:pk>/editar/',   views.editar_mecanico,  name='editar_mecanico'),
    path('mecanicos/<int:pk>/eliminar/', views.eliminar_mecanico, name='eliminar_mecanico'),

    # Órdenes de servicio
    path('',                        views.lista_ordenes,    name='lista_ordenes'),
    path('nueva/',                  views.crear_orden,      name='crear_orden'),
    path('<int:pk>/editar/',        views.editar_orden,     name='editar_orden'),
    path('<int:pk>/eliminar/',      views.eliminar_orden,   name='eliminar_orden'),
]
