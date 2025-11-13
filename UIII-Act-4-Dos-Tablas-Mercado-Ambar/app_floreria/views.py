from django.shortcuts import render, redirect, get_object_or_404
from .models import Pedido, Cliente, Producto
from datetime import datetime

# ==========================================
# PÁGINA DE INICIO
# ==========================================
def inicio(request):
    return render(request, 'inicio.html')

# ==========================================
# AGREGAR PEDIDO (sin pedir ID)
# ==========================================
def agregar_pedido(request):
    if request.method == 'POST':
        # Leer los datos del formulario
        nombre_cliente_completo = request.POST.get('nombre_cliente') # Ahora capturamos el nombre completo
        nombre_producto = request.POST.get('nombre_producto')

        # === Lógica para Cliente ===
        # Intenta dividir el nombre completo en nombre y apellido.
        # Esto es una suposición y podría necesitar ser más robusto.
        partes_nombre = nombre_cliente_completo.split(' ', 1) # Divide una vez
        nombre_cliente = partes_nombre[0]
        apellido_cliente = partes_nombre[1] if len(partes_nombre) > 1 else ''

        # Busca el cliente por nombre y apellido. Si no existe, lo crea.
        cliente, _ = Cliente.objects.get_or_create(
            nombre=nombre_cliente,
            apellido=apellido_cliente,
            defaults={
                'telefono': '',
                'email': '',
                'direccion': '',
                'ciudad': '',
                'codigo_postal': ''
            }
        )

        # === Lógica para Producto ===
        # Si el producto no existe, también se crea automáticamente
        producto, _ = Producto.objects.get_or_create(
            nombre=nombre_producto,
            defaults={
                'descripcion': '',
                'precio': 0,
                'stock': 1,
                'categoria': '',
                'proveedor': '',
                'fecha_agregado': '2025-01-01' # O usar datetime.now().date()
            }
        )

        # Crear el pedido
        Pedido.objects.create(
            cliente=cliente,
            producto=producto,
            fecha_pedido=request.POST.get('fecha_pedido'),
            fecha_entrega=request.POST.get('fecha_entrega'),
            total=request.POST.get('total'),
            estado=request.POST.get('estado'),
            metodo_pago=request.POST.get('metodo_pago'),
            direccion_envio=request.POST.get('direccion_envio')
        )

        return redirect('ver_pedido')

    return render(request, 'pedido/agregar_pedido.html')

# ==========================================
# VER PEDIDOS
# ==========================================
def ver_pedido(request):
    pedidos = Pedido.objects.select_related('cliente', 'producto').all()
    return render(request, 'pedido/ver_pedido.html', {'pedidos': pedidos})

# ==========================================
# ACTUALIZAR PEDIDO
# ==========================================
def actualizar_pedido(request, id_pedido):
    pedido = get_object_or_404(Pedido, id_pedido=id_pedido)

    if request.method == 'POST':
        # 1. Obtener los nombres de cliente y producto del formulario
        nombre_cliente_completo = request.POST.get('nombre_cliente')
        nombre_producto = request.POST.get('nombre_producto')

        # === Lógica para Cliente ===
        # Intenta dividir el nombre completo en nombre y apellido.
        partes_nombre = nombre_cliente_completo.split(' ', 1) # Divide una vez
        nombre_cliente = partes_nombre[0]
        apellido_cliente = partes_nombre[1] if len(partes_nombre) > 1 else ''

        # Busca o crea el Cliente por nombre y apellido.
        cliente, _ = Cliente.objects.get_or_create(
            nombre=nombre_cliente,
            apellido=apellido_cliente,
            defaults={
                'telefono': '',
                'email': '',
                'direccion': '',
                'ciudad': '',
                'codigo_postal': ''
            }
        )
        pedido.cliente = cliente # Asigna el cliente encontrado o creado al pedido

        # === Lógica para Producto ===
        # Busca o crea el Producto por nombre.
        producto, _ = Producto.objects.get_or_create(
            nombre=nombre_producto,
            defaults={
                'descripcion': '',
                'precio': 0,
                'stock': 1,
                'categoria': '',
                'proveedor': '',
                'fecha_agregado': '2025-01-01' # O datetime.now().date()
            }
        )
        pedido.producto = producto # Asigna el producto encontrado o creado al pedido

        # 4. Actualizar los demás campos del pedido
        pedido.fecha_pedido = request.POST.get('fecha_pedido')
        pedido.fecha_entrega = request.POST.get('fecha_entrega')
        pedido.total = request.POST.get('total')
        pedido.estado = request.POST.get('estado')
        pedido.metodo_pago = request.POST.get('metodo_pago')
        pedido.direccion_envio = request.POST.get('direccion_envio')

        pedido.save() # Guarda todos los cambios en la base de datos
        return redirect('ver_pedido')

    # Para solicitudes GET, simplemente renderiza el formulario con los datos actuales del pedido.
    return render(request, 'pedido/actualizar_pedido.html', {'pedido': pedido})

# ==========================================
# BORRAR PEDIDO
# ==========================================
def borrar_pedido(request, id_pedido):
    pedido = get_object_or_404(Pedido, id_pedido=id_pedido)
    pedido.delete()
    return redirect('ver_pedido')

# ==========================================
# AGREGAR CLIENTE
# ==========================================
def agregar_cliente(request):
    if request.method == 'POST':
        Cliente.objects.create(
            nombre=request.POST.get('nombre'),
            apellido=request.POST.get('apellido'),
            telefono=request.POST.get('telefono'),
            email=request.POST.get('email'),
            direccion=request.POST.get('direccion'),
            ciudad=request.POST.get('ciudad'),
            codigo_postal=request.POST.get('codigo_postal')
        )
        return redirect('ver_clientes')
    return render(request, 'cliente/agregar_cliente.html')

# ==========================================
# VER CLIENTES
# ==========================================
def ver_clientes(request):
    clientes = Cliente.objects.all()
    return render(request, 'cliente/ver_clientes.html', {'clientes': clientes})

# ==========================================
# ACTUALIZAR CLIENTE
# ==========================================
def actualizar_cliente(request, id_cliente):
    cliente = get_object_or_404(Cliente, id_cliente=id_cliente)

    if request.method == 'POST':
        cliente.nombre = request.POST.get('nombre')
        cliente.apellido = request.POST.get('apellido')
        cliente.telefono = request.POST.get('telefono')
        cliente.email = request.POST.get('email')
        cliente.direccion = request.POST.get('direccion')
        cliente.ciudad = request.POST.get('ciudad')
        cliente.codigo_postal = request.POST.get('codigo_postal')
        cliente.save()
        return redirect('ver_clientes')
    
    return render(request, 'cliente/actualizar_cliente.html', {'cliente': cliente})

# ==========================================
# BORRAR CLIENTE
# ==========================================
def borrar_cliente(request, id_cliente):
    cliente = get_object_or_404(Cliente, id_cliente=id_cliente)
    if request.method == 'POST':
        cliente.delete()
        return redirect('ver_clientes')
    return render(request, 'cliente/borrar_cliente.html', {'cliente': cliente})