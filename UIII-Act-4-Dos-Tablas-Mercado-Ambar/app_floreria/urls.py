from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio, name='inicio'),

    # URLs para Pedidos
    path('pedido/agregar/', views.agregar_pedido, name='agregar_pedido'),
    path('pedido/ver/', views.ver_pedido, name='ver_pedido'),
    path('pedido/actualizar/<int:id_pedido>/', views.actualizar_pedido, name='actualizar_pedido'),
    path('pedido/borrar/<int:id_pedido>/', views.borrar_pedido, name='borrar_pedido'),

    # Nuevas URLs para Clientes
    path('cliente/agregar/', views.agregar_cliente, name='agregar_cliente'),
    path('cliente/ver/', views.ver_clientes, name='ver_clientes'),
    path('cliente/actualizar/<int:id_cliente>/', views.actualizar_cliente, name='actualizar_cliente'),
    path('cliente/borrar/<int:id_cliente>/', views.borrar_cliente, name='borrar_cliente'),
]