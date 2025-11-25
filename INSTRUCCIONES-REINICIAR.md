# 🔄 Reiniciar el Servidor para Cargar Nuevas Credenciales

## ⚠️ Problema

Si actualizaste las credenciales en el archivo `.env`, el servidor necesita reiniciarse para cargarlas.

## ✅ Solución: Reiniciar el Servidor

### Paso 1: Detener el Servidor Actual

En la terminal donde está corriendo el servidor:
1. Presiona `Ctrl + C` para detenerlo

### Paso 2: Reiniciar el Servidor

```bash
cd /Users/cristhofereliangramalmillingalle/Documents/bridget-odoo
source venv/bin/activate
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

### Paso 3: Verificar que Funciona

En otra terminal:

```bash
cd /Users/cristhofereliangramalmillingalle/Documents/bridget-odoo
source venv/bin/activate
python test_auth.py
```

Deberías ver: `✅ Autenticación exitosa!`

---

## 🔍 Si Sigue Fallando

Si después de reiniciar sigue fallando, puede ser que:

1. **La API key haya expirado** - Genera una nueva en Odoo
2. **El usuario no tenga permisos** - Verifica en Odoo que el usuario tenga acceso a la base de datos
3. **La base de datos esté incorrecta** - Verifica el nombre exacto de la base de datos

---

## 📝 Verificar Credenciales

Para verificar que las credenciales se están leyendo correctamente:

```bash
python verificar-credenciales.py
```

Esto mostrará las credenciales que Python está usando.

---

## ✅ Después de Reiniciar

Una vez reiniciado el servidor:
1. Prueba la conexión: `python test_auth.py`
2. Si funciona, prueba crear un lead desde WordPress/Automator
3. Verifica los logs del servidor para ver si hay errores

¡Listo! 🎉

