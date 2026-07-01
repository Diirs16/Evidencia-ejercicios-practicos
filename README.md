Pasos de Instalación
Paso 1 — Abrir XAMPP y encender MySQL
Abre el panel de control de XAMPP y haz clic en Start para el servicio MySQL.

Paso 2 — Instalar dependencias
pip install "django==4.2" mysqlclient

Paso 3 — Crear la base de datos
En MySQL (phpMyAdmin o terminal), ejecutar:
CREATE DATABASE IF NOT EXISTS tallerexpress
  CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

Paso 4 — Crear las migraciones de la app
python manage.py makemigrations ordenes

Paso 5 — Aplicar migraciones (crear las tablas)
python manage.py migrate

Paso 6 — Cargar 100 registros de prueba
python manage.py seed

Paso 7 — Crear usuario administrador
python manage.py shell -c "from django.contrib.auth.models import User; User.objects.create_superuser('admin', 'correo@ejemplo.com', 'Admin1234!')"

Paso 8 — Iniciar el servidor
python manage.py runserver

Paso 9 — Abrir en el navegador
•	Aplicación principal: http://127.0.0.1:8000
•	Panel administrativo: http://127.0.0.1:8000/admin
