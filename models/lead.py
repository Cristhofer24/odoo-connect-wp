from pydantic import BaseModel, EmailStr, Field, model_validator
from typing import Optional, Dict, Any


class LeadCreate(BaseModel):
    """Modelo para crear un lead en Odoo desde el JSON recibido
    
    Soporta múltiples nombres de campos para compatibilidad con WordPress/Automator
    """
    # Email (requerido) - múltiples nombres soportados
    # Al menos uno debe estar presente
    email: Optional[EmailStr] = Field(None, description="Email del contacto")
    email_from: Optional[EmailStr] = Field(None, description="Email del contacto (alternativo)")
    
    @model_validator(mode='after')
    def validate_email(self):
        """Valida que al menos un email esté presente"""
        if not self.email and not self.email_from:
            raise ValueError("El email es requerido. Proporciona 'email' o 'email_from'")
        return self
    
    # Nombre del contacto - múltiples nombres soportados
    partner_id: Optional[str] = Field(None, description="Nombre del contacto (Juan Pérez)")
    nombre: Optional[str] = Field(None, description="Nombre del contacto (alternativo)")
    name: Optional[str] = Field(None, description="Nombre del contacto (alternativo)")
    
    # Teléfono - múltiples nombres soportados
    phone: Optional[str] = Field(None, description="Teléfono del contacto")
    telefono: Optional[str] = Field(None, description="Teléfono (alternativo)")
    contacto: Optional[str] = Field(None, description="Teléfono (alternativo)")
    
    # Ciudad
    city: Optional[str] = Field(None, description="Ciudad")
    
    # País
    country_id: Optional[str] = Field(None, description="Nombre del país (España) o código")
    
    # Empresa - múltiples nombres soportados
    partner_name: Optional[str] = Field(None, description="Nombre de la empresa")
    empresa: Optional[str] = Field(None, description="Nombre de la empresa (alternativo)")
    
    # Actividad/Industria
    actividad: Optional[str] = Field(None, description="Actividad o industria")
    
    # Tipo de contacto
    tipo_contacto: Optional[str] = Field(None, description="Tipo de contacto (email, phone, etc)")
    tipo: Optional[str] = Field(None, description="Tipo de contacto (alternativo)")
    
    # Website - múltiples nombres soportados
    website: Optional[str] = Field(None, description="Sitio web")
    pagina: Optional[str] = Field(None, description="Sitio web (alternativo)")
    
    # Descripción/Mensaje - múltiples nombres soportados
    description: Optional[str] = Field(None, description="Descripción del lead")
    message: Optional[str] = Field(None, description="Mensaje (alternativo)")
    comments: Optional[str] = Field(None, description="Comentarios (alternativo)")
    
    # Nota interna - para notas internas con fecha formateada
    nota_interna: Optional[str] = Field(None, description="Nota interna para el lead")
    internal_note: Optional[str] = Field(None, description="Nota interna (alternativo)")
    
    # Campos de marketing
    source_id: Optional[int] = Field(None, description="ID de la fuente de marketing")
    medium_id: Optional[int] = Field(None, description="ID del medio de marketing")
    campaign_id: Optional[int] = Field(None, description="ID de la campaña de marketing")
    
    # Campos personalizados
    custom_fields: Optional[Dict[str, Any]] = Field(None, description="Campos personalizados adicionales")
    
    # Asignación manual (opcional)
    team_id: Optional[int] = Field(None, description="ID del equipo de ventas")
    user_id: Optional[int] = Field(None, description="ID del vendedor asignado")
    
    def get_email(self) -> str:
        """Obtiene el email de cualquier campo soportado"""
        email = self.email or self.email_from
        if not email:
            raise ValueError("El email es requerido. Proporciona 'email' o 'email_from'")
        return email
    
    def get_nombre(self) -> str:
        """Obtiene el nombre de cualquier campo soportado"""
        return self.partner_id or self.nombre or self.name or ""
    
    def get_telefono(self) -> Optional[str]:
        """Obtiene el teléfono de cualquier campo soportado"""
        return self.phone or self.telefono or self.contacto
    
    def get_empresa(self) -> Optional[str]:
        """Obtiene el nombre de la empresa de cualquier campo soportado"""
        return self.partner_name or self.empresa
    
    def get_website(self) -> Optional[str]:
        """Obtiene el website de cualquier campo soportado"""
        return self.website or self.pagina
    
    def get_descripcion(self) -> Optional[str]:
        """Obtiene la descripción de cualquier campo soportado"""
        return self.description or self.message or self.comments
    
    def get_tipo_contacto(self) -> Optional[str]:
        """Obtiene el tipo de contacto de cualquier campo soportado"""
        return self.tipo_contacto or self.tipo
    
    def get_nota_interna(self) -> Optional[str]:
        """Obtiene la nota interna de cualquier campo soportado"""
        return self.nota_interna or self.internal_note

    class Config:
        json_schema_extra = {
            "example": {
                "email": "juan.perez@example.com",
                "partner_id": "Juan Pérez",
                "phone": "+34 123 456 789",
                "city": "Madrid",
                "country_id": "España",
                "partner_name": "Mi Empresa S.L.",
                "actividad": "Tecnología",
                "tipo_contacto": "email",
                "website": "https://www.miempresa.com"
            }
        }


class LeadResponse(BaseModel):
    """Modelo de respuesta después de crear el lead"""
    success: bool
    lead_id: Optional[int] = None
    partner_id: Optional[int] = None
    message: str

