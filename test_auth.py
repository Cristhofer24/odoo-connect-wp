#!/usr/bin/env python3
"""
Script para probar la autenticación con Odoo
Ayuda a diagnosticar problemas de conexión
"""

import sys
import os
from pathlib import Path

# Agregar el directorio raíz al path
sys.path.insert(0, str(Path(__file__).parent))

from app.config import settings
from app.odoo_client import OdooClient

def test_connection():
    """Prueba la conexión con Odoo"""
    print("=" * 60)
    print("🔍 Diagnóstico de Conexión con Odoo")
    print("=" * 60)
    print()
    
    print("📋 Configuración detectada:")
    print(f"   URL: {settings.ODOO_URL}")
    print(f"   Base de datos: {settings.ODOO_DB}")
    print(f"   Usuario: {settings.ODOO_USERNAME}")
    print(f"   Contraseña: {'*' * len(settings.ODOO_PASSWORD)} ({len(settings.ODOO_PASSWORD)} caracteres)")
    print()
    
    print("🔗 Intentando conectar...")
    try:
        client = OdooClient()
        print("✅ Conexión exitosa!")
        print(f"   UID: {client.uid}")
        return True
    except Exception as e:
        print("❌ Error de conexión:")
        print(f"   {str(e)}")
        print()
        print("💡 Posibles soluciones:")
        print("   1. Verifica que la contraseña sea correcta (puede haber expirado)")
        print("   2. Verifica que el usuario tenga permisos en la base de datos")
        print("   3. Verifica que la URL sea correcta y accesible")
        print("   4. Si usas API key, asegúrate de que sea válida")
        print("   5. Verifica que la base de datos exista y esté activa")
        return False

if __name__ == "__main__":
    success = test_connection()
    sys.exit(0 if success else 1)

