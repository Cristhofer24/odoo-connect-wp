#!/usr/bin/env python3
"""
Script detallado para verificar credenciales de Odoo
Prueba diferentes combinaciones y da instrucciones específicas
"""

import sys
import requests
import json
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from app.config import settings

print("=" * 70)
print("🔍 VERIFICACIÓN DETALLADA DE CREDENCIALES")
print("=" * 70)
print()

# Mostrar credenciales actuales
print("📋 CREDENCIALES ACTUALES:")
print(f"   URL: {settings.ODOO_URL}")
print(f"   Base de datos: {settings.ODOO_DB}")
print(f"   Usuario: {settings.ODOO_USERNAME}")
print(f"   API Key completa: {settings.ODOO_PASSWORD}")
print(f"   Longitud: {len(settings.ODOO_PASSWORD)} caracteres")
print()

# Probar autenticación
print("🔐 PROBANDO AUTENTICACIÓN...")
print("-" * 70)

jsonrpc_url = f"{settings.ODOO_URL.rstrip('/')}/jsonrpc"

payload = {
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
    "id": "test_auth"
}

try:
    response = requests.post(jsonrpc_url, json=payload, timeout=10, verify=False)
    result = response.json()
    
    print(f"Status Code: {response.status_code}")
    print(f"Response: {json.dumps(result, indent=2)}")
    print()
    
    if result.get("result"):
        print("✅✅✅ AUTENTICACIÓN EXITOSA!")
        print(f"UID: {result['result']}")
        sys.exit(0)
    else:
        print("❌ AUTENTICACIÓN FALLÓ")
        print()
        print("=" * 70)
        print("🔧 PASOS PARA SOLUCIONAR:")
        print("=" * 70)
        print()
        print("1. VERIFICA QUE PUEDAS INICIAR SESIÓN EN ODOO:")
        print(f"   Ve a: {settings.ODOO_URL}")
        print(f"   Usuario: {settings.ODOO_USERNAME}")
        print(f"   Contraseña: [tu contraseña normal de Odoo]")
        print()
        print("   ⚠️  Si NO puedes iniciar sesión, el problema es con el usuario/contraseña")
        print()
        print("2. GENERA UNA NUEVA API KEY:")
        print("   a) Una vez dentro de Odoo, ve a:")
        print("      Configuración → Preferencias → API Keys")
        print("   b) O desde tu perfil:")
        print("      Haz clic en tu avatar → Mi Perfil → API Keys")
        print("   c) Haz clic en 'Generate API Key' o 'Crear clave API'")
        print("   d) ⚠️  IMPORTANTE: Copia la API key INMEDIATAMENTE")
        print("      (solo se muestra una vez, no podrás verla después)")
        print()
        print("3. ACTUALIZA EL ARCHIVO .env:")
        print("   Edita: /Users/cristhofereliangramalmillingalle/Documents/bridget-odoo/.env")
        print("   Cambia la línea:")
        print("   ODOO_PASSWORD=TU_NUEVA_API_KEY_AQUI")
        print()
        print("4. REINICIA EL SERVIDOR:")
        print("   a) Detén el servidor (Ctrl+C)")
        print("   b) Reinicia: uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload")
        print()
        print("5. VERIFICA PERMISOS:")
        print("   - El usuario debe tener permisos de 'API' o 'JSON-RPC'")
        print("   - El usuario debe tener acceso a la base de datos")
        print("   - Contacta al administrador si no tienes estos permisos")
        print()
        print("=" * 70)
        
        if "error" in result:
            error = result["error"]
            print()
            print("📋 ERROR DETALLADO DE ODOO:")
            print(json.dumps(error, indent=2))
        
        sys.exit(1)
        
except Exception as e:
    print(f"❌ Error: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

