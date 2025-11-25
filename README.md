# Bridge Odoo API

API REST para integrar WordPress/Automator con Odoo, permitiendo crear leads automáticamente desde formularios web.

## 📋 Requisitos Previos

- **Python 3.9 o superior**
- **pip** (gestor de paquetes de Python)
- **Git** (para clonar el repositorio)
- **Cuenta de Odoo** con credenciales de acceso

Para verificar que tienes Python instalado:
```bash
python3 --version  # macOS/Linux
python --version    # Windows
```

## 🚀 Inicio Rápido

### 1. Clonar el Repositorio

```bash
git clone <url-del-repositorio>
cd bridget-odoo
```

### 2. Crear el Entorno Virtual

**En macOS/Linux:**
```bash
python3 -m venv venv
```

**En Windows:**
```bash
python -m venv venv
```

### 3. Activar el Entorno Virtual

**En macOS/Linux:**
```bash
source venv/bin/activate
```

**En Windows:**
```bash
venv\Scripts\activate
```

### 4. Instalar las Dependencias

```bash
pip install -r requirements.txt
```

Esto instalará:
- `fastapi` - Framework web para la API
- `uvicorn` - Servidor ASGI para ejecutar FastAPI
- `pydantic` - Validación de datos
- `python-dotenv` - Manejo de variables de entorno
- `email-validator` - Validación de emails
- `requests` - Cliente HTTP para conexión con Odoo

### 5. Configurar Variables de Entorno

Crea un archivo `.env` en la raíz del proyecto:

```bash
touch .env  # En macOS/Linux
# o crea el archivo manualmente en Windows
```

Edita el archivo `.env` y agrega tus credenciales de Odoo:

```env
ODOO_URL=https://tu-instancia.odoo.com
ODOO_DB=nombre_base_datos
ODOO_USERNAME=tu_usuario
ODOO_PASSWORD=tu_api_key_o_contraseña
```

**Nota:** Si usas Odoo.com, usa una API key como contraseña. Puedes generarla en: `Configuración > Usuarios y Compañías > Usuarios > API Keys`

### 6. Ejecutar el Servidor

**Modo desarrollo (con recarga automática):**
```bash
uvicorn app.main:app --reload
```

**Modo producción:**
```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

El servidor estará disponible en: `http://127.0.0.1:8000`

### 7. Verificar que Funciona

Abre tu navegador y visita:
- **API:** `http://127.0.0.1:8000`
- **Documentación Swagger:** `http://127.0.0.1:8000/docs`
- **Documentación ReDoc:** `http://127.0.0.1:8000/redoc`
- **Health Check:** `http://127.0.0.1:8000/api/leads/health`

### 8. Desactivar el Entorno Virtual (cuando termines)

Cuando termines de trabajar, puedes desactivar el entorno virtual:

```bash
deactivate
```

**Nota:** Cada vez que quieras trabajar en el proyecto, recuerda activar el entorno virtual con `source venv/bin/activate` (macOS/Linux) o `venv\Scripts\activate` (Windows).

## 📮 Uso con Postman

### Configuración Base

- **Base URL:** `http://127.0.0.1:8000`
- **Content-Type:** `application/json`

### Endpoints Disponibles

#### 1. **GET /** - Verificar que la API funciona

**Configuración:**
- **Método:** `GET`
- **URL:** `http://127.0.0.1:8000/`
- **Headers:** (ninguno necesario)
- **Body:** (ninguno)

**Respuesta esperada:**
```json
{
  "message": "Bridge ODOO is running",
  "version": "1.0.0",
  "docs": "/docs"
}
```

---

#### 2. **GET /api/leads/health** - Health Check

**Configuración:**
- **Método:** `GET`
- **URL:** `http://127.0.0.1:8000/api/leads/health`
- **Headers:** (ninguno necesario)
- **Body:** (ninguno)

**Respuesta esperada:**
```json
{
  "status": "ok",
  "message": "Conexión con Odoo establecida correctamente"
}
```

---

#### 3. **POST /api/leads/** - Crear un Lead

**Configuración:**
- **Método:** `POST`
- **URL:** `http://127.0.0.1:8000/api/leads/`
- **Headers:**
  - `Content-Type: application/json`
- **Body:** JSON (raw)

### 📋 Campos Soportados

La API soporta múltiples nombres de campos para compatibilidad con WordPress/Automator:

| Campo en JSON | Campo Alternativo | Descripción | Requerido |
|--------------|-------------------|-------------|-----------|
| `email` | `email_from` | Email del contacto | ✅ Sí |
| `partner_id` | `nombre`, `name` | Nombre del contacto | ✅ Sí |
| `phone` | `telefono`, `contacto` | Teléfono | ❌ No |
| `city` | - | Ciudad (puede incluir coma: "Quito,Pichincha") | ❌ No |
| `country_id` | - | País (nombre o código). Si está vacío, usa "Ecuador" por defecto | ❌ No |
| `partner_name` | `empresa` | Nombre de la empresa | ❌ No |
| `actividad` | - | Actividad/Industria | ❌ No |
| `tipo_contacto` | `tipo` | Tipo de contacto preferido | ❌ No |
| `website` | `pagina` | Sitio web | ❌ No |
| `description` | `message`, `comments` | Descripción/Mensaje | ❌ No |
| `source_id` | - | ID fuente de marketing | ❌ No |
| `medium_id` | - | ID medio de marketing | ❌ No |
| `campaign_id` | - | ID campaña de marketing | ❌ No |
| `team_id` | - | ID del equipo de ventas | ❌ No |
| `user_id` | - | ID del vendedor asignado | ❌ No |
| `custom_fields` | - | Campos personalizados (dict) | ❌ No |

### 📝 Ejemplos de Body JSON

#### Ejemplo 1: Datos Completos (Ecuador)

```json
{
  "email": "juan.perez@example.com",
  "partner_id": "Juan Pérez",
  "phone": "+593 99 123 4567",
  "city": "Quito,Pichincha",
  "country_id": "Ecuador",
  "partner_name": "Mi Empresa S.A.",
  "actividad": "Tecnología",
  "tipo_contacto": "email",
  "website": "https://www.miempresa.com",
  "description": "Interesado en nuestros servicios"
}
```

**Nota:** El campo `city` puede venir como `"Quito,Pichincha"` (ciudad y provincia separadas por coma) o solo `"Quito"` o `"Pichincha"`. El sistema buscará ambas partes.

#### Ejemplo 2: Sin country_id (usa Ecuador por defecto)

```json
{
  "email": "maria.garcia@example.com",
  "nombre": "María García",
  "telefono": "+593 98 765 4321",
  "city": "Guayaquil",
  "empresa": "Tech Solutions S.A.",
  "actividad": "Software",
  "tipo": "Teléfono",
  "pagina": "https://techsolutions.com",
  "message": "Quiero más información"
}
```

**Nota:** Como `country_id` no está presente, el sistema usará automáticamente **"Ecuador"** como país por defecto.

#### Ejemplo 3: Datos Mínimos (Solo Campos Requeridos)

```json
{
  "email": "carlos.lopez@example.com",
  "partner_id": "Carlos López"
}
```

**Nota:** Aunque no se especifique `country_id`, el sistema asignará automáticamente **"Ecuador"** al partner y al lead.

#### Ejemplo 4: Con Campos Personalizados (Ecuador)

```json
{
  "email": "ana.martinez@example.com",
  "partner_id": "Ana Martínez",
  "phone": "+593 97 654 3210",
  "city": "Cuenca,Azuay",
  "country_id": "Ecuador",
  "partner_name": "Marketing Pro",
  "actividad": "Marketing Digital",
  "custom_fields": {
    "x_custom_field": "valor personalizado",
    "source_id": 1,
    "medium_id": 2
  }
}
```

**Nota:** El campo `city` puede incluir ciudad y provincia separadas por coma. El sistema buscará ambas partes para asignar el vendedor correcto.

### ✅ Respuesta Exitosa

**Status Code:** `201 Created`

```json
{
  "success": true,
  "lead_id": 2460,
  "partner_id": 10791,
  "message": "Lead creado exitosamente en Odoo"
}
```

### ❌ Respuesta de Error

**Status Code:** `400 Bad Request` o `500 Internal Server Error`

```json
{
  "detail": "Error al crear lead: [mensaje de error]"
}
```

## 🎯 Características Automáticas

### 1. **Nombre del Lead**
Se crea automáticamente como: `"Nombre Contacto - Nombre Empresa"`

Ejemplo: `"Juan Pérez - Mi Empresa S.L."`

### 2. **Asignación de Equipo**
- Se asigna automáticamente al equipo de ventas (no técnicos)
- Busca primero "Sales", luego "Ventas", luego cualquier equipo no técnico

### 3. **Asignación de Vendedor por Ciudad**
- Si la ciudad tiene un vendedor asignado en `config/ciudad_vendedor.py`, se asigna automáticamente
- Soporta ciudades separadas por coma: `"Quito,Pichincha"` → busca ambas partes
- También funciona con ciudades o provincias individuales: `"Quito"` o `"Pichincha"`
- Prioridad: `user_id` explícito > ciudad > país > sin asignar

### 4. **Búsqueda de País**
- Busca el país por nombre o código (ej: "Ecuador", "EC", "ECU")
- Asigna el `country_id` correcto al lead y al partner
- **Valor por defecto:** Si `country_id` está vacío o no se proporciona, se usa **"Ecuador"** automáticamente

### 5. **Idioma**
- Todos los registros se crean con idioma español (`es_ES`) por defecto

## 📦 Importar Colección de Postman

1. **Abre Postman**
2. **Click en "Import"** (arriba a la izquierda)
3. **Selecciona el archivo:** `postman_collection.json`
4. **Ya tendrás todos los endpoints listos para probar**

## 🔧 Configuración Avanzada

### Asignar Vendedores por Ciudad

Edita `config/ciudad_vendedor.py`:

**Configuración actual:** El sistema está configurado específicamente para **Ecuador**, incluyendo todas las provincias y capitales del país.

```python
CIUDAD_VENDEDOR_MAP = {
    # Ecuador - Provincias y Capitales
    'Quito': 39,              # Capital de Pichincha
    'Pichincha': 39,          # Provincia
    'Cuenca': 39,             # Capital de Azuay
    'Azuay': 39,              # Provincia
    'Guayaquil': 39,          # Capital de Guayas
    'Guayas': 39,             # Provincia
    # ... todas las provincias y capitales de Ecuador
}

PAIS_VENDEDOR_MAP = {
    'Ecuador': 39,            # País por defecto
    'EC': 39,
}
```

**Características:**
- ✅ Soporta ciudades separadas por coma: `"Quito,Pichincha"` → busca ambas partes
- ✅ Funciona con ciudades o provincias individuales: `"Quito"` o `"Pichincha"`
- ✅ Búsqueda case-insensitive (no importa mayúsculas/minúsculas)
- ✅ Ecuador es el país por defecto si no se especifica `country_id`

### Valores de Tipo de Contacto

Los valores válidos para `tipo_contacto` son:
- `"email"`
- `"llamada"`
- `"whatsapp"`
- `"videocall"`
- `"cualquier medio"`

También acepta variantes como: `"correo"`, `"telefono"`, `"videollamada"`, etc.

## 📚 Documentación Interactiva

FastAPI genera documentación automática:

- **Swagger UI:** `http://127.0.0.1:8000/docs`
- **ReDoc:** `http://127.0.0.1:8000/redoc`

Puedes probar los endpoints directamente desde el navegador.

## 🐛 Troubleshooting

### Error: "Variables de entorno faltantes"
- Verifica que el archivo `.env` exista en la raíz del proyecto
- Verifica que todas las variables estén configuradas

### Error: "Error de autenticación en Odoo"
- Verifica las credenciales en `.env`
- Si usas Odoo.com, usa una API key como contraseña
- Verifica que el usuario tenga permisos en la base de datos

### Error: "No se puede conectar a Odoo"
- Verifica que la URL sea correcta
- Verifica que Odoo esté accesible
- Verifica que no haya firewall bloqueando la conexión

### El país no se asigna
- Si `country_id` está vacío, el sistema usa automáticamente **"Ecuador"** como valor por defecto
- Verifica que el nombre del país coincida con cómo está en Odoo (si especificas uno diferente)
- Revisa los logs del servidor para ver mensajes de debug
- El sistema busca por: código de 2 letras → código de 3 letras → nombre

### La actividad no se asigna
- Verifica que la industria exista en Odoo
- Si no existe, se guardará como campo personalizado `x_actividad` (debe existir en Odoo)

## 📞 Soporte

Para más información, revisa:
- Los logs del servidor para mensajes de debug
- La documentación interactiva en `/docs`
- Los archivos de configuración en `config/`

## 🔒 Seguridad

- ✅ Las credenciales se leen desde variables de entorno (`.env`)
- ✅ No hay valores por defecto hardcodeados
- ✅ El archivo `.env` debe estar en `.gitignore`
- ⚠️ Nunca subas el archivo `.env` al repositorio

