from typing import Dict, Optional
from datetime import datetime
from models.lead import LeadCreate
from app.odoo_client import OdooClient
from config.ciudad_vendedor import get_vendedor_por_ciudad


class LeadService:
    """Servicio para manejar la lógica de negocio de los leads"""
    
    def __init__(self):
        self.odoo_client = OdooClient()
    
    def create_lead_from_json(self, lead_data: LeadCreate) -> Dict:
        """
        Crea un lead en Odoo a partir del JSON recibido.
        Mapea los campos del JSON a los campos de Odoo.
        """
        try:
            # 1. Preparar datos del partner (contacto/empresa)
            partner_data = self._prepare_partner_data(lead_data)
            
            # 2. Buscar o crear el partner
            partner_id = self.odoo_client.search_or_create_partner(partner_data)
            
            # 3. Obtener el country_id del partner creado (más confiable)
            partner_country_id = None
            # Si country_id está vacío, usar Ecuador por defecto para buscar
            country_to_check = lead_data.country_id if (lead_data.country_id and str(lead_data.country_id).strip()) else "Ecuador"
            
            try:
                partner_info = self.odoo_client.execute_kw(
                    'res.partner',
                    'read',
                    [[partner_id], ['country_id']]
                )
                if partner_info and len(partner_info) > 0:
                    country_data = partner_info[0].get('country_id')
                    if country_data:
                        # En Odoo, los campos Many2one vienen como [id, name] o False
                        if isinstance(country_data, (list, tuple)) and len(country_data) > 0:
                            partner_country_id = country_data[0]  # Tomar solo el ID
                            print(f"✅ País obtenido del partner: {partner_country_id}")
                        elif isinstance(country_data, int):
                            partner_country_id = country_data
                            print(f"✅ País obtenido del partner (directo): {partner_country_id}")
                else:
                    print(f"⚠️  No se pudo leer información del partner {partner_id}")
            except Exception as e:
                print(f"⚠️  No se pudo obtener country_id del partner: {str(e)}")
                import traceback
                traceback.print_exc()
            
            # 4. Preparar datos del lead
            lead_odoo_data = self._prepare_lead_data(lead_data, partner_id, partner_country_id)
            
            # 5. Crear el lead en Odoo
            lead_id = self.odoo_client.create_lead(lead_odoo_data)
            
            return {
                "success": True,
                "lead_id": lead_id,
                "partner_id": partner_id,
                "message": "Lead creado exitosamente en Odoo"
            }
            
        except Exception as e:
            return {
                "success": False,
                "lead_id": None,
                "partner_id": None,
                "message": f"Error al crear lead: {str(e)}"
            }
    
    def _prepare_partner_data(self, lead_data: LeadCreate) -> Dict:
        """Prepara los datos del partner (res.partner) para Odoo"""
        empresa = lead_data.get_empresa()
        nombre = lead_data.get_nombre()
        
        # Si hay nombre de empresa, crear la empresa primero
        if empresa:
            # Crear empresa
            partner_data = {
                "name": empresa,
                "is_company": True,
                "email": lead_data.get_email(),
                "phone": lead_data.get_telefono(),
                "city": lead_data.city,
                "website": lead_data.get_website(),
            }
        else:
            # Crear contacto individual
            partner_data = {
                "name": nombre if nombre else "Contacto sin nombre",
                "email": lead_data.get_email(),
                "phone": lead_data.get_telefono(),
                "city": lead_data.city,
                "website": lead_data.get_website(),
            }
        
        # Buscar el ID del país - si está vacío, usar Ecuador por defecto
        country_to_search = lead_data.country_id
        if not country_to_search or not str(country_to_search).strip():
            # Si country_id está vacío, usar Ecuador como valor por defecto
            country_to_search = "Ecuador"
            print(f"ℹ️  country_id está vacío, usando Ecuador como valor por defecto")
        
        print(f"🔍 Buscando país '{country_to_search}' para el partner...")
        country_id = self.odoo_client.search_country(country_to_search)
        
        if not country_id:
            # Intentar búsqueda alternativa por código ISO
            print(f"⚠️  Búsqueda principal falló para partner, intentando búsqueda alternativa...")
            country_id = self._search_country_by_code(country_to_search)
        
        if country_id:
            partner_data["country_id"] = country_id
            print(f"✅✅✅ country_id ASIGNADO AL PARTNER: {country_id} (país: {country_to_search})")
        else:
            print(f"⚠️  No se pudo encontrar el país '{country_to_search}' para el partner")
            print(f"   El partner se creará SIN country_id")
        
        # Campos personalizados (si existen en tu Odoo)
        if lead_data.actividad:
            industry_id = self._get_industry_id(lead_data.actividad)
            if industry_id:
                partner_data["industry_id"] = industry_id
        
        return partner_data
    
    def _prepare_lead_data(self, lead_data: LeadCreate, partner_id: int, partner_country_id: Optional[int] = None) -> Dict:
        """Prepara los datos del lead (crm.lead) para Odoo"""
        nombre = lead_data.get_nombre()
        empresa = lead_data.get_empresa()
        
        # Construir el nombre del lead: "NOMBRE_CLIENTE - NOMBRE_EMPRESA"
        if nombre and empresa:
            lead_name = f"{nombre} - {empresa}"
        elif nombre:
            lead_name = nombre
        elif empresa:
            lead_name = empresa
        else:
            lead_name = "Lead desde WordPress"
        
        lead_odoo_data = {
            "name": lead_name,  # Nombre del lead: "Juan Pérez - LATAM CHANEL SA"
            "email_from": lead_data.get_email(),
            "phone": lead_data.get_telefono(),
            "partner_id": partner_id,  # ID del partner asociado
        }
        
        # Agregar descripción si está disponible
        descripcion = lead_data.get_descripcion()
        if descripcion:
            lead_odoo_data["description"] = descripcion
        
        # Agregar ciudad al lead
        if lead_data.city:
            lead_odoo_data["city"] = lead_data.city
        
        # Agregar país al lead - Si está vacío, usar Ecuador por defecto
        # PHP: if (isset($leadData['country_id']) && $leadData['country_id'] !== '') {
        #       $countryId = $this->getCountryId($leadData['country_id']);
        #       if ($countryId) { $mappedData['country_id'] = $countryId; }
        #     }
        country_to_search = lead_data.country_id
        if not country_to_search or not str(country_to_search).strip():
            # Si country_id está vacío, usar Ecuador como valor por defecto
            country_to_search = "Ecuador"
            print(f"ℹ️  country_id está vacío, usando Ecuador como valor por defecto para el lead")
        
        # Buscar el país (el método search_country ya maneja códigos 2/3 letras y nombres)
        country_id_final = self.odoo_client.search_country(country_to_search)
        
        # Asignar al lead si se encontró (igual que PHP)
        if country_id_final:
            lead_odoo_data["country_id"] = country_id_final
            print(f"✅✅✅ country_id ASIGNADO AL LEAD: {country_id_final} (país: {country_to_search})")
        else:
            print(f"⚠️  No se pudo encontrar el país '{country_to_search}' - el lead se creará sin country_id")
        
        # Si hay nombre de empresa, usarlo como partner_name en el lead
        empresa = lead_data.get_empresa()
        if empresa:
            lead_odoo_data["partner_name"] = empresa
        
        # Asignar al equipo de ventas (no técnicos)
        sales_team_id = self._get_sales_team_id()
        if sales_team_id:
            lead_odoo_data["team_id"] = sales_team_id
        
        # Asignar vendedor automáticamente según la ciudad
        # Prioridad: 1) user_id en los datos (si viene explícito), 2) asignación por ciudad/país, 3) no asignar
        if lead_data.user_id:
            # Si viene user_id explícito, usarlo (ya se asignó arriba)
            pass  # Ya se asignó en la línea 240
        elif lead_data.city or lead_data.country_id:
            # Si no hay user_id explícito, intentar asignar por ciudad (con fallback a país)
            # Si country_id está vacío, usar Ecuador por defecto (la función get_vendedor_por_ciudad ya lo maneja)
            country_for_vendedor = lead_data.country_id if (lead_data.country_id and str(lead_data.country_id).strip()) else "Ecuador"
            vendedor_id = get_vendedor_por_ciudad(
                ciudad=lead_data.city,
                country_id=country_for_vendedor
            )
            if vendedor_id:
                lead_odoo_data["user_id"] = vendedor_id
                if lead_data.city:
                    print(f"✅ Vendedor asignado por ciudad '{lead_data.city}': {vendedor_id}")
                elif lead_data.country_id:
                    print(f"✅ Vendedor asignado por país '{lead_data.country_id}': {vendedor_id}")
            else:
                if lead_data.city:
                    print(f"ℹ️  No hay vendedor asignado para la ciudad '{lead_data.city}'")
                elif lead_data.country_id:
                    print(f"ℹ️  No hay vendedor asignado para el país '{lead_data.country_id}'")
        
        # Agregar actividad al lead - Igual que PHP: asignar directamente al campo "actividad"
        # PHP: $camposPersonalizadosSeguros = array('actividad', ...);
        #      if (isset($leadData[$campo]) && $leadData[$campo] !== '' && $leadData[$campo] !== false) {
        #          $mappedData[$campo] = $leadData[$campo];
        #      }
        if lead_data.actividad and str(lead_data.actividad).strip():
            # Asignar directamente al campo "actividad" (tipo char en crm.lead)
            lead_odoo_data["actividad"] = lead_data.actividad
            print(f"✅✅✅ actividad ASIGNADA AL LEAD: '{lead_data.actividad}'")
        else:
            print("ℹ️  No se proporcionó actividad en el JSON")
        
        # Mapear tipo_contacto (con valores normalizados como en PHP)
        tipo_contacto = lead_data.get_tipo_contacto()
        if tipo_contacto:
            tipo_contacto_lower = tipo_contacto.lower().strip()
            # Mapeo de valores comunes a los valores que Odoo espera
            mapeo_tipo_contacto = {
                'email': 'email',
                'correo': 'email',
                'correo electrónico': 'email',
                'llamada': 'llamada',
                'telefono': 'llamada',
                'teléfono': 'llamada',
                'whatsapp': 'whatsapp',
                'videocall': 'videocall',
                'videollamada': 'videocall',
                'cualquier medio': 'cualquier medio',
                'cualquiera': 'cualquier medio'
            }
            
            # Si el valor está en el mapeo, usar el valor correcto
            if tipo_contacto_lower in mapeo_tipo_contacto:
                lead_odoo_data["tipo_contacto"] = mapeo_tipo_contacto[tipo_contacto_lower]
            elif tipo_contacto_lower in ['llamada', 'whatsapp', 'email', 'videocall', 'cualquier medio']:
                # Si ya es un valor válido, usarlo directamente
                lead_odoo_data["tipo_contacto"] = tipo_contacto_lower
            else:
                # Si no es un valor válido, intentar como campo personalizado
                lead_odoo_data["x_tipo_contacto"] = tipo_contacto
        
        # Campos de marketing
        if lead_data.source_id:
            lead_odoo_data["source_id"] = lead_data.source_id
        if lead_data.medium_id:
            lead_odoo_data["medium_id"] = lead_data.medium_id
        if lead_data.campaign_id:
            lead_odoo_data["campaign_id"] = lead_data.campaign_id
        
        # Asignación manual de equipo (si viene explícito)
        if lead_data.team_id:
            lead_odoo_data["team_id"] = lead_data.team_id
        
        # Asignación manual de vendedor (si viene explícito, tiene prioridad sobre ciudad)
        if lead_data.user_id:
            lead_odoo_data["user_id"] = lead_data.user_id
            print(f"✅ Vendedor asignado manualmente: {lead_data.user_id}")
        
        # Agregar campos personalizados desde custom_fields si existen
        if lead_data.custom_fields:
            for key, value in lead_data.custom_fields.items():
                if value not in ('', None, False):
                    lead_odoo_data[key] = value
        
        # Agregar nota interna con fecha formateada
        nota_interna = lead_data.get_nota_interna()
        if nota_interna:
            nota_formateada = self._format_internal_note(nota_interna)
            # En Odoo, el campo 'note' es para notas internas y acepta HTML
            lead_odoo_data["note"] = nota_formateada
            print(f"✅ Nota interna agregada con fecha formateada")
        
        # Log final ANTES de eliminar campos vacíos
        print(f"\n📋 RESUMEN DE DATOS ANTES DE CREAR LEAD:")
        print(f"   ✅ name: {lead_odoo_data.get('name')}")
        print(f"   ✅ email_from: {lead_odoo_data.get('email_from')}")
        print(f"   ✅ partner_id: {lead_odoo_data.get('partner_id')}")
        print(f"   {'✅' if 'country_id' in lead_odoo_data else '❌'} country_id: {lead_odoo_data.get('country_id', 'NO ASIGNADO')}")
        print(f"   {'✅' if 'industry_id' in lead_odoo_data else '❌'} industry_id: {lead_odoo_data.get('industry_id', 'NO ASIGNADO')}")
        print(f"   {'✅' if 'actividad' in lead_odoo_data else '❌'} actividad: {lead_odoo_data.get('actividad', 'NO ASIGNADO')}")
        print(f"   ✅ city: {lead_odoo_data.get('city', 'NO ASIGNADO')}")
        print(f"   ✅ team_id: {lead_odoo_data.get('team_id', 'NO ASIGNADO')}")
        print(f"   ✅ user_id: {lead_odoo_data.get('user_id', 'NO ASIGNADO')}")
        print(f"   {'✅' if 'note' in lead_odoo_data else '❌'} nota interna: {lead_odoo_data.get('note', 'NO ASIGNADA')[:50] if lead_odoo_data.get('note') else 'NO ASIGNADA'}...")
        print()
        
        # Eliminar campos vacíos (pero NUNCA eliminar country_id, industry_id o actividad si están presentes)
        campos_protegidos = ['country_id', 'industry_id', 'actividad']
        lead_odoo_data_final = {}
        
        for k, v in lead_odoo_data.items():
            # Si es un campo protegido y tiene valor, siempre incluirlo
            if k in campos_protegidos and v not in (None, False, ''):
                lead_odoo_data_final[k] = v
            # Para otros campos, eliminar solo si están vacíos
            elif v not in ('', None, False):
                lead_odoo_data_final[k] = v
        
        # Verificación final
        if lead_data.country_id and 'country_id' not in lead_odoo_data_final:
            print(f"❌❌❌ ERROR CRÍTICO: country_id NO está en los datos finales aunque se proporcionó '{lead_data.country_id}'")
        if lead_data.actividad and 'actividad' not in lead_odoo_data_final:
            print(f"❌❌❌ ERROR CRÍTICO: actividad NO está en los datos finales aunque se proporcionó '{lead_data.actividad}'")
        
        return lead_odoo_data_final
    
    def _get_industry_id(self, actividad: str) -> Optional[int]:
        """Busca el ID de la industria por nombre"""
        try:
            industry_ids = self.odoo_client.execute_kw(
                'res.partner.industry',
                'search',
                [[('name', '=ilike', actividad)]]
            )
            if industry_ids:
                return industry_ids[0]
            return None
        except:
            return None
    
    def _search_country_by_code(self, country_name: str) -> Optional[int]:
        """Busca un país por código ISO o nombre alternativo"""
        try:
            # Intentar buscar por código ISO de 2 letras (si el nombre es un código)
            if len(country_name) == 2:
                country_ids = self.odoo_client.execute_kw(
                    'res.country',
                    'search',
                    [[('code', '=ilike', country_name.upper())]]
                )
                if country_ids:
                    return country_ids[0]
            
            # Intentar búsqueda más flexible por nombre
            country_ids = self.odoo_client.execute_kw(
                'res.country',
                'search',
                [[('name', 'ilike', country_name)]]
            )
            if country_ids:
                return country_ids[0]
            
            return None
        except Exception as e:
            print(f"⚠️  Error en búsqueda alternativa de país: {str(e)}")
            return None
    
    def _format_internal_note(self, nota: str) -> str:
        """
        Formatea la nota interna con la fecha en negrita.
        Formato: <b>Fecha:</b> Nota interna
        
        Ejemplo: <b>15/01/2025 14:30:</b> El cliente solicita una demo para...
        """
        # Obtener fecha y hora actual
        fecha_actual = datetime.now()
        # Formato: DD/MM/YYYY HH:MM
        fecha_formateada = fecha_actual.strftime("%d/%m/%Y %H:%M")
        
        # Formatear con HTML: fecha en negrita seguida de la nota
        nota_html = f"<b>{fecha_formateada}:</b> {nota}"
        
        return nota_html
    
    def _get_sales_team_id(self) -> Optional[int]:
        """Busca el ID del equipo de ventas (Sales Team) en Odoo"""
        try:
            # Buscar equipos de ventas, priorizando "Sales" o "Ventas"
            # Primero intentar encontrar "Sales" o "Ventas"
            team_ids = self.odoo_client.execute_kw(
                'crm.team',
                'search',
                [[('name', '=ilike', 'Sales')]]
            )
            
            if not team_ids:
                # Si no encuentra "Sales", buscar "Ventas"
                team_ids = self.odoo_client.execute_kw(
                    'crm.team',
                    'search',
                    [[('name', '=ilike', 'Ventas')]]
                )
            
            if not team_ids:
                # Si no encuentra ninguno, buscar cualquier equipo que no sea técnico
                # Excluir equipos técnicos comunes
                all_teams = self.odoo_client.execute_kw(
                    'crm.team',
                    'search',
                    [[]]
                )
                if all_teams:
                    # Obtener información de los equipos para filtrar
                    teams_data = self.odoo_client.execute_kw(
                        'crm.team',
                        'read',
                        [all_teams, ['name']]
                    )
                    # Buscar el primer equipo que no sea técnico
                    for team in teams_data:
                        team_name_lower = team.get('name', '').lower()
                        if 'technical' not in team_name_lower and 'técnico' not in team_name_lower:
                            return team['id']
                    # Si todos son técnicos, devolver el primero
                    return all_teams[0] if all_teams else None
            
            return team_ids[0] if team_ids else None
        except Exception as e:
            print(f"⚠️  No se pudo encontrar el equipo de ventas: {str(e)}")
            return None

