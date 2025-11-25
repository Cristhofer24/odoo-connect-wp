"""
Mapeo de Ciudad → Vendedor (user_id)

Configura aquí qué vendedor debe recibir los leads de cada ciudad.
También incluye mapeo por país como fallback.

Formato:
'Ciudad' => ID_del_vendedor

Este mapeo está configurado específicamente para Ecuador, incluyendo
todas las provincias y capitales del país.
"""

from typing import Optional

# Mapeo de ciudad a vendedor (user_id en Odoo)
# Prioridad: Asignación específica por ciudad
# Configurado para Ecuador: todas las provincias y capitales asignadas al vendedor 39
CIUDAD_VENDEDOR_MAP = {
    # Ecuador - Provincias y Capitales - Vendedores
#Vendedores de Cuenca
#Juan Pablo-Vendedor 

    # Zamora Chinchipe
    'Zamora': 39,
    'Zamora Chinchipe': 39,

    # Loja
    'Loja': 39,

    # Morona Santiago
    'Macas': 39,
    'Morona Santiago': 39,

    # Cañar
    'Azogues': 39,
    'Cañar': 39,
    'Canar': 39,
#Marcos-Vendedor 

    # Azuay
    'Cuenca': 39,
    'Azuay': 39,

    # El Oro
    'Machala': 39,
    'El Oro': 39,

#Vendedores de Guayaquil
#Eduardo-Vendedor 

    # Guayas
    'Guayaquil': 39,
    'Guayas': 39,

    # Santa Elena
    'Santa Elena': 39,

    # Los Ríos
    'Babahoyo': 39,
    'Los Ríos': 39,
    'Los Rios': 39,

#Vendedores de Manta
#Javier-Vendedor 

    # Manabí
    'Portoviejo': 39,
    'Manabí': 39,
    'Manabi': 39,
    'Manta': 39,  # Ciudad importante de Manabí
    
    # Esmeraldas
    'Esmeraldas': 39,

    # Santo Domingo de los Tsáchilas
    'Santo Domingo': 39,
    'Santo Domingo de los Tsáchilas': 39,
    'Santo Domingo de los Tsachilas': 39,

#Vendedores de Quito
#Miguel Vernaza-Gerente de Ventas

    # Cotopaxi
    'Latacunga': 39,
    'Cotopaxi': 39,

    # Carchi
    'Tulcán': 39,
    'Tulcan': 39,
    'Carchi': 39,
    
    # Imbabura
    'Ibarra': 39,
    'Imbabura': 39,

    # Bolívar
    'Guaranda': 39,
    'Bolívar': 39,
    'Bolivar': 39,

    # Tungurahua
    'Ambato': 39,
    'Tungurahua': 39,

    # Chimborazo
    'Riobamba': 39,
    'Chimborazo': 39,

    # Pastaza
    'Puyo': 39,
    'Pastaza': 39,

    # Orellana
    'Francisco de Orellana': 39,
    'El Coca': 39,
    'Coca': 39,
    'Orellana': 39,
    # Sucumbíos
    'Nueva Loja': 39,
    'Lago Agrio': 39,
    'Sucumbíos': 39,
    'Sucumbios': 39,

    # Napo
    'Tena': 39,
    'Napo': 39,

#Vendedores de Quito
#Damaris-Vendedor 

    # Pichincha
    'Quito': 39,
    'Pichincha': 39,
    
    # Galápagos
    'Puerto Baquerizo Moreno': 39,
    'Puerto Baquerizo': 39,
    'Baquerizo Moreno': 39,
    'Galápagos': 39,
    'Galapagos': 39,
    
}

# Mapeo de país a vendedor (fallback si no hay ciudad específica)
# Se usa cuando la ciudad no está en CIUDAD_VENDEDOR_MAP
# Ecuador es el país por defecto
PAIS_VENDEDOR_MAP = {
    # Ecuador - País por defecto - Vendedor 39
    'Ecuador': 39,
    'EC': 39,
    'ecuador': 39,
    'ECUADOR': 39,
}


def get_vendedor_por_ciudad(ciudad: str, country_id: Optional[str] = None) -> Optional[int]:
    """
    Obtiene el ID del vendedor asignado a una ciudad.
    Si no hay asignación por ciudad, intenta buscar por país.
    Si no se proporciona país, usa Ecuador como país por defecto.
    
    Soporta dos formatos de entrada:
    - "Quito" o "Pichincha" (ciudad o provincia sola)
    - "Quito,Pichincha" (ciudad y provincia separadas por coma)
    
    Args:
        ciudad: Nombre de la ciudad (puede incluir comas para separar múltiples valores)
        country_id: Nombre o código del país (opcional, para fallback)
                   Si no se proporciona, se usa Ecuador por defecto
        
    Returns:
        ID del vendedor o None si no hay asignación
    """
    if not ciudad:
        # Si no hay ciudad, intentar buscar solo por país
        if country_id:
            return get_vendedor_por_pais(country_id)
        # Si no hay ciudad ni país, usar Ecuador como país por defecto
        return get_vendedor_por_pais('Ecuador')
    
    # Normalizar la ciudad (trim)
    ciudad = ciudad.strip()
    
    # Si la ciudad contiene comas, dividir y buscar cada parte
    # Ejemplo: "Quito,Pichincha" -> ["Quito", "Pichincha"]
    if ',' in ciudad:
        partes_ciudad = [parte.strip() for parte in ciudad.split(',') if parte.strip()]
        
        # Buscar cada parte en el mapeo
        for parte in partes_ciudad:
            parte_lower = parte.lower()
            for ciudad_mapeo, vendedor_id in CIUDAD_VENDEDOR_MAP.items():
                if ciudad_mapeo.lower() == parte_lower:
                    if vendedor_id is not None:
                        return vendedor_id
                    # Si la ciudad está mapeada pero tiene None, no usar fallback
                    return None
        
        # Si ninguna parte coincidió, usar fallback por país
        pais_para_buscar = country_id if country_id else 'Ecuador'
        vendedor_por_pais = get_vendedor_por_pais(pais_para_buscar)
        if vendedor_por_pais:
            return vendedor_por_pais
        return None
    
    # Si no hay comas, buscar la ciudad completa (comportamiento original)
    ciudad_lower = ciudad.lower()
    
    # Buscar coincidencia exacta (case-insensitive) en el mapeo de ciudades
    for ciudad_mapeo, vendedor_id in CIUDAD_VENDEDOR_MAP.items():
        if ciudad_mapeo.lower() == ciudad_lower:
            if vendedor_id is not None:
                return vendedor_id
            # Si la ciudad está mapeada pero tiene None, no usar fallback
            return None
    
    # Si no se encontró la ciudad, intentar buscar por país como fallback
    # Si no se proporciona país, usar Ecuador como país por defecto
    pais_para_buscar = country_id if country_id else 'Ecuador'
    vendedor_por_pais = get_vendedor_por_pais(pais_para_buscar)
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

