from fastapi import APIRouter, HTTPException, status
from models.lead import LeadCreate, LeadResponse
from services.lead_services import LeadService

router = APIRouter(prefix="/api/leads", tags=["Leads"])


@router.post("/", response_model=LeadResponse, status_code=status.HTTP_201_CREATED)
async def create_lead(lead_data: LeadCreate):
    """
    Crea un lead en Odoo a partir del JSON recibido.
    
    Compatible con WordPress/Automator - soporta múltiples nombres de campos.
    
    El JSON se mapea a los siguientes modelos de Odoo:
    - res.partner: Para el contacto/empresa
    - crm.lead: Para la oportunidad/lead (asignado al equipo de ventas)
    
    Campos soportados (múltiples nombres aceptados):
    - Email (requerido): 'email' o 'email_from'
    - Nombre: 'partner_id', 'nombre' o 'name'
    - Teléfono: 'phone', 'telefono' o 'contacto'
    - Ciudad: 'city'
    - País: 'country_id' (nombre o código)
    - Empresa: 'partner_name' o 'empresa'
    - Actividad: 'actividad'
    - Tipo contacto: 'tipo_contacto' o 'tipo'
    - Website: 'website' o 'pagina'
    - Descripción: 'description', 'message' o 'comments'
    - Marketing: 'source_id', 'medium_id', 'campaign_id'
    - Asignación: 'team_id', 'user_id'
    - Campos personalizados: 'custom_fields' (dict)
    
    Características:
    - El nombre del lead se crea como: "Nombre - Empresa" (ej: "Juan Pérez - LATAM CHANEL SA")
    - El país se busca automáticamente en Odoo
    - La actividad se mapea a industry_id o campo personalizado
    - El vendedor se asigna automáticamente según la ciudad (si está configurado)
    - El lead se asigna automáticamente al equipo de ventas (no técnicos)
    - Idioma por defecto: español (es_ES)
    """
    try:
        lead_service = LeadService()
        result = lead_service.create_lead_from_json(lead_data)
        
        if not result["success"]:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=result["message"]
            )
        
        return LeadResponse(**result)
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error interno del servidor: {str(e)}"
        )


@router.get("/health")
async def health_check():
    """Verifica que la conexión con Odoo esté funcionando"""
    try:
        lead_service = LeadService()
        return {
            "status": "ok",
            "message": "Conexión con Odoo establecida correctamente"
        }
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail=f"No se pudo conectar con Odoo: {str(e)}"
        )

