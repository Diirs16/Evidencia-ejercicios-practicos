from django.shortcuts import render, redirect, get_object_or_404
from django.core.paginator import Paginator
from django.contrib import messages

from .models import Cliente, Vehiculo, Mecanico, OrdenServicio
from .forms import ClienteForm, VehiculoForm, MecanicoForm, OrdenServicioForm


# ────────────────────────────── CLIENTES ──────────────────────────────

def lista_clientes(request):
    qs = Cliente.objects.all().order_by('nombre')
    paginator = Paginator(qs, 10)
    page = paginator.get_page(request.GET.get('page'))
    return render(request, 'ordenes/lista_clientes.html', {'page_obj': page, 'titulo': 'Clientes'})


def crear_cliente(request):
    form = ClienteForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Cliente creado correctamente.')
        return redirect('ordenes:lista_clientes')
    return render(request, 'ordenes/formulario.html', {'form': form, 'titulo': 'Nuevo cliente'})


def editar_cliente(request, pk):
    obj = get_object_or_404(Cliente, pk=pk)
    form = ClienteForm(request.POST or None, instance=obj)
    if form.is_valid():
        form.save()
        messages.success(request, 'Cliente actualizado.')
        return redirect('ordenes:lista_clientes')
    return render(request, 'ordenes/formulario.html', {'form': form, 'titulo': 'Editar cliente'})


def eliminar_cliente(request, pk):
    obj = get_object_or_404(Cliente, pk=pk)
    if request.method == 'POST':
        obj.delete()
        messages.success(request, 'Cliente eliminado.')
        return redirect('ordenes:lista_clientes')
    return render(request, 'ordenes/confirmar_eliminar.html', {'obj': obj, 'titulo': 'Eliminar cliente'})


# ────────────────────────────── VEHÍCULOS ──────────────────────────────

def lista_vehiculos(request):
    qs = Vehiculo.objects.select_related('cliente').order_by('placa')
    paginator = Paginator(qs, 10)
    page = paginator.get_page(request.GET.get('page'))
    return render(request, 'ordenes/lista_vehiculos.html', {'page_obj': page, 'titulo': 'Vehículos'})


def crear_vehiculo(request):
    form = VehiculoForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Vehículo registrado.')
        return redirect('ordenes:lista_vehiculos')
    return render(request, 'ordenes/formulario.html', {'form': form, 'titulo': 'Nuevo vehículo'})


def editar_vehiculo(request, pk):
    obj = get_object_or_404(Vehiculo, pk=pk)
    form = VehiculoForm(request.POST or None, instance=obj)
    if form.is_valid():
        form.save()
        messages.success(request, 'Vehículo actualizado.')
        return redirect('ordenes:lista_vehiculos')
    return render(request, 'ordenes/formulario.html', {'form': form, 'titulo': 'Editar vehículo'})


def eliminar_vehiculo(request, pk):
    obj = get_object_or_404(Vehiculo, pk=pk)
    if request.method == 'POST':
        obj.delete()
        messages.success(request, 'Vehículo eliminado.')
        return redirect('ordenes:lista_vehiculos')
    return render(request, 'ordenes/confirmar_eliminar.html', {'obj': obj, 'titulo': 'Eliminar vehículo'})


# ────────────────────────────── MECÁNICOS ──────────────────────────────

def lista_mecanicos(request):
    qs = Mecanico.objects.all().order_by('nombre')
    paginator = Paginator(qs, 10)
    page = paginator.get_page(request.GET.get('page'))
    return render(request, 'ordenes/lista_mecanicos.html', {'page_obj': page, 'titulo': 'Mecánicos'})


def crear_mecanico(request):
    form = MecanicoForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Mecánico registrado.')
        return redirect('ordenes:lista_mecanicos')
    return render(request, 'ordenes/formulario.html', {'form': form, 'titulo': 'Nuevo mecánico'})


def editar_mecanico(request, pk):
    obj = get_object_or_404(Mecanico, pk=pk)
    form = MecanicoForm(request.POST or None, instance=obj)
    if form.is_valid():
        form.save()
        messages.success(request, 'Mecánico actualizado.')
        return redirect('ordenes:lista_mecanicos')
    return render(request, 'ordenes/formulario.html', {'form': form, 'titulo': 'Editar mecánico'})


def eliminar_mecanico(request, pk):
    obj = get_object_or_404(Mecanico, pk=pk)
    if request.method == 'POST':
        obj.delete()
        messages.success(request, 'Mecánico eliminado.')
        return redirect('ordenes:lista_mecanicos')
    return render(request, 'ordenes/confirmar_eliminar.html', {'obj': obj, 'titulo': 'Eliminar mecánico'})


# ─────────────────────────── ÓRDENES DE SERVICIO ───────────────────────────

def lista_ordenes(request):
    qs = OrdenServicio.objects.select_related('cliente', 'vehiculo', 'mecanico').all()
    paginator = Paginator(qs, 10)
    page = paginator.get_page(request.GET.get('page'))
    return render(request, 'ordenes/lista_ordenes.html', {'page_obj': page, 'titulo': 'Órdenes de servicio'})


def crear_orden(request):
    form = OrdenServicioForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Orden creada correctamente.')
        return redirect('ordenes:lista_ordenes')
    return render(request, 'ordenes/formulario.html', {'form': form, 'titulo': 'Nueva orden de servicio'})


def editar_orden(request, pk):
    obj = get_object_or_404(OrdenServicio, pk=pk)
    form = OrdenServicioForm(request.POST or None, instance=obj)
    if form.is_valid():
        form.save()
        messages.success(request, 'Orden actualizada.')
        return redirect('ordenes:lista_ordenes')
    return render(request, 'ordenes/formulario.html', {'form': form, 'titulo': f'Editar orden {obj.numero_orden}'})


def eliminar_orden(request, pk):
    obj = get_object_or_404(OrdenServicio, pk=pk)
    if request.method == 'POST':
        obj.delete()
        messages.success(request, 'Orden eliminada.')
        return redirect('ordenes:lista_ordenes')
    return render(request, 'ordenes/confirmar_eliminar.html', {'obj': obj, 'titulo': 'Eliminar orden'})
