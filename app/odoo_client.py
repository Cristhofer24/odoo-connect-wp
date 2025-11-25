import requests
import json
import uuid
from typing import Optional, Dict, Any, List
from app.config import settings


class OdooClient:
    """Cliente para interactuar con Odoo usando JSON-RPC"""
    
    def __init__(self):
        # Normalizar la URL (quitar trailing slash si existe)
        self.url = settings.ODOO_URL.rstrip('/')
        self.db = settings.ODOO_DB
        self.username = settings.ODOO_USERNAME
        self.password = settings.ODOO_PASSWORD
        self.uid = None
        # Construir URL del endpoint JSON-RPC
        self.jsonrpc_url = f'{self.url}/jsonrpc'
        self._authenticate()
    
    def _jsonrpc_request(self, service: str, method: str, *args) -> Any:
        """Realiza una petición JSON-RPC a Odoo"""
        payload = {
            "jsonrpc": "2.0",
            "method": "call",
            "params": {
                "service": service,
                "method": method,
                "args": list(args)
            },
            "id": str(uuid.uuid4())
        }
        
        headers = {"Content-Type": "application/json"}
        
        try:
            response = requests.post(
                self.jsonrpc_url,
                json=payload,
                headers=headers,
                timeout=30
            )
            response.raise_for_status()
            result = response.json()
            
            if "error" in result:
                error_data = result["error"]
                error_msg = error_data.get("message", "Error desconocido")
                error_code = error_data.get("code", -1)
                error_data_full = error_data.get("data", {})
                
                # Obtener información adicional del error si está disponible
                error_info = ""
                if isinstance(error_data_full, dict):
                    if "name" in error_data_full:
                        error_info = f" - {error_data_full['name']}"
                    if "debug" in error_data_full:
                        error_info += f"\nDebug: {error_data_full['debug']}"
                
                # Mensaje más descriptivo para errores de autenticación (solo durante authenticate)
                # El código 200 en Odoo puede ser "Odoo Server Error" que no siempre es autenticación
                is_auth_error = (
                    "authenticate" in str(method).lower() or 
                    ("authenticate" in str(error_msg).lower() and error_code == 200) or
                    ("access denied" in str(error_msg).lower()) or
                    ("permission" in str(error_msg).lower())
                )
                
                if is_auth_error:
                    raise Exception(
                        f"Error de autenticación en Odoo [{error_code}]: {error_msg}{error_info}\n"
                        f"Verifica:\n"
                        f"  - Base de datos '{self.db}' existe\n"
                        f"  - Usuario '{self.username}' es correcto\n"
                        f"  - Contraseña es correcta (o API key si usas Odoo.com)\n"
                        f"  - El usuario tiene permisos en la base de datos\n"
                        f"  - URL del endpoint: {self.jsonrpc_url}"
                    )
                
                # Para otros errores, mostrar el mensaje completo
                full_error = f"Error JSON-RPC [{error_code}]: {error_msg}{error_info}"
                if error_data_full:
                    full_error += f"\nDatos del error: {error_data_full}"
                raise Exception(full_error)
            
            return result.get("result")
        except requests.exceptions.SSLError as e:
            raise Exception(
                f"Error SSL al conectar con {self.url}. "
                f"Si es Odoo.com, verifica que la URL sea correcta (https://tu-instancia.odoo.com)"
            )
        except requests.exceptions.ConnectionError as e:
            raise Exception(
                f"No se puede conectar a {self.url}. "
                f"Verifica que la URL sea correcta y que Odoo esté accesible."
            )
        except requests.exceptions.RequestException as e:
            raise Exception(f"Error en la petición HTTP a {self.jsonrpc_url}: {str(e)}")
        except json.JSONDecodeError as e:
            raise Exception(f"Error al decodificar JSON de la respuesta: {str(e)}")
    
    def _authenticate(self):
        """Autentica el usuario en Odoo"""
        try:
            # Verificar que la URL sea accesible primero
            try:
                test_response = requests.get(self.url, timeout=5)
            except requests.exceptions.RequestException as e:
                raise Exception(
                    f"No se puede conectar a Odoo en {self.url}. "
                    f"Verifica que la URL sea correcta y que Odoo esté ejecutándose. "
                    f"Error: {str(e)}"
                )
            
            # Intentar autenticación
            self.uid = self._jsonrpc_request(
                "common",
                "authenticate",
                self.db,
                self.username,
                self.password,
                {}
            )
            
            if not self.uid:
                # Intentar obtener más información del error
                error_details = ""
                try:
                    # Hacer una petición de prueba para ver el error completo
                    test_payload = {
                        "jsonrpc": "2.0",
                        "method": "call",
                        "params": {
                            "service": "common",
                            "method": "authenticate",
                            "args": [self.db, self.username, self.password, {}]
                        },
                        "id": "test"
                    }
                    test_response = requests.post(
                        self.jsonrpc_url,
                        json=test_payload,
                        headers={"Content-Type": "application/json"},
                        timeout=10
                    )
                    test_result = test_response.json()
                    if "error" in test_result:
                        error_details = f"\nError detallado: {test_result['error']}"
                except:
                    pass
                
                raise Exception(
                    f"Error de autenticación en Odoo.{error_details}\n"
                    f"Verifica las credenciales:\n"
                    f"  - Base de datos: {self.db}\n"
                    f"  - Usuario: {self.username}\n"
                    f"  - URL: {self.url}\n"
                    f"  - API Key/Contraseña: {'*' * 10}... (longitud: {len(self.password)})\n"
                    f"\n💡 Soluciones:\n"
                    f"  1. Verifica que la API key no haya expirado\n"
                    f"  2. Genera una nueva API key en Odoo (Configuración → Preferencias → API Keys)\n"
                    f"  3. Verifica que el usuario tenga permisos en la base de datos\n"
                    f"  4. Reinicia el servidor después de actualizar el .env"
                )
            
            print(f"✅ Autenticado exitosamente en Odoo. UID: {self.uid}")
        except Exception as e:
            error_msg = str(e)
            # Si el error ya contiene información detallada, no agregar más
            if "No se puede conectar" in error_msg or "Error de autenticación" in error_msg:
                raise Exception(f"Error al conectar con Odoo: {error_msg}")
            else:
                # Error genérico, agregar información de contexto
                raise Exception(
                    f"Error al conectar con Odoo: {error_msg}\n"
                    f"Verifica:\n"
                    f"  - URL: {self.url}\n"
                    f"  - Base de datos: {self.db}\n"
                    f"  - Usuario: {self.username}\n"
                    f"  - Que Odoo esté ejecutándose y accesible"
                )
    
    def execute_kw(self, model: str, method: str, args: List, kwargs: Dict = None) -> Any:
        """Ejecuta un método en un modelo de Odoo usando execute_kw"""
        if kwargs is None:
            kwargs = {}
        
        # Verificar que tenemos un UID válido
        if not self.uid:
            raise Exception("No se ha autenticado correctamente. El UID no está disponible.")
        
        try:
            return self._jsonrpc_request(
                "object",
                "execute_kw",
                self.db,
                self.uid,
                self.password,
                model,
                method,
                args,
                kwargs
            )
        except Exception as e:
            error_msg = str(e)
            # Si es un error de autenticación, intentar reautenticar una vez
            if "autenticación" in error_msg.lower() or "authentication" in error_msg.lower():
                print("⚠️  Error de autenticación detectado, intentando reautenticar...")
                try:
                    self._authenticate()
                    # Reintentar la operación después de reautenticar
                    return self._jsonrpc_request(
                        "object",
                        "execute_kw",
                        self.db,
                        self.uid,
                        self.password,
                        model,
                        method,
                        args,
                        kwargs
                    )
                except Exception as retry_error:
                    raise Exception(f"Error al ejecutar {method} en {model} (después de reintento): {str(retry_error)}")
            else:
                raise Exception(f"Error al ejecutar {method} en {model}: {error_msg}")
    
    def search_country(self, country_name: str) -> Optional[int]:
        """
        Busca el ID de un país por código o nombre (igual que PHP)
        Prioridad: 1) Código 2 letras, 2) Código 3 letras, 3) Nombre
        """
        try:
            # Si ya es un número, asumir que es un ID
            if isinstance(country_name, int) or (isinstance(country_name, str) and country_name.isdigit()):
                return int(country_name)
            
            if not country_name or not str(country_name).strip():
                return None
            
            country_name = str(country_name).strip()
            country_upper = country_name.upper()
            
            # 1. Buscar por código de 2 letras primero (ej: "ES", "EC")
            if len(country_upper) >= 2:
                country_code_2 = country_upper[:2]
                country_ids = self.execute_kw(
                    'res.country',
                    'search',
                    [[('code', '=', country_code_2)]]
                )
                if country_ids:
                    print(f"✅ País encontrado por código 2 letras '{country_code_2}': ID {country_ids[0]}")
                    return country_ids[0]
            
            # 2. Buscar por código de 3 letras (ej: "ESP", "ECU")
            if len(country_upper) >= 3:
                country_code_3 = country_upper[:3]
                country_ids = self.execute_kw(
                    'res.country',
                    'search',
                    [[('code', '=', country_code_3)]]
                )
                if country_ids:
                    print(f"✅ País encontrado por código 3 letras '{country_code_3}': ID {country_ids[0]}")
                    return country_ids[0]
            
            # 3. Si no se encuentra por código, buscar por nombre (ilike = case insensitive contains)
            country_ids = self.execute_kw(
                'res.country',
                'search',
                [[('name', 'ilike', country_name)]]
            )
            if country_ids:
                print(f"✅ País encontrado por nombre '{country_name}': ID {country_ids[0]}")
                return country_ids[0]
            
            print(f"⚠️  No se pudo encontrar el país '{country_name}' en Odoo")
            return None
        except Exception as e:
            print(f"⚠️  Error al buscar el país '{country_name}': {str(e)}")
            return None
    
    def search_or_create_partner(self, partner_data: Dict) -> int:
        """Busca o crea un partner (contacto/empresa) en Odoo"""
        try:
            # Buscar si existe el partner por email o nombre
            domain = []
            if partner_data.get('email'):
                domain.append(('email', '=', partner_data['email']))
            elif partner_data.get('name'):
                domain.append(('name', '=', partner_data['name']))
            
            if domain:
                partner_ids = self.execute_kw(
                    'res.partner',
                    'search',
                    [domain]
                )
                
                if partner_ids:
                    # Actualizar el partner existente
                    self.execute_kw(
                        'res.partner',
                        'write',
                        [partner_ids, partner_data]
                    )
                    return partner_ids[0]
            
            # Crear nuevo partner
            partner_id = self.execute_kw(
                'res.partner',
                'create',
                [partner_data]
            )
            return partner_id
            
        except Exception as e:
            raise Exception(f"Error al buscar/crear partner: {str(e)}")
    
    def create_lead(self, lead_data: Dict) -> int:
        """Crea un lead (oportunidad) en Odoo"""
        try:
            # Log de los datos que se van a enviar (sin contraseñas)
            print(f"📝 Creando lead con datos: { {k: v for k, v in lead_data.items() if 'password' not in k.lower()} }")
            
            lead_id = self.execute_kw(
                'crm.lead',
                'create',
                [lead_data]
            )
            print(f"✅ Lead creado exitosamente con ID: {lead_id}")
            return lead_id
        except Exception as e:
            error_msg = str(e)
            print(f"❌ Error al crear lead: {error_msg}")
            print(f"📋 Datos enviados: {lead_data}")
            
            # Si el error menciona campos que no existen, intentar sin campos opcionales
            if "field" in error_msg.lower() or "does not exist" in error_msg.lower():
                print("⚠️  Posible campo inexistente detectado, intentando sin campos opcionales...")
                # Crear una copia con campos esenciales
                minimal_lead_data = {
                    "name": lead_data.get("name"),
                    "email_from": lead_data.get("email_from"),
                    "partner_id": lead_data.get("partner_id"),
                }
                
                # Agregar campos básicos que siempre existen
                if "phone" in lead_data and lead_data["phone"]:
                    minimal_lead_data["phone"] = lead_data["phone"]
                if "city" in lead_data and lead_data["city"]:
                    minimal_lead_data["city"] = lead_data["city"]
                
                # COUNTRY_ID es CRÍTICO - siempre incluirlo si está disponible
                if "country_id" in lead_data and lead_data["country_id"]:
                    minimal_lead_data["country_id"] = lead_data["country_id"]
                    print(f"✅ Incluyendo country_id en datos mínimos: {lead_data['country_id']}")
                else:
                    print(f"⚠️  country_id NO está disponible en lead_data para incluir en datos mínimos")
                
                # ACTIVIDAD - incluirla si está disponible (campo "actividad" tipo char)
                if "actividad" in lead_data and lead_data["actividad"]:
                    minimal_lead_data["actividad"] = lead_data["actividad"]
                    print(f"✅ Incluyendo actividad en datos mínimos: {lead_data['actividad']}")
                elif "industry_id" in lead_data and lead_data["industry_id"]:
                    minimal_lead_data["industry_id"] = lead_data["industry_id"]
                    print(f"✅ Incluyendo industry_id en datos mínimos: {lead_data['industry_id']}")
                else:
                    print(f"⚠️  actividad/industry_id NO está disponible en lead_data")
                
                # Otros campos opcionales importantes
                if "partner_name" in lead_data and lead_data["partner_name"]:
                    minimal_lead_data["partner_name"] = lead_data["partner_name"]
                if "team_id" in lead_data and lead_data["team_id"]:
                    minimal_lead_data["team_id"] = lead_data["team_id"]
                if "user_id" in lead_data and lead_data["user_id"]:
                    minimal_lead_data["user_id"] = lead_data["user_id"]
                if "lang" in lead_data and lead_data["lang"]:
                    minimal_lead_data["lang"] = lead_data["lang"]
                
                try:
                    print(f"📝 Reintentando con datos mínimos: {minimal_lead_data}")
                    lead_id = self.execute_kw(
                        'crm.lead',
                        'create',
                        [minimal_lead_data]
                    )
                    print(f"✅ Lead creado exitosamente con datos mínimos. ID: {lead_id}")
                    return lead_id
                except Exception as retry_error:
                    raise Exception(f"Error al crear lead (incluso con datos mínimos): {str(retry_error)}")
            
            raise Exception(f"Error al crear lead: {error_msg}")

