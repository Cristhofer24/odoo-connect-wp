import sys
import os
from pathlib import Path
from typing import Optional

# Cargar variables de entorno desde .env usando python-dotenv
# Buscar el archivo .env en la raíz del proyecto (no en el directorio app/)
try:
    from dotenv import load_dotenv
    
    # Buscar .env en la raíz del proyecto (subir un nivel desde app/)
    env_path = Path(__file__).parent.parent / ".env"
    load_dotenv(dotenv_path=env_path)  # Carga el archivo .env si existe
except ImportError:
    pass  # Si python-dotenv no está instalado, continuar sin él
except Exception:
    pass  # Si hay algún error al cargar, continuar

try:
    from pydantic_settings import BaseSettings
    from pydantic import Field, ValidationError, ConfigDict
    HAS_PYDANTIC_SETTINGS = True
except ImportError:
    # Fallback si pydantic-settings no está instalado
    from pydantic import BaseModel, Field, ValidationError, ConfigDict
    BaseSettings = BaseModel
    HAS_PYDANTIC_SETTINGS = False


class Settings(BaseSettings):
    """Configuración de la aplicación y conexión a Odoo"""
    
    # Configuración de Odoo - OBLIGATORIAS desde variables de entorno
    # No se permiten valores por defecto por seguridad
    ODOO_URL: str = Field(..., description="URL del servidor Odoo")
    ODOO_DB: str = Field(..., description="Nombre de la base de datos Odoo")
    ODOO_USERNAME: str = Field(..., description="Usuario de Odoo")
    ODOO_PASSWORD: str = Field(..., description="Contraseña de Odoo", min_length=1)
    
    # Configuración de la API (no sensibles, pueden tener valores por defecto)
    API_TITLE: str = "Bridge Odoo API"
    API_VERSION: str = "1.0.0"
    
    # Configuración para Pydantic v2
    # Si pydantic-settings está disponible, leerá automáticamente desde .env
    # Si no, python-dotenv ya cargó las variables al inicio del módulo
    model_config = ConfigDict(
        env_file=".env" if HAS_PYDANTIC_SETTINGS else None,
        env_file_encoding="utf-8" if HAS_PYDANTIC_SETTINGS else None,
        case_sensitive=True,
        extra="forbid"
    )


def _load_settings() -> Settings:
    """Carga la configuración con manejo de errores mejorado"""
    env_file = Path(".env")
    missing_vars = []
    
    # Verificar qué variables faltan antes de intentar crear Settings
    required_vars = ["ODOO_URL", "ODOO_DB", "ODOO_USERNAME", "ODOO_PASSWORD"]
    for var in required_vars:
        value = os.getenv(var)
        if value is None or value.strip() == "":
            missing_vars.append(var)
    
    if missing_vars:
        print("\n" + "="*60, file=sys.stderr)
        print("ERROR: Variables de entorno faltantes", file=sys.stderr)
        print("="*60, file=sys.stderr)
        print(f"\nLas siguientes variables son OBLIGATORIAS y no están configuradas:", file=sys.stderr)
        for var in missing_vars:
            print(f"  - {var}", file=sys.stderr)
        
        print(f"\nSolución:", file=sys.stderr)
        if not env_file.exists():
            print(f"  1. Crea un archivo '.env' en la raíz del proyecto", file=sys.stderr)
            print(f"  2. Agrega las siguientes variables:", file=sys.stderr)
        else:
            print(f"  1. El archivo '.env' existe pero falta(n) variable(s). Verifica que contenga:", file=sys.stderr)
        
        print(f"\n     ODOO_URL=http://tu-servidor-odoo:8069", file=sys.stderr)
        print(f"     ODOO_DB=nombre_base_datos", file=sys.stderr)
        print(f"     ODOO_USERNAME=tu_usuario", file=sys.stderr)
        print(f"     ODOO_PASSWORD=tu_contraseña", file=sys.stderr)
        
        # Verificar si python-dotenv está instalado
        try:
            import dotenv
            print(f"\n  Nota: python-dotenv está instalado.", file=sys.stderr)
        except ImportError:
            print(f"\n  ⚠️  ADVERTENCIA: python-dotenv no está instalado.", file=sys.stderr)
            print(f"     Instálalo con: pip install python-dotenv", file=sys.stderr)
        
        print("\n" + "="*60 + "\n", file=sys.stderr)
        raise ValueError(f"Faltan las siguientes variables de entorno: {', '.join(missing_vars)}")
    
    try:
        if HAS_PYDANTIC_SETTINGS:
            # pydantic-settings lee automáticamente desde .env y variables de entorno
            return Settings()
        else:
            # Sin pydantic-settings, pasar variables manualmente desde os.getenv
            # (python-dotenv ya las cargó al inicio)
            return Settings(
                ODOO_URL=os.getenv("ODOO_URL"),
                ODOO_DB=os.getenv("ODOO_DB"),
                ODOO_USERNAME=os.getenv("ODOO_USERNAME"),
                ODOO_PASSWORD=os.getenv("ODOO_PASSWORD"),
            )
    except ValidationError as e:
        env_file = Path(".env")
        missing_vars = []
        
        for error in e.errors():
            if error["type"] == "missing":
                missing_vars.append(error["loc"][0])
        
        if missing_vars:
            print("\n" + "="*60, file=sys.stderr)
            print("ERROR: Variables de entorno faltantes", file=sys.stderr)
            print("="*60, file=sys.stderr)
            print(f"\nLas siguientes variables son OBLIGATORIAS y no están configuradas:", file=sys.stderr)
            for var in missing_vars:
                print(f"  - {var}", file=sys.stderr)
            
            print(f"\nSolución:", file=sys.stderr)
            if not env_file.exists():
                print(f"  1. Crea un archivo '.env' en la raíz del proyecto", file=sys.stderr)
                print(f"  2. Agrega las siguientes variables:", file=sys.stderr)
            else:
                print(f"  1. Verifica que el archivo '.env' contenga:", file=sys.stderr)
            
            print(f"\n     ODOO_URL=http://tu-servidor-odoo:8069", file=sys.stderr)
            print(f"     ODOO_DB=nombre_base_datos", file=sys.stderr)
            print(f"     ODOO_USERNAME=tu_usuario", file=sys.stderr)
            print(f"     ODOO_PASSWORD=tu_contraseña", file=sys.stderr)
            print("\n" + "="*60 + "\n", file=sys.stderr)
        
        raise


settings = _load_settings()

