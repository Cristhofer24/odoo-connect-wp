#!/usr/bin/env python3
"""
Script de diagnóstico completo para problemas de autenticación con Odoo
"""

import sys
import requests
import json
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from app.config import settings

print("=" * 70)
print("🔍 DIAGNÓSTICO COMPLETO DE AUTENTICACIÓN CON ODOO")
print("=" * 70)
print()

# 1. Verificar configuración
print("1️⃣  VERIFICANDO CONFIGURACIÓN")
print("-" * 70)
print(f"   URL: {settings.ODOO_URL}")
print(f"   Base de datos: {settings.ODOO_DB}")
print(f"   Usuario: {settings.ODOO_USERNAME}")
print(f"   API Key (primeros 10): {settings.ODOO_PASSWORD[:10]}...")
print(f"   Longitud API Key: {len(settings.ODOO_PASSWORD)}")
print()

# 2. Verificar accesibilidad de la URL
print("2️⃣  VERIFICANDO ACCESIBILIDAD DE LA URL")
print("-" * 70)
try:
    response = requests.get(settings.ODOO_URL, timeout=10, verify=True)
    print(f"   ✅ URL accesible (Status: {response.status_code})")
    print(f"   URL final: {response.url}")
except Exception as e:
    print(f"   ❌ Error: {e}")
    sys.exit(1)
print()

# 3. Verificar endpoint JSON-RPC
print("3️⃣  VERIFICANDO ENDPOINT JSON-RPC")
print("-" * 70)
jsonrpc_url = f"{settings.ODOO_URL.rstrip('/')}/jsonrpc"
try:
    test_payload = {
        "jsonrpc": "2.0",
        "method": "call",
        "params": {},
        "id": "test"
    }
    response = requests.post(jsonrpc_url, json=test_payload, timeout=10)
    print(f"   ✅ Endpoint JSON-RPC accesible (Status: {response.status_code})")
except Exception as e:
    print(f"   ❌ Error: {e}")
    sys.exit(1)
print()

# 4. Probar autenticación
print("4️⃣  PROBANDO AUTENTICACIÓN")
print("-" * 70)
auth_payload = {
    "jsonrpc": "2.0",
    "method": "call",
    "params": {
        "service": "common",
        "method": "authenticate",
        "args": [
            settings.ODOO_DB,
            settings.ODOO_USERNAME,
            settings.ODOO_PASSWORD,
            {}
        ]
    },
    "id": "auth_test"
}

try:
    response = requests.post(jsonrpc_url, json=auth_payload, timeout=10)
    result = response.json()
    
    if result.get("result"):
        print(f"   ✅✅✅ AUTENTICACIÓN EXITOSA!")
        print(f"   UID: {result['result']}")
        print()
        print("=" * 70)
        print("✅ TODO FUNCIONA CORRECTAMENTE")
        print("=" * 70)
        sys.exit(0)
    else:
        print(f"   ❌ Autenticación falló (result: {result.get('result')})")
        if "error" in result:
            error = result["error"]
            print(f"   Error de Odoo: {error}")
            if isinstance(error, dict):
                if "message" in error:
                    print(f"   Mensaje: {error['message']}")
                if "data" in error:
                    print(f"   Datos: {error['data']}")
except Exception as e:
    print(f"   ❌ Error en la petición: {e}")

print()
print("=" * 70)
print("❌ DIAGNÓSTICO: AUTENTICACIÓN FALLIDA")
print("=" * 70)
print()
print("💡 SOLUCIONES:")
print()
print("1. GENERAR NUEVA API KEY EN ODOO:")
print("   a) Inicia sesión en: https://onescreenlatam-ecuador.odoo.com")
print("   b) Ve a: Configuración → Preferencias → API Keys")
print("   c) Haz clic en: 'Generate API Key' o 'Crear clave API'")
print("   d) Copia la nueva API key (solo se muestra una vez)")
print()
print("2. ACTUALIZAR EL ARCHIVO .env:")
print("   Edita el archivo .env y actualiza:")
print("   ODOO_PASSWORD=TU_NUEVA_API_KEY_AQUI")
print()
print("3. REINICIAR EL SERVIDOR:")
print("   a) Detén el servidor (Ctrl+C en la terminal donde corre)")
print("   b) Reinicia: uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload")
print()
print("4. VERIFICAR PERMISOS:")
print("   - Verifica que el usuario tenga permisos en la base de datos")
print("   - Verifica que el usuario tenga permisos de API/JSON-RPC")
print()
print("=" * 70)

