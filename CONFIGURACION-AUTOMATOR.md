# 📋 Configuración para WordPress Automator

## 🔗 URL del Webhook

```
https://TU_URL_NGROK.ngrok-free.app/api/leads/
```

**Método:** `POST`  
**Content-Type:** `application/json`

---

## 📝 JSON Completo Recomendado

```json
{
  "email": "{{1564:ELEMFORM:b5fa79a|email}}",
  "partner_id": "{{1564:ELEMFORM:b5fa79a|name}}",
  "phone": "{{1564:ELEMFORM:b5fa79a|telefono}}",
  "city": "{{1564:ELEMFORM:b5fa79a|city}}",
  "country_id": "{{1564:ELEMFORM:b5fa79a|country}}",
  "partner_name": "{{1564:ELEMFORM:b5fa79a|company}}",
  "actividad": "{{1564:ELEMFORM:b5fa79a|field_c9be695}}",
  "tipo_contacto": "{{1564:ELEMFORM:b5fa79a|where}}",
  "website": "{{site_url}}",
  "description": "{{1564:ELEMFORM:b5fa79a|message}}"
}
```

---

## 📋 Campos Disponibles

### ✅ Campos Requeridos
- `email` - Email del contacto (requerido)

### 📌 Campos Opcionales pero Recomendados
- `partner_id` - Nombre del contacto
- `phone` - Teléfono
- `city` - Ciudad
- `country_id` - País (nombre o código: "España", "ES", "Spain")
- `partner_name` - Nombre de la empresa
- `actividad` - Actividad económica
- `tipo_contacto` - Forma de contacto preferida
- `website` - Página web
- `description` - Mensaje/descripción

---

## 🎯 Mapeo de Campos Alternativos

El código acepta múltiples nombres para los mismos campos:

| Campo Principal | Alternativos Aceptados |
|----------------|----------------------|
| `email` | `email_from` |
| `partner_id` | `nombre`, `name` |
| `phone` | `telefono`, `contacto` |
| `partner_name` | `empresa` |
| `description` | `message`, `comments` |
| `website` | `pagina` |
| `tipo_contacto` | `tipo` |

---

## 🌍 Campo `country_id`

**Importante:** Si tienes un campo de país en tu formulario, agrégalo como `country_id`.

El código acepta:
- **Nombre del país:** "España", "Ecuador", "Colombia"
- **Código de 2 letras:** "ES", "EC", "CO"
- **Código de 3 letras:** "ESP", "ECU", "COL"

Ejemplo en Automator:
```json
"country_id": "{{1564:ELEMFORM:b5fa79a|country}}"
```

---

## 📞 Campo `tipo_contacto`

Valores aceptados:
- `email` / `correo` / `correo electrónico` → se mapea a `email`
- `llamada` / `telefono` / `teléfono` → se mapea a `llamada`
- `whatsapp` → se mapea a `whatsapp`
- `videocall` / `videollamada` → se mapea a `videocall`
- `cualquier medio` / `cualquiera` → se mapea a `cualquier medio`

Si el valor de `where` en tu formulario no coincide, el código intentará mapearlo automáticamente.

---

## ✅ Tu JSON Actual (Mejorado)

```json
{
  "email": "{{1564:ELEMFORM:b5fa79a|email}}",
  "partner_id": "{{1564:ELEMFORM:b5fa79a|name}}",
  "phone": "{{1564:ELEMFORM:b5fa79a|telefono}}",
  "city": "{{1564:ELEMFORM:b5fa79a|city}}",
  "country_id": "{{1564:ELEMFORM:b5fa79a|country}}",
  "partner_name": "{{1564:ELEMFORM:b5fa79a|company}}",
  "actividad": "{{1564:ELEMFORM:b5fa79a|field_c9be695}}",
  "tipo_contacto": "{{1564:ELEMFORM:b5fa79a|where}}",
  "website": "{{site_url}}"
}
```

**Nota:** Agrega `country_id` si tienes un campo de país en tu formulario.

---

## 🧪 Probar el Webhook

### Desde la Terminal (con curl):

```bash
curl -X POST https://TU_URL_NGROK.ngrok-free.app/api/leads/ \
  -H "Content-Type: application/json" \
  -d '{
    "email": "test@example.com",
    "partner_id": "Juan Pérez",
    "phone": "+34 123 456 789",
    "city": "Madrid",
    "country_id": "España",
    "partner_name": "Mi Empresa S.L.",
    "actividad": "Tecnología",
    "tipo_contacto": "email"
  }'
```

### Respuesta Esperada:

```json
{
  "success": true,
  "lead_id": 1234,
  "partner_id": 5678,
  "message": "Lead creado exitosamente en Odoo"
}
```

---

## ⚠️ Solución de Problemas

### Error: "Method Not Allowed"
- Verifica que el método sea **POST** (no GET)
- Verifica que la URL termine en `/api/leads/` (con la barra final)

### Error: "El email es requerido"
- Asegúrate de que el campo `email` esté presente en el JSON
- Verifica que la variable de Automator esté correctamente configurada

### Error: "No se pudo encontrar el país"
- Verifica que `country_id` tenga un valor válido
- Prueba con el nombre completo del país: "España" en lugar de "ES"

---

## 📊 Monitoreo

Mientras ngrok está corriendo, puedes ver todas las peticiones en:
```
http://127.0.0.1:4040
```

Esto te mostrará:
- Todas las peticiones HTTP recibidas
- Headers y body de cada petición
- Respuestas del servidor
- Errores si los hay

---

## ✅ Checklist

- [ ] ngrok está corriendo y muestra una URL pública
- [ ] El servidor FastAPI está corriendo en `http://127.0.0.1:8000`
- [ ] La URL en Automator es: `https://TU_URL.ngrok-free.app/api/leads/`
- [ ] El método está configurado como **POST**
- [ ] Content-Type está configurado como `application/json`
- [ ] El JSON incluye al menos el campo `email`
- [ ] Si tienes campo de país, está mapeado como `country_id`

¡Listo! 🎉

