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
    'Zamora': 18,
    'Zamora Chinchipe': 18,

    # Loja
    'Loja': 18,

    # Morona Santiago
    'Macas': 18,
    'Morona Santiago': 18,

    # Cañar
    'Azogues': 18,
    'Cañar': 18,
    'Canar': 18,
#Marcos-Vendedor 

    # Azuay
    'Cuenca': 14,
    'Azuay': 14,

    # El Oro
    'Machala': 14,
    'El Oro': 14,

#Vendedores de Guayaquil
#Eduardo-Vendedor 

    # Guayas
    'Guayaquil': 13,
    'Guayas': 13,

    # Santa Elena
    'Santa Elena': 13,

    # Los Ríos
    'Babahoyo': 13,
    'Los Ríos': 13,
    'Los Rios': 13,

#Vendedores de Manta
#Javier-Vendedor 

    # Manabí
    'Portoviejo': 11,
    'Manabí': 11,
    'Manabi': 11,
    'Manta': 11,  # Ciudad importante de Manabí

    # Esmeraldas
    'Esmeraldas': 11,

    # Santo Domingo de los Tsáchilas
    'Santo Domingo': 11,
    'Santo Domingo de los Tsáchilas': 11,
    'Santo Domingo de los Tsachilas': 11,

#Vendedores de Quito
#Miguel Vernaza-Gerente de Ventas

    # Cotopaxi
    'Latacunga': 9,
    'Cotopaxi': 9,

    # Carchi
    'Tulcán': 9,
    'Tulcan': 9,
    'Carchi': 9,
    
    # Imbabura
    'Ibarra': 9,
    'Imbabura': 9,

    # Bolívar
    'Guaranda': 9,
    'Bolívar': 9,
    'Bolivar': 9,

    # Tungurahua
    'Ambato': 9,
    'Tungurahua': 9,

    # Chimborazo
    'Riobamba': 9,
    'Chimborazo': 9,

    # Pastaza
    'Puyo': 9,
    'Pastaza': 9,

    # Orellana
    'Francisco de Orellana': 9,
    'El Coca': 9,
    'Coca': 9,
    'Orellana': 9,
    # Sucumbíos
    'Nueva Loja': 9,
    'Lago Agrio': 9,
    'Sucumbíos': 9,
    'Sucumbios': 9,

    # Napo
    'Tena': 9,
    'Napo': 9,

#Vendedores de Quito
#Damaris-Vendedor 

    # Pichincha
    'Quito': 10,
    'Pichincha': 10,
    
    # Galápagos
    'Puerto Baquerizo Moreno': 10,
    'Puerto Baquerizo': 10,
    'Baquerizo Moreno': 10,
    'Galápagos': 10,
    'Galapagos': 10,
    
}

# Mapeo de país a vendedor (fallback si no hay ciudad específica)
# Se usa cuando la ciudad no está en CIUDAD_VENDEDOR_MAP
# Ecuador es el país por defecto
PAIS_VENDEDOR_MAP = {
    # Ecuador - País por defecto - Vendedor 39
    'Ecuador': 7,
    'EC': 7,
    'ecuador': 7,
    'ECUADOR': 7,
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

