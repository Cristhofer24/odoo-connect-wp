# 🐳 Guía de Docker para Bridge Odoo API

Esta guía te ayudará a ejecutar la aplicación Bridge Odoo API usando Docker y Docker Compose.

## 📋 Requisitos Previos

- **Docker** instalado ([Descargar Docker](https://www.docker.com/get-started))
- **Docker Compose** instalado (viene incluido con Docker Desktop)
- Archivo `.env` configurado con tus credenciales de Odoo

## 🚀 Inicio Rápido

### 1. Configurar Variables de Entorno

Asegúrate de tener un archivo `.env` en la raíz del proyecto con las siguientes variables:

```env
ODOO_URL=https://tu-instancia.odoo.com
ODOO_DB=nombre_base_datos
ODOO_USERNAME=tu_usuario
ODOO_PASSWORD=tu_api_key_o_contraseña
API_TITLE=Bridge Odoo API
API_VERSION=1.0.0
```

### 2. Construir y Ejecutar con Docker Compose

```bash
# Construir la imagen y levantar el contenedor
docker-compose up -d

# Ver los logs
docker-compose logs -f

# Detener el contenedor
docker-compose down
```

### 3. Verificar que Funciona

Una vez que el contenedor esté ejecutándose, puedes verificar:

- **API:** http://localhost:8000
- **Documentación Swagger:** http://localhost:8000/docs
- **Health Check:** http://localhost:8000/api/leads/health

## 📝 Comandos Útiles

### Construir la Imagen

```bash
# Construir la imagen
docker-compose build

# Reconstruir sin usar caché
docker-compose build --no-cache
```

### Gestionar el Contenedor

```bash
# Iniciar el contenedor
docker-compose up -d

# Detener el contenedor
docker-compose down

# Reiniciar el contenedor
docker-compose restart

# Ver el estado
docker-compose ps

# Ver los logs en tiempo real
docker-compose logs -f bridge-odoo

# Ver los últimos 100 logs
docker-compose logs --tail=100 bridge-odoo
```

### Ejecutar Comandos Dentro del Contenedor

```bash
# Abrir una shell en el contenedor
docker-compose exec bridge-odoo /bin/bash

# Ejecutar un comando específico
docker-compose exec bridge-odoo python -c "print('Hello from container')"
```

### Limpiar

```bash
# Detener y eliminar contenedores, redes
docker-compose down

# Eliminar también los volúmenes (si los hay)
docker-compose down -v

# Eliminar la imagen
docker rmi bridget-odoo-bridge-odoo
```

## 🔧 Modo Desarrollo

Si quieres que los cambios en el código se reflejen automáticamente (hot reload), puedes descomentar las líneas de `volumes` en `docker-compose.yml`:

```yaml
volumes:
  - ./app:/app/app
  - ./config:/app/config
  - ./models:/app/models
  - ./routers:/app/routers
  - ./services:/app/services
```

Y cambiar el comando en el Dockerfile para usar `--reload`:

```dockerfile
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]
```

**Nota:** El modo desarrollo con volúmenes montados puede ser más lento. Para producción, mantén los volúmenes comentados.

## 🏗️ Construir Solo el Dockerfile

Si prefieres construir y ejecutar solo con Docker (sin Docker Compose):

```bash
# Construir la imagen
docker build -t bridge-odoo-api .

# Ejecutar el contenedor
docker run -d \
  --name bridge-odoo-api \
  -p 8000:8000 \
  --env-file .env \
  bridge-odoo-api

# Ver los logs
docker logs -f bridge-odoo-api

# Detener el contenedor
docker stop bridge-odoo-api

# Eliminar el contenedor
docker rm bridge-odoo-api
```

## 🔍 Troubleshooting

### El contenedor no inicia

```bash
# Ver los logs para identificar el error
docker-compose logs bridge-odoo

# Verificar que el archivo .env existe y tiene las variables correctas
cat .env
```

### Error de conexión a Odoo

- Verifica que las variables de entorno en `.env` sean correctas
- Verifica que Odoo esté accesible desde el contenedor
- Revisa los logs: `docker-compose logs bridge-odoo`

### El puerto 8000 ya está en uso

Cambia el puerto en `docker-compose.yml`:

```yaml
ports:
  - "8001:8000"  # Cambia 8000 por 8001 (o cualquier otro puerto disponible)
```

### Reconstruir después de cambios en requirements.txt

```bash
# Reconstruir la imagen
docker-compose build --no-cache

# Reiniciar el contenedor
docker-compose up -d
```

## 📊 Health Check

El contenedor incluye un health check que verifica cada 30 segundos que la API esté respondiendo. Puedes verificar el estado con:

```bash
docker-compose ps
```

Verás un estado `healthy` cuando todo esté funcionando correctamente.

## 🔒 Seguridad

- ✅ La aplicación se ejecuta como usuario no root (`appuser`)
- ✅ Las credenciales se cargan desde `.env` (no hardcodeadas)
- ✅ El archivo `.env` está en `.dockerignore` (no se copia a la imagen)
- ⚠️ **Nunca subas el archivo `.env` al repositorio**

## 📦 Estructura de Archivos Docker

```
bridget-odoo/
├── Dockerfile              # Definición de la imagen Docker
├── docker-compose.yml      # Configuración de Docker Compose
├── .dockerignore           # Archivos a ignorar en el build
└── .env                    # Variables de entorno (no se sube al repo)
```

## 🎯 Próximos Pasos

1. Configura tu archivo `.env` con las credenciales de Odoo
2. Ejecuta `docker-compose up -d`
3. Verifica que la API esté funcionando en http://localhost:8000
4. Prueba los endpoints desde la documentación en http://localhost:8000/docs

¡Listo! Tu aplicación Bridge Odoo API está ejecutándose en Docker. 🚀

