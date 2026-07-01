import random
from django.core.management.base import BaseCommand
from ordenes.models import Cliente, Vehiculo, Mecanico, OrdenServicio

NOMBRES = [
    'Carlos Ramírez','Ana Gómez','Luis Martínez','María Torres','Jorge Herrera',
    'Laura Díaz','Andrés López','Patricia Morales','Ricardo Castro','Sandra Vargas',
    'Felipe Jiménez','Claudia Rojas','Hernán Muñoz','Isabel Peña','Camilo Ríos',
    'Natalia Medina','Sebastián Cruz','Valentina Ortiz','Diego Guerrero','Juliana Soto',
]

MARCAS = ['Chevrolet','Toyota','Mazda','Renault','Ford','Volkswagen','Kia','Hyundai','Nissan','Honda']

LETRAS = 'ABCDEFGHJKLMNPQRSTUVWXYZ'

ESPECIALIDADES = [
    'Frenos','Motor','Suspensión','Electricidad','Transmisión','Aire acondicionado','Carrocería',
]

ESTADOS = [s[0] for s in OrdenServicio.ESTADOS]


def placa_aleatoria(usadas):
    while True:
        p = ''.join(random.choices(LETRAS, k=3)) + ''.join(random.choices('0123456789', k=3))
        if p not in usadas:
            usadas.add(p)
            return p


def cedula_aleatoria(usadas):
    while True:
        c = str(random.randint(10000000, 1099999999))
        if c not in usadas:
            usadas.add(c)
            return c


class Command(BaseCommand):
    help = 'Crea 100 registros de prueba: clientes, vehículos, mecánicos y órdenes de servicio.'

    def handle(self, *args, **options):
        self.stdout.write('Limpiando datos existentes...')
        OrdenServicio.objects.all().delete()
        Vehiculo.objects.all().delete()
        Cliente.objects.all().delete()
        Mecanico.objects.all().delete()

        cedulas_usadas = set()
        placas_usadas = set()

        self.stdout.write('Creando clientes y vehículos...')
        clientes = []
        for i in range(20):
            nombre = NOMBRES[i % len(NOMBRES)]
            c = Cliente.objects.create(
                cedula=cedula_aleatoria(cedulas_usadas),
                nombre=nombre,
                telefono=str(random.randint(3000000000, 3219999999)),
            )
            clientes.append(c)

        vehiculos = []
        for c in clientes:
            for _ in range(random.randint(1, 4)):
                v = Vehiculo.objects.create(
                    placa=placa_aleatoria(placas_usadas),
                    marca=random.choice(MARCAS),
                    modelo=str(random.randint(2000, 2024)),
                    cliente=c,
                )
                vehiculos.append(v)

        self.stdout.write('Creando mecánicos...')
        mecanicos = []
        for i in range(8):
            m = Mecanico.objects.create(
                nombre=f'Mecánico {i+1}',
                especialidad=random.choice(ESPECIALIDADES),
                activo=random.choice([True, True, True, False]),
            )
            mecanicos.append(m)

        self.stdout.write('Creando 100 órdenes de servicio...')
        for _ in range(100):
            v = random.choice(vehiculos)
            orden = OrdenServicio(
                cliente=v.cliente,
                vehiculo=v,
                mecanico=random.choice(mecanicos),
                estado=random.choice(ESTADOS),
                descripcion_problema=random.choice([
                    'Falla en el sistema de frenos.',
                    'Motor con ruido anormal.',
                    'Revisión general del vehículo.',
                    'Cambio de aceite y filtros.',
                    'Sistema eléctrico con cortocircuito.',
                    'Suspensión delantera deteriorada.',
                    'Aire acondicionado sin frío.',
                    'Transmisión automática deslizante.',
                    'Carrocería con golpe lateral.',
                    'Luces delanteras dañadas.',
                ]),
            )
            orden.save()

        self.stdout.write(self.style.SUCCESS(
            f'Listo: {Cliente.objects.count()} clientes, {Vehiculo.objects.count()} vehículos, '
            f'{Mecanico.objects.count()} mecánicos, {OrdenServicio.objects.count()} órdenes.'
        ))
