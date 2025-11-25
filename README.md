# Bridge Odoo API

API REST para integrar WordPress/Automator con Odoo, permitiendo crear leads automáticamente desde formularios web.

## 🚀 Inicio Rápido

### 1. Configuración

1. **Crea un archivo `.env` en la raíz del proyecto:**

```env
ODOO_URL=https://tu-instancia.odoo.com
ODOO_DB=nombre_base_datos
ODOO_USERNAME=tu_usuario
ODOO_PASSWORD=tu_api_key_o_contraseña
```

2. **Instala las dependencias:**

```bash
source venv/bin/activate
pip install -r requirements.txt
```

3. **Inicia el servidor:**

```bash
uvicorn app.main:app --reload
```

El servidor estará disponible en: `http://127.0.0.1:8000`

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
| `city` | - | Ciudad | ❌ No |
| `country_id` | - | País (nombre o código) | ❌ No |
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

#### Ejemplo 1: Datos Completos

```json
{
  "email": "juan.perez@example.com",
  "partner_id": "Juan Pérez",
  "phone": "+34 123 456 789",
  "city": "Madrid",
  "country_id": "España",
  "partner_name": "Mi Empresa S.L.",
  "actividad": "Tecnología",
  "tipo_contacto": "email",
  "website": "https://www.miempresa.com",
  "description": "Interesado en nuestros servicios"
}
```

#### Ejemplo 2: Con Nombres Alternativos (WordPress/Automator)

```json
{
  "email": "maria.garcia@example.com",
  "nombre": "María García",
  "telefono": "612345678",
  "city": "Barcelona",
  "country_id": "España",
  "empresa": "Tech Solutions S.L.",
  "actividad": "Software",
  "tipo": "Teléfono",
  "pagina": "https://techsolutions.com",
  "message": "Quiero más información"
}
```

#### Ejemplo 3: Datos Mínimos (Solo Campos Requeridos)

```json
{
  "email": "carlos.lopez@example.com",
  "partner_id": "Carlos López"
}
```

#### Ejemplo 4: Con Campos Personalizados

```json
{
  "email": "ana.martinez@example.com",
  "partner_id": "Ana Martínez",
  "phone": "655443322",
  "city": "Sevilla",
  "country_id": "España",
  "partner_name": "Marketing Pro",
  "actividad": "Marketing Digital",
  "custom_fields": {
    "x_custom_field": "valor personalizado",
    "source_id": 1,
    "medium_id": 2
  }
}
```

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
- Prioridad: `user_id` explícito > ciudad > sin asignar

### 4. **Búsqueda de País**
- Busca el país por nombre o código
- Asigna el `country_id` correcto al lead y al partner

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

```python
CIUDAD_VENDEDOR_MAP = {
    'Madrid': 39,        # Vendedor ID 39 recibirá leads de Madrid
    'Barcelona': None,   # Sin asignar
    'Quito': 39,         # Vendedor ID 39 recibirá leads de Quito
    # ... más ciudades
}
```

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
- Verifica que el nombre del país coincida con cómo está en Odoo
- Revisa los logs del servidor para ver mensajes de debug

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

