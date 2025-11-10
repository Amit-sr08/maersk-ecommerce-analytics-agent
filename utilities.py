"""
Smart Utilities Module
Provides translations, location lookups, and other utility functions
"""
import pycountry
from geopy.geocoders import Nominatim
from typing import Optional, Dict, Tuple
import logging
from config import ENABLE_TRANSLATIONS, ENABLE_LOCATION_LOOKUP

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class Utilities:
    """Smart utilities for enhanced user experience"""
    
    def __init__(self):
        self.geolocator = Nominatim(user_agent="ecommerce_agent") if ENABLE_LOCATION_LOOKUP else None
        self.location_cache: Dict[str, Dict] = {}
        
    def translate_category(self, category: str, target_lang: str = 'pt') -> str:
        """Translate product category to Portuguese"""
        if not ENABLE_TRANSLATIONS:
            return category
        
        translations = {
            'electronics': 'eletrônicos',
            'furniture': 'móveis',
            'home_appliances': 'eletrodomésticos',
            'sports_leisure': 'esportes e lazer',
            'computers': 'informática',
            'toys': 'brinquedos',
            'garden_tools': 'ferramentas de jardim',
            'auto': 'automotivo',
            'health_beauty': 'beleza e saúde',
            'books': 'livros'
        }
        
        if target_lang == 'pt':
            return translations.get(category.lower(), category)
        return category
    
    def get_location_info(self, zip_code: str, country: str = 'BR') -> Optional[Dict]:
        """Get location information from zip code"""
        if not ENABLE_LOCATION_LOOKUP:
            return None
        
        cache_key = f"{zip_code}_{country}"
        if cache_key in self.location_cache:
            return self.location_cache[cache_key]
        
        try:
            # For Brazilian zip codes (CEP format: XXXXX-XXX or XXXXXXXX)
            zip_clean = zip_code.replace('-', '').strip()
            
            if len(zip_clean) == 8 and zip_clean.isdigit():
                # Format as Brazilian CEP
                formatted_zip = f"{zip_clean[:5]}-{zip_clean[5:]}"
                
                # Try to get location info (this is a simplified version)
                # In production, you'd use a Brazilian CEP API like ViaCEP
                location_info = {
                    'zip_code': formatted_zip,
                    'country': 'Brazil',
                    'country_code': 'BR',
                    'note': 'Full location details would require a Brazilian CEP API'
                }
                
                self.location_cache[cache_key] = location_info
                return location_info
        except Exception as e:
            logger.error(f"Error getting location info: {e}")
        
        return None
    
    def get_state_info(self, state_code: str) -> Optional[Dict]:
        """Get information about a Brazilian state"""
        state_info = {
            'AC': {'name': 'Acre', 'region': 'North', 'capital': 'Rio Branco'},
            'AL': {'name': 'Alagoas', 'region': 'Northeast', 'capital': 'Maceió'},
            'AP': {'name': 'Amapá', 'region': 'North', 'capital': 'Macapá'},
            'AM': {'name': 'Amazonas', 'region': 'North', 'capital': 'Manaus'},
            'BA': {'name': 'Bahia', 'region': 'Northeast', 'capital': 'Salvador'},
            'CE': {'name': 'Ceará', 'region': 'Northeast', 'capital': 'Fortaleza'},
            'DF': {'name': 'Distrito Federal', 'region': 'Central-West', 'capital': 'Brasília'},
            'ES': {'name': 'Espírito Santo', 'region': 'Southeast', 'capital': 'Vitória'},
            'GO': {'name': 'Goiás', 'region': 'Central-West', 'capital': 'Goiânia'},
            'MA': {'name': 'Maranhão', 'region': 'Northeast', 'capital': 'São Luís'},
            'MT': {'name': 'Mato Grosso', 'region': 'Central-West', 'capital': 'Cuiabá'},
            'MS': {'name': 'Mato Grosso do Sul', 'region': 'Central-West', 'capital': 'Campo Grande'},
            'MG': {'name': 'Minas Gerais', 'region': 'Southeast', 'capital': 'Belo Horizonte'},
            'PA': {'name': 'Pará', 'region': 'North', 'capital': 'Belém'},
            'PB': {'name': 'Paraíba', 'region': 'Northeast', 'capital': 'João Pessoa'},
            'PR': {'name': 'Paraná', 'region': 'South', 'capital': 'Curitiba'},
            'PE': {'name': 'Pernambuco', 'region': 'Northeast', 'capital': 'Recife'},
            'PI': {'name': 'Piauí', 'region': 'Northeast', 'capital': 'Teresina'},
            'RJ': {'name': 'Rio de Janeiro', 'region': 'Southeast', 'capital': 'Rio de Janeiro'},
            'RN': {'name': 'Rio Grande do Norte', 'region': 'Northeast', 'capital': 'Natal'},
            'RS': {'name': 'Rio Grande do Sul', 'region': 'South', 'capital': 'Porto Alegre'},
            'RO': {'name': 'Rondônia', 'region': 'North', 'capital': 'Porto Velho'},
            'RR': {'name': 'Roraima', 'region': 'North', 'capital': 'Boa Vista'},
            'SC': {'name': 'Santa Catarina', 'region': 'South', 'capital': 'Florianópolis'},
            'SP': {'name': 'São Paulo', 'region': 'Southeast', 'capital': 'São Paulo'},
            'SE': {'name': 'Sergipe', 'region': 'Northeast', 'capital': 'Aracaju'},
            'TO': {'name': 'Tocantins', 'region': 'North', 'capital': 'Palmas'}
        }
        
        return state_info.get(state_code.upper())
    
    def format_currency(self, value: float, currency: str = 'BRL') -> str:
        """Format value as currency"""
        if currency == 'BRL':
            return f"R$ {value:,.2f}".replace(',', 'X').replace('.', ',').replace('X', '.')
        return f"{currency} {value:,.2f}"
    
    def format_number(self, value: float, decimals: int = 2) -> str:
        """Format number with thousand separators"""
        return f"{value:,.{decimals}f}".replace(',', 'X').replace('.', ',').replace('X', '.')
    
    def get_time_period_description(self, period: str) -> str:
        """Get human-readable time period description"""
        descriptions = {
            'q1': 'First Quarter (January - March)',
            'q2': 'Second Quarter (April - June)',
            'q3': 'Third Quarter (July - September)',
            'q4': 'Fourth Quarter (October - December)',
            'ytd': 'Year to Date',
            'mtd': 'Month to Date',
            'last_month': 'Last Month',
            'last_quarter': 'Last Quarter',
            'last_year': 'Last Year'
        }
        return descriptions.get(period.lower(), period)

