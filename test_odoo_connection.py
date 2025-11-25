#!/usr/bin/env python3
"""
Script de diagnóstico para verificar la conexión con Odoo
Ejecuta: python test_odoo_connection.py
"""

import sys
import os
from pathlib import Path

# Agregar el directorio raíz al path
sys.path.insert(0, str(Path(__file__).parent))

try:
    from app.config import settings
    from app.odoo_client import OdooClient
except Exception as e:
    print(f"❌ Error al importar módulos: {e}")
    sys.exit(1)

def test_connection():
    """Prueba la conexión con Odoo"""
    print("=" * 60)
    print("DIAGNÓSTICO DE CONEXIÓN CON ODOO")
    print("=" * 60)
    print()
    
    # Mostrar configuración (sin contraseña completa)
    print("📋 Configuración cargada:")
    print(f"   URL: {settings.ODOO_URL}")
    print(f"   Base de datos: {settings.ODOO_DB}")
    print(f"   Usuario: {settings.ODOO_USERNAME}")
    print(f"   Contraseña: {'*' * len(settings.ODOO_PASSWORD)}")
    print()
    
    # Verificar que la URL sea accesible
    print("1️⃣  Verificando accesibilidad de la URL...")
    try:
        import requests
        response = requests.get(settings.ODOO_URL, timeout=10, allow_redirects=True)
        print(f"   ✅ URL accesible (Status: {response.status_code})")
        print(f"      URL final: {response.url}")
        
        # Verificar endpoint JSON-RPC
        jsonrpc_url = f"{settings.ODOO_URL.rstrip('/')}/jsonrpc"
        print(f"\n   Verificando endpoint JSON-RPC: {jsonrpc_url}")
        try:
            jsonrpc_response = requests.post(
                jsonrpc_url,
                json={"jsonrpc": "2.0", "method": "call", "params": {}, "id": "test"},
                timeout=5
            )
            print(f"   ✅ Endpoint JSON-RPC accesible (Status: {jsonrpc_response.status_code})")
        except Exception as e:
            print(f"   ⚠️  Endpoint JSON-RPC: {e}")
    except requests.exceptions.SSLError as e:
        print(f"   ⚠️  Error SSL: {e}")
        print(f"      Si es Odoo.com, verifica que uses HTTPS")
    except requests.exceptions.ConnectionError:
        print(f"   ❌ No se puede conectar a {settings.ODOO_URL}")
        print(f"      Verifica que:")
        print(f"      - Odoo esté ejecutándose")
        print(f"      - La URL sea correcta")
        print(f"      - No haya firewall bloqueando la conexión")
        return False
    except Exception as e:
        print(f"   ⚠️  Error al verificar URL: {e}")
    
    print()
    
    # Intentar autenticación
    print("2️⃣  Intentando autenticación...")
    try:
        client = OdooClient()
        print(f"   ✅ Autenticación exitosa!")
        print(f"      UID: {client.uid}")
        return True
    except Exception as e:
        print(f"   ❌ Error de autenticación:")
        print(f"      {str(e)}")
        print()
        print("   💡 Posibles soluciones:")
        print(f"      - Verifica que la base de datos '{settings.ODOO_DB}' exista")
        print(f"      - Verifica que el usuario '{settings.ODOO_USERNAME}' exista")
        print(f"      - Verifica que la contraseña sea correcta")
        print(f"      - Verifica que el usuario tenga permisos en la base de datos")
        return False

if __name__ == "__main__":
    success = test_connection()
    print()
    print("=" * 60)
    if success:
        print("✅ CONEXIÓN EXITOSA")
    else:
        print("❌ CONEXIÓN FALLIDA")
        print("   Revisa los errores arriba y corrige la configuración en .env")
    print("=" * 60)
    sys.exit(0 if success else 1)

