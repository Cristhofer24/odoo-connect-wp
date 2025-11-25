#!/usr/bin/env python3
"""
Script para verificar que las credenciales se están leyendo correctamente
"""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))

from app.config import settings

print("=" * 60)
print("Verificación de Credenciales")
print("=" * 60)
print()
print(f"URL: {settings.ODOO_URL}")
print(f"Base de datos: {settings.ODOO_DB}")
print(f"Usuario: {settings.ODOO_USERNAME}")
print(f"Contraseña (primeros 10 chars): {settings.ODOO_PASSWORD[:10]}...")
print(f"Longitud de contraseña: {len(settings.ODOO_PASSWORD)}")
print()
print("Comparar con el archivo PHP:")
print("  PHP tiene: 92b08836683bb6c0375e9b40bce8bfe5d222753b")
print(f"  Python tiene: {settings.ODOO_PASSWORD}")
print()
if settings.ODOO_PASSWORD == "92b08836683bb6c0375e9b40bce8bfe5d222753b":
    print("✅ Las credenciales coinciden con PHP")
else:
    print("❌ Las credenciales NO coinciden con PHP")
    print("   Actualiza el .env con la API key correcta")

