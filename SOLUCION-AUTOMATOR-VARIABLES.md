# 🔧 Solución: Variables de Automator No Procesadas

## ❌ Problema

Automator está enviando las variables sin procesar:
```json
{
  "email": "{{1564:ELEMFORM:b5fa79a|email}}"
}
```

En lugar del valor real:
```json
{
  "email": "usuario@example.com"
}
```

---

## ✅ Solución 1: Configurar Automator Correctamente

### Paso 1: Verificar el Tipo de Campo en Automator

En Automator, cuando configuras el webhook:

1. **Asegúrate de usar el campo correcto:**
   - No uses: `{{1564:ELEMFORM:b5fa79a|email}}`
   - Usa el selector de campos de Automator (el botón que muestra los campos disponibles)

2. **Cómo seleccionar campos correctamente:**
   - Haz clic en el campo donde quieres insertar la variable
   - Haz clic en el botón de "Insertar variable" o "Tokens"
   - Selecciona el campo del formulario desde la lista
   - Automator debería insertar algo como: `{{form_field_email}}` o similar

### Paso 2: Verificar el Formato del Body

En Automator, cuando configuras el webhook:

1. **Tipo de Body:** Debe ser `JSON`
2. **No uses texto plano** - usa el editor JSON de Automator
3. **Usa el selector de variables** - no escribas las variables manualmente

### Paso 3: Formato Correcto en Automator

```json
{
  "email": "{{form_field_email}}",
  "partner_id": "{{form_field_name}}",
  "phone": "{{form_field_telefono}}",
  "city": "{{form_field_city}}",
  "country_id": "{{form_field_country}}",
  "partner_name": "{{form_field_company}}",
  "actividad": "{{form_field_actividad}}",
  "tipo_contacto": "{{form_field_where}}",
  "website": "{{site_url}}"
}
```

**Nota:** Los nombres exactos de las variables dependen de cómo Automator las nombra. Usa el selector de variables para obtener los nombres correctos.

---

## ✅ Solución 2: Usar Form Data en lugar de JSON

Si las variables JSON no funcionan, prueba usar **Form Data**:

1. En Automator, cambia el tipo de body a **Form Data** o **x-www-form-urlencoded**
2. Agrega cada campo como un parámetro separado:
   - Key: `email` → Value: `{{form_field_email}}`
   - Key: `partner_id` → Value: `{{form_field_name}}`
   - etc.

El código Python también acepta Form Data.

---

## ✅ Solución 3: Código Mejorado (Temporal)

He mejorado el código para que sea más tolerante con variables sin procesar, pero **esto es solo una solución temporal**. Lo ideal es configurar Automator correctamente.

---

## 🧪 Probar la Configuración

### Test 1: Verificar que las Variables se Procesan

Antes de enviar a la API, verifica en Automator que las variables muestren valores reales, no las variables sin procesar.

### Test 2: Probar con un Valor Fijo

Temporalmente, reemplaza una variable con un valor fijo para verificar que la API funciona:

```json
{
  "email": "test@example.com",
  "partner_id": "Test User",
  "phone": "123456789",
  "city": "Madrid",
  "country_id": "España"
}
```

Si esto funciona, el problema está en cómo Automator procesa las variables.

---

## 📋 Checklist de Configuración en Automator

- [ ] El trigger está configurado correctamente (formulario enviado)
- [ ] El tipo de body es **JSON** (no texto plano)
- [ ] Las variables se insertaron usando el selector de Automator (no escritas manualmente)
- [ ] Las variables muestran valores reales en la vista previa de Automator
- [ ] La URL del webhook es correcta: `https://TU_URL.ngrok-free.app/api/leads/`
- [ ] El método es **POST**
- [ ] Content-Type es `application/json`

---

## 🔍 Cómo Verificar las Variables en Automator

1. En la acción del webhook, busca el botón de "Vista previa" o "Preview"
2. Deberías ver los valores reales, no las variables sin procesar
3. Si ves `{{1564:ELEMFORM:b5fa79a|email}}`, las variables no están configuradas correctamente

---

## 💡 Tip: Usar el Selector de Campos de Automator

En lugar de escribir manualmente:
```
{{1564:ELEMFORM:b5fa79a|email}}
```

Usa el selector de Automator:
1. Haz clic en el campo donde quieres la variable
2. Busca el botón de "Insertar token" o "Variables"
3. Selecciona el campo del formulario desde la lista
4. Automator insertará la variable correcta automáticamente

---

## 🆘 Si Nada Funciona

Si después de todo esto las variables siguen sin procesarse:

1. **Verifica la versión de Automator** - asegúrate de tener la última versión
2. **Contacta el soporte de Automator** - puede ser un bug
3. **Usa Form Data** como alternativa temporal
4. **Considera usar otro plugin** como WP Webhooks o similar

---

## ✅ Configuración Final Recomendada

**URL:**
```
https://TU_URL.ngrok-free.app/api/leads/
```

**Método:** POST

**Headers:**
```
Content-Type: application/json
```

**Body (JSON):**
```json
{
  "email": "[Usa el selector de variables de Automator para email]",
  "partner_id": "[Usa el selector de variables de Automator para name]",
  "phone": "[Usa el selector de variables de Automator para telefono]",
  "city": "[Usa el selector de variables de Automator para city]",
  "country_id": "[Usa el selector de variables de Automator para country]",
  "partner_name": "[Usa el selector de variables de Automator para company]",
  "actividad": "[Usa el selector de variables de Automator para actividad]",
  "tipo_contacto": "[Usa el selector de variables de Automator para where]",
  "website": "{{site_url}}"
}
```

**Importante:** Reemplaza los textos entre corchetes usando el selector de variables de Automator, no los escribas manualmente.

