"""
Mapeo de Ciudad → Vendedor (user_id)

Configura aquí qué vendedor debe recibir los leads de cada ciudad.
También incluye mapeo por país como fallback.

Formato:
'Ciudad' => ID_del_vendedor

Ejemplo:
'Madrid' => 39,  # Vendedor ID 39 recibirá leads de Madrid
'Barcelona' => 39,  # Vendedor ID 39 recibirá leads de Barcelona
"""

from typing import Optional

# Mapeo de ciudad a vendedor (user_id en Odoo)
# Prioridad: Asignación específica por ciudad
CIUDAD_VENDEDOR_MAP = {
    # España - Vendedor 39
    'Madrid': 39,
    'Barcelona': 39,
    'Valencia': 39,
    'Sevilla': 39,
    'Bilbao': 39,
    'Zaragoza': 39,
    'Málaga': 39,
    'Murcia': 39,
    'Palma': 39,
    'Las Palmas': 39,
    'Granada': 39,
    
    # Ecuador - Vendedor 39
    'Quito': 39,
    'Guayaquil': 39,
    'Cuenca': 39,
    'Santo Domingo': 39,
    'Machala': 39,
    'Manta': 39,
    
    # Portugal - Vendedor 39 (mismo que España)
    'Lisboa': 39,
    'Oporto': 39,
    'Porto': 39,
    'Coimbra': 39,
    'Braga': 39,
    
    # Colombia - Vendedor 39
    'Bogotá': 39,
    'Bogota': 39,
    'Medellín': 39,
    'Medellin': 39,
    'Cali': 39,
    'Barranquilla': 39,
    'Cartagena': 39,
    
    # Perú - Vendedor 39
    'Lima': 39,
    'Arequipa': 39,
    'Trujillo': 39,
    'Chiclayo': 39,
    
    # Argentina - Vendedor 39
    'Buenos Aires': 39,
    'Córdoba': 39,
    'Rosario': 39,
    'Mendoza': 39,
    
    # Chile - Vendedor 39
    'Santiago': 39,
    'Valparaíso': 39,
    'Concepción': 39,
    
    # México - Vendedor 39
    'Ciudad de México': 39,
    'Mexico': 39,
    'Guadalajara': 39,
    'Monterrey': 39,
    'Puebla': 39,
    
    # Otros países latinoamericanos - Vendedor 39
    'Caracas': 39,
    'Maracaibo': 39,
    'San José': 39,
    'Panamá': 39,
    'Panama': 39,
    'San Salvador': 39,
    'Guatemala': 39,
    'Tegucigalpa': 39,
    'Managua': 39,
    'Santo Domingo': 39,
    'La Habana': 39,
    'Havana': 39,
}

# Mapeo de país a vendedor (fallback si no hay ciudad específica)
# Se usa cuando la ciudad no está en CIUDAD_VENDEDOR_MAP
PAIS_VENDEDOR_MAP = {
    # España y países europeos
    'España': 39,
    'Spain': 39,
    'ES': 39,
    'Portugal': 39,
    'PT': 39,
    
    # Ecuador
    'Ecuador': 39,
    'EC': 39,
    
    # Colombia
    'Colombia': 39,
    'CO': 39,
    
    # Perú
    'Perú': 39,
    'Peru': 39,
    'PE': 39,
    
    # Argentina
    'Argentina': 39,
    'AR': 39,
    
    # Chile
    'Chile': 39,
    'CL': 39,
    
    # México
    'México': 39,
    'Mexico': 39,
    'MX': 39,
    
    # Otros países latinoamericanos
    'Venezuela': 39,
    'VE': 39,
    'Costa Rica': 39,
    'CR': 39,
    'Panamá': 39,
    'Panama': 39,
    'PA': 39,
    'El Salvador': 39,
    'SV': 39,
    'Guatemala': 39,
    'GT': 39,
    'Honduras': 39,
    'HN': 39,
    'Nicaragua': 39,
    'NI': 39,
    'República Dominicana': 39,
    'Dominican Republic': 39,
    'DO': 39,
    'Cuba': 39,
    'CU': 39,
}


def get_vendedor_por_ciudad(ciudad: str, country_id: Optional[str] = None) -> Optional[int]:
    """
    Obtiene el ID del vendedor asignado a una ciudad.
    Si no hay asignación por ciudad, intenta buscar por país.
    
    Args:
        ciudad: Nombre de la ciudad
        country_id: Nombre o código del país (opcional, para fallback)
        
    Returns:
        ID del vendedor o None si no hay asignación
    """
    if not ciudad:
        # Si no hay ciudad, intentar buscar solo por país
        if country_id:
            return get_vendedor_por_pais(country_id)
        return None
    
    # Normalizar la ciudad (trim y case-insensitive)
    ciudad_lower = ciudad.strip().lower()
    
    # Buscar coincidencia exacta (case-insensitive) en el mapeo de ciudades
    for ciudad_mapeo, vendedor_id in CIUDAD_VENDEDOR_MAP.items():
        if ciudad_mapeo.lower() == ciudad_lower:
            if vendedor_id is not None:
                return vendedor_id
            # Si la ciudad está mapeada pero tiene None, no usar fallback
            return None
    
    # Si no se encontró la ciudad, intentar buscar por país como fallback
    if country_id:
        vendedor_por_pais = get_vendedor_por_pais(country_id)
        if vendedor_por_pais:
            return vendedor_por_pais
    
    return None


def get_vendedor_por_pais(pais: str) -> Optional[int]:
    """
    Obtiene el ID del vendedor asignado a un país (fallback).
    
    Args:
        pais: Nombre o código del país
        
    Returns:
        ID del vendedor o None si no hay asignación
    """
    if not pais:
        return None
    
    # Normalizar el país (trim y case-insensitive)
    pais_lower = pais.strip().lower()
    pais_upper = pais.strip().upper()
    
    # Buscar coincidencia exacta (case-insensitive) en el mapeo de países
    for pais_mapeo, vendedor_id in PAIS_VENDEDOR_MAP.items():
        if pais_mapeo.lower() == pais_lower or pais_mapeo.upper() == pais_upper:
            return vendedor_id if vendedor_id is not None else None
    
    return None

