import re
import logging
from typing import List, Dict, Any

logger = logging.getLogger(__name__)

def extract_iocs_from_text(text: str) -> List[str]:
    """Extraer Indicadores de Compromiso (IOCs) del texto."""
    iocs = []
    
    patterns = {
        'ip': r'\b(?:[0-9]{1,3}\.){3}[0-9]{1,3}\b',
        'domain': r'\b[a-zA-Z0-9]([a-zA-Z0-9\-]{0,61}[a-zA-Z0-9])?\.([a-zA-Z]{2,})\b',
        'hash': r'\b[a-fA-F0-9]{32,64}\b',
        'email': r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
    }
    
    for ioc_type, pattern in patterns.items():
        matches = re.findall(pattern, text)
        iocs.extend([f"{ioc_type}:{match}" for match in matches[:3]])
        
    return iocs

def calculate_risk_level(score: int) -> str:
    """Calcular nivel de riesgo basado en score."""
    if score >= 80:
        return 'critical'
    elif score >= 60:
        return 'high'
    elif score >= 40:
        return 'medium'
    else:
        return 'low'

def sanitize_domain(domain: str) -> str:
    """Sanitizar dominio para análisis."""
    domain = domain.lower().strip()
    if domain.startswith(('http://', 'https://')):
        domain = domain.split('//', 1)[1]
    if domain.startswith('www.'):
        domain = domain[4:]
    return domain.split('/')[0]
