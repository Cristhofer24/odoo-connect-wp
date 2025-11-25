# 🔐 Solución: Error de Autenticación con Odoo

## ❌ Error Actual

```
Error de autenticación en Odoo. Verifica las credenciales:
  - Base de datos: onescreenlatam-ecuador-master-20328386
  - Usuario: cristhofer.gramal@onescreensolutions.com
  - URL: https://onescreenlatam-ecuador.odoo.com
```

---

## ✅ Soluciones

### Solución 1: Generar Nueva API Key en Odoo

Para Odoo.com, necesitas usar una **API Key** en lugar de tu contraseña normal:

1. **Inicia sesión en Odoo:**
   - Ve a: https://onescreenlatam-ecuador.odoo.com
   - Inicia sesión con tu usuario: `cristhofer.gramal@onescreensolutions.com`

2. **Genera una API Key:**
   - Ve a: **Configuración** (Settings) → **Preferencias** (Preferences)
   - Busca la sección **"API Keys"** o **"Access Rights"**
   - Haz clic en **"Generate API Key"** o **"Crear clave API"**
   - **Copia la API Key** (solo se muestra una vez)

3. **Actualiza el archivo `.env`:**
   ```env
   ODOO_URL=https://onescreenlatam-ecuador.odoo.com
   ODOO_DB=onescreenlatam-ecuador-master-20328386
   ODOO_USERNAME=cristhofer.gramal@onescreensolutions.com
   ODOO_PASSWORD=TU_NUEVA_API_KEY_AQUI
   ```

4. **Reinicia el servidor:**
   ```bash
   # Detén el servidor (Ctrl+C)
   # Vuelve a iniciarlo
   source venv/bin/activate
   uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
   ```

---

### Solución 2: Verificar Permisos del Usuario

1. **Verifica que el usuario tenga permisos:**
   - En Odoo, ve a: **Configuración** → **Usuarios y Compañías** → **Usuarios**
   - Busca tu usuario: `cristhofer.gramal@onescreensolutions.com`
   - Verifica que tenga:
     - ✅ Acceso a la base de datos
     - ✅ Permisos de API/JSON-RPC
     - ✅ Permisos para crear leads

2. **Si no tienes permisos:**
   - Contacta al administrador de Odoo
   - Pide que te otorgue permisos de API

---

### Solución 3: Verificar la Base de Datos

1. **Verifica que la base de datos exista:**
   - El nombre debe ser exacto: `onescreenlatam-ecuador-master-20328386`
   - Verifica en Odoo.com que esta base de datos esté activa

2. **Si la base de datos es diferente:**
   - Actualiza el archivo `.env` con el nombre correcto

---

### Solución 4: Probar con Contraseña Temporal

Si necesitas probar rápidamente:

1. **Cambia temporalmente tu contraseña en Odoo**
2. **Actualiza el `.env` con la nueva contraseña**
3. **Prueba la conexión:**
   ```bash
   python test_auth.py
   ```

---

## 🧪 Probar la Conexión

Después de actualizar las credenciales:

```bash
cd /Users/cristhofereliangramalmillingalle/Documents/bridget-odoo
source venv/bin/activate
python test_auth.py
```

---

## 📝 Verificar el Archivo .env

Asegúrate de que el archivo `.env` tenga el formato correcto:

```env
ODOO_URL=https://onescreenlatam-ecuador.odoo.com
ODOO_DB=onescreenlatam-ecuador-master-20328386
ODOO_USERNAME=cristhofer.gramal@onescreensolutions.com
ODOO_PASSWORD=tu_api_key_o_contraseña_aqui
```

**Importante:**
- No uses comillas alrededor de los valores
- No dejes espacios antes o después del `=`
- La contraseña/API key debe estar en una sola línea

---

## 🔑 Obtener API Key en Odoo.com

### Método 1: Desde Preferencias

1. Inicia sesión en Odoo
2. Ve a: **Configuración** → **Preferencias**
3. Busca: **"API Keys"** o **"Claves API"**
4. Haz clic en: **"Generate API Key"**
5. Copia la clave (solo se muestra una vez)

### Método 2: Desde el Perfil

1. Haz clic en tu avatar (arriba derecha)
2. Selecciona: **"My Profile"** o **"Mi Perfil"**
3. Busca: **"API Keys"**
4. Genera una nueva clave

---

## ⚠️ Notas Importantes

1. **API Key vs Contraseña:**
   - Para Odoo.com, es mejor usar API Key
   - Las API Keys no expiran (a menos que las revoques)
   - Son más seguras para aplicaciones

2. **Seguridad:**
   - Nunca compartas tu API Key
   - No la subas a Git (el `.env` debe estar en `.gitignore`)
   - Si la comprometes, revócala y genera una nueva

3. **Si nada funciona:**
   - Verifica que puedas iniciar sesión en Odoo con esas credenciales
   - Contacta al soporte de Odoo.com si el problema persiste

---

## ✅ Después de Corregir

Una vez que actualices las credenciales:

1. Reinicia el servidor FastAPI
2. Prueba la conexión: `python test_auth.py`
3. Deberías ver: `✅ Autenticación exitosa!`

¡Listo! 🎉

