from django.db import models
from django.core.validators import RegexValidator


class Cliente(models.Model):
    cedula = models.CharField(
        max_length=10,
        unique=True,
        validators=[RegexValidator(r'^\d{6,10}$', 'La cédula debe tener entre 6 y 10 dígitos.')],
    )
    nombre = models.CharField(
        max_length=120,
        validators=[RegexValidator(r'^[A-Za-záéíóúÁÉÍÓÚñÑ ,.\-]{3,120}$', 'El nombre solo admite letras.')],
    )
    telefono = models.CharField(
        max_length=10,
        validators=[RegexValidator(r'^\d{7,10}$', 'El teléfono debe tener entre 7 y 10 dígitos.')],
    )

    class Meta:
        db_table = 'cliente'

    def __str__(self):
        return f"{self.cedula} | {self.nombre}"


class Vehiculo(models.Model):
    placa = models.CharField(
        max_length=6,
        unique=True,
        validators=[RegexValidator(r'^[A-Z]{3}\d{3}$', 'Formato inválido. Ejemplo: ABC123.')],
    )
    marca = models.CharField(max_length=50)
    modelo = models.CharField(max_length=50, blank=True)
    cliente = models.ForeignKey(Cliente, on_delete=models.PROTECT, related_name='vehiculos')

    class Meta:
        db_table = 'vehiculo'

    def __str__(self):
        return f"{self.placa} | {self.marca}"


class Mecanico(models.Model):
    nombre = models.CharField(max_length=120)
    especialidad = models.CharField(max_length=60, blank=True)
    activo = models.BooleanField(default=True)

    class Meta:
        db_table = 'mecanico'

    def __str__(self):
        return self.nombre


class OrdenServicio(models.Model):
    RECIBIDA           = 'RECIBIDA'
    EN_DIAGNOSTICO     = 'EN_DIAGNOSTICO'
    COTIZADA           = 'COTIZADA'
    EN_EJECUCION       = 'EN_EJECUCION'
    LISTA              = 'LISTA'
    ENTREGADA          = 'ENTREGADA'
    CERRADA_SIN_SERVICIO = 'CERRADA_SIN_SERVICIO'

    ESTADOS = [
        (RECIBIDA,           'Recibida'),
        (EN_DIAGNOSTICO,     'En diagnóstico'),
        (COTIZADA,           'Cotizada'),
        (EN_EJECUCION,       'En ejecución'),
        (LISTA,              'Lista'),
        (ENTREGADA,          'Entregada'),
        (CERRADA_SIN_SERVICIO, 'Cerrada sin servicio'),
    ]

    numero_orden        = models.CharField(max_length=15, unique=True)
    cliente             = models.ForeignKey(Cliente,  null=True, blank=True, on_delete=models.SET_NULL)
    vehiculo            = models.ForeignKey(Vehiculo, null=True, blank=True, on_delete=models.SET_NULL)
    mecanico            = models.ForeignKey(Mecanico, null=True, blank=True, on_delete=models.SET_NULL)
    estado              = models.CharField(max_length=25, choices=ESTADOS, default=RECIBIDA)
    descripcion_problema = models.TextField(max_length=500, blank=True)
    fecha_actualizacion = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'orden_servicio'
        ordering = ['-fecha_actualizacion']

    def __str__(self):
        return f"[{self.id}] {self.numero_orden}"

    def save(self, *args, **kwargs):
        if not self.pk:
            ultima = OrdenServicio.objects.order_by('-id').first()
            n = (int(ultima.numero_orden.split('-')[1]) + 1) if ultima else 1
            self.numero_orden = f'ORD-{n:04d}'
        super().save(*args, **kwargs)
