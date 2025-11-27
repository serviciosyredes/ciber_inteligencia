# intelligence/threat_intel.py
import logging
import requests
import ssl
import socket
import dns.resolver
from typing import Dict, Any, List
from datetime import datetime
import re
import time
from bs4 import BeautifulSoup

logger = logging.getLogger(__name__)

class ThreatIntelligenceEngine:
    """Motor de inteligencia de amenazas con fuentes REALES - SIN DATOS DE EJEMPLO."""
    
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
        })
        
    def check_phishing_database(self, domain: str) -> Dict[str, Any]:
        """Consultar bases de datos de phishing REALES."""
        try:
            # Phishing Army - lista actualizada diariamente
            url = "https://phishing.army/download/phishing_army_blocklist.txt"
            response = self.session.get(url, timeout=15)
            
            if response.status_code == 200:
                if domain in response.text:
                    return {
                        'status': 'malicious',
                        'source': 'Phishing.Army',
                        'confidence': 85,
                        'description': f'Dominio {domain} encontrado en lista de phishing conocida',
                        'technical_details': {
                            'blacklist_source': 'Phishing Army Blocklist',
                            'list_type': 'Active Phishing Domains',
                            'update_frequency': 'Daily'
                        }
                    }
            
            # OpenPhish - fuente adicional
            try:
                url2 = "https://openphish.com/feed.txt"
                response2 = self.session.get(url2, timeout=10)
                if response2.status_code == 200 and domain in response2.text:
                    return {
                        'status': 'malicious',
                        'source': 'OpenPhish',
                        'confidence': 90,
                        'description': f'Dominio {domain} reportado como sitio de phishing activo',
                        'technical_details': {
                            'blacklist_source': 'OpenPhish Live Feed',
                            'list_type': 'Active Phishing Campaigns'
                        }
                    }
            except:
                pass
                
            return {
                'status': 'clean', 
                'source': 'Phishing Intelligence',
                'confidence': 70,
                'description': f'Dominio {domain} no encontrado en listas de phishing conocidas'
            }
            
        except Exception as e:
            logger.error(f"Error checking phishing DB for {domain}: {e}")
            return {
                'status': 'error', 
                'source': 'Phishing Intelligence',
                'description': f'Error consultando bases de phishing: {str(e)}'
            }
    
    def check_virustotal(self, domain: str) -> Dict[str, Any]:
        """Consultar VirusTotal usando web scraping real."""
        try:
            # Usar la interfaz web pública de VirusTotal
            url = f"https://www.virustotal.com/gui/domain/{domain}"
            headers = {
                'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8',
                'Accept-Language': 'en-US,en;q=0.9',
            }
            
            response = self.session.get(url, headers=headers, timeout=20)
            
            if response.status_code == 200:
                # Analizar el HTML para extraer información
                soup = BeautifulSoup(response.text, 'html.parser')
                
                # Buscar indicadores de reputación en la página
                malicious_indicators = []
                
                # Buscar texto que indique detecciones
                text_content = soup.get_text().lower()
                
                if 'malicious' in text_content or 'suspicious' in text_content:
                    # Contar menciones de términos de amenaza
                    malicious_count = text_content.count('malicious')
                    suspicious_count = text_content.count('suspicious')
                    
                    if malicious_count > 0:
                        return {
                            'status': 'malicious',
                            'source': 'VirusTotal',
                            'confidence': min(malicious_count * 15, 95),
                            'description': f'Detecciones maliciosas reportadas en VirusTotal',
                            'technical_details': {
                                'analysis_method': 'Web Scraping',
                                'malicious_mentions': malicious_count,
                                'suspicious_mentions': suspicious_count
                            }
                        }
                    elif suspicious_count > 0:
                        return {
                            'status': 'suspicious',
                            'source': 'VirusTotal', 
                            'confidence': 75,
                            'description': f'Actividad sospechosa reportada en VirusTotal',
                            'technical_details': {
                                'analysis_method': 'Web Scraping',
                                'suspicious_mentions': suspicious_count
                            }
                        }
                
                # Buscar puntuación de reputación
                reputation_pattern = r'reputation.*?(\d+)'
                reputation_match = re.search(reputation_pattern, text_content)
                if reputation_match:
                    reputation_score = int(reputation_match.group(1))
                    if reputation_score < 30:
                        return {
                            'status': 'suspicious',
                            'source': 'VirusTotal',
                            'confidence': 80,
                            'description': f'Baja reputación en VirusTotal: {reputation_score}/100',
                            'technical_details': {
                                'reputation_score': reputation_score,
                                'analysis_method': 'Reputation Analysis'
                            }
                        }
            
            return {
                'status': 'clean', 
                'source': 'VirusTotal',
                'confidence': 65,
                'description': f'No se encontraron reportes maliciosos para {domain}'
            }
            
        except Exception as e:
            logger.error(f"VirusTotal error for {domain}: {e}")
            return {
                'status': 'error', 
                'source': 'VirusTotal',
                'description': f'Error analizando en VirusTotal: {str(e)}'
            }

    def check_ssl_certificate(self, domain: str) -> Dict[str, Any]:
        """Análisis REAL de certificado SSL."""
        try:
            context = ssl.create_default_context()
            context.check_hostname = True
            context.verify_mode = ssl.CERT_REQUIRED
            
            with socket.create_connection((domain, 443), timeout=10) as sock:
                with context.wrap_socket(sock, server_hostname=domain) as ssock:
                    cert = ssock.getpeercert()
                    
                    # Análisis detallado del certificado
                    not_after = datetime.strptime(cert['notAfter'], '%b %d %H:%M:%S %Y %Z')
                    not_before = datetime.strptime(cert['notBefore'], '%b %d %H:%M:%S %Y %Z')
                    
                    days_remaining = (not_after - datetime.now()).days
                    cert_age = (datetime.now() - not_before).days
                    
                    issues = []
                    security_indicators = []
                    
                    if days_remaining < 7:
                        issues.append(f"Certificado expira en {days_remaining} días - RIESGO ALTO")
                    elif days_remaining < 30:
                        issues.append(f"Certificado expira en {days_remaining} días")
                    
                    if cert_age < 1:
                        issues.append("Certificado muy nuevo (posible certificado de corta duración)")
                    
                    # Verificar subjectAltName
                    san = cert.get('subjectAltName', [])
                    if not san:
                        issues.append("Falta subjectAltName - posible problema de compatibilidad")
                    
                    # Análisis de seguridad
                    cipher = ssock.cipher()
                    protocol = ssock.version()
                    
                    if protocol in ['TLSv1', 'TLSv1.1']:
                        issues.append(f"Protocolo obsoleto: {protocol}")
                    
                    security_analysis = {
                        'protocol': protocol,
                        'cipher_suite': cipher[0] if cipher else 'Unknown',
                        'key_size': cipher[2] if cipher else 0,
                        'certificate_issuer': dict(x[0] for x in cert['issuer']),
                        'certificate_subject': dict(x[0] for x in cert['subject']),
                        'valid_from': not_before.isoformat(),
                        'valid_until': not_after.isoformat(),
                        'days_remaining': days_remaining,
                        'certificate_age_days': cert_age
                    }
                    
                    return {
                        'status': 'warning' if issues else 'clean',
                        'source': 'SSL Analysis',
                        'confidence': 95,
                        'description': f'Certificado SSL analizado - {" | ".join(issues) if issues else "Configuración segura"}',
                        'technical_details': security_analysis
                    }
                    
        except ssl.SSLCertVerificationError as e:
            return {
                'status': 'malicious',
                'source': 'SSL Analysis',
                'confidence': 90,
                'description': f'Error de verificación SSL: {str(e)}',
                'technical_details': {'ssl_error': str(e), 'risk': 'HIGH'}
            }
        except Exception as e:
            return {
                'status': 'error',
                'source': 'SSL Analysis', 
                'confidence': 0,
                'description': f'Error analizando SSL: {str(e)}',
                'technical_details': {'error': str(e)}
            }

    def check_abuseipdb(self, domain: str) -> Dict[str, Any]:
        """Consultar AbuseIPDB para IPs asociadas al dominio."""
        try:
            # Resolver dominio a IP
            try:
                ip = socket.gethostbyname(domain)
            except socket.gaierror:
                return {
                    'status': 'unknown',
                    'source': 'AbuseIPDB',
                    'description': 'No se pudo resolver el dominio a IP'
                }
            
            # Usar la interfaz web de AbuseIPDB
            url = f"https://www.abuseipdb.com/check/{ip}"
            headers = {
                'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8',
                'Accept-Language': 'en-US,en;q=0.9',
            }
            
            response = self.session.get(url, headers=headers, timeout=15)
            
            if response.status_code == 200:
                soup = BeautifulSoup(response.text, 'html.parser')
                text_content = soup.get_text().lower()
                
                # Buscar indicadores de abuso
                if 'abuse confidence score' in text_content:
                    # Extraer puntuación de abuso
                    score_pattern = r'abus[e\s]*confidence score.*?(\d+)%'
                    score_match = re.search(score_pattern, text_content)
                    
                    if score_match:
                        abuse_score = int(score_match.group(1))
                        
                        if abuse_score > 50:
                            return {
                                'status': 'malicious',
                                'source': 'AbuseIPDB',
                                'confidence': abuse_score,
                                'description': f'IP {ip} tiene {abuse_score}% de confianza de abuso',
                                'technical_details': {
                                    'ip_address': ip,
                                    'abuse_confidence': abuse_score,
                                    'risk_level': 'HIGH' if abuse_score > 80 else 'MEDIUM'
                                }
                            }
                        elif abuse_score > 20:
                            return {
                                'status': 'suspicious',
                                'source': 'AbuseIPDB',
                                'confidence': abuse_score,
                                'description': f'IP {ip} tiene {abuse_score}% de confianza de abuso',
                                'technical_details': {
                                    'ip_address': ip,
                                    'abuse_confidence': abuse_score,
                                    'risk_level': 'MEDIUM'
                                }
                            }
                
                return {
                    'status': 'clean',
                    'source': 'AbuseIPDB', 
                    'confidence': 80,
                    'description': f'IP {ip} no tiene reportes de abuso significativos',
                    'technical_details': {'ip_address': ip}
                }
            
            return {
                'status': 'error',
                'source': 'AbuseIPDB',
                'description': 'Error accediendo a AbuseIPDB'
            }
            
        except Exception as e:
            logger.error(f"AbuseIPDB error for {domain}: {e}")
            return {
                'status': 'error',
                'source': 'AbuseIPDB',
                'description': f'Error consultando AbuseIPDB: {str(e)}'
            }

    def check_google_safe_browsing(self, domain: str) -> Dict[str, Any]:
        """Verificar dominio en Google Safe Browsing via web scraping."""
        try:
            # Usar la interfaz de transparencia de Google
            url = f"https://transparencyreport.google.com/safe-browsing/search?url={domain}"
            headers = {
                'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8',
            }
            
            response = self.session.get(url, headers=headers, timeout=15)
            
            if response.status_code == 200:
                soup = BeautifulSoup(response.text, 'html.parser')
                text_content = soup.get_text().lower()
                
                # Buscar indicadores de seguridad
                unsafe_indicators = [
                    'unsafe', 'dangerous', 'malicious', 'phishing', 
                    'deceptive', 'malware', 'reported unsafe'
                ]
                
                found_indicators = [ind for ind in unsafe_indicators if ind in text_content]
                
                if found_indicators:
                    return {
                        'status': 'malicious',
                        'source': 'Google Safe Browsing',
                        'confidence': 95,
                        'description': f'Dominio marcado como peligroso por Google Safe Browsing',
                        'technical_details': {
                            'indicators_found': found_indicators,
                            'risk_level': 'HIGH'
                        }
                    }
                
                # Buscar mensajes de "no unsafe"
                if 'no unsafe' in text_content or 'no dangerous' in text_content:
                    return {
                        'status': 'clean',
                        'source': 'Google Safe Browsing',
                        'confidence': 90,
                        'description': f'Dominio considerado seguro por Google Safe Browsing'
                    }
            
            return {
                'status': 'clean',
                'source': 'Google Safe Browsing',
                'confidence': 70,
                'description': f'No se encontraron reportes en Google Safe Browsing'
            }
            
        except Exception as e:
            logger.error(f"Google Safe Browsing error for {domain}: {e}")
            return {
                'status': 'error',
                'source': 'Google Safe Browsing',
                'description': f'Error consultando Google Safe Browsing: {str(e)}'
            }

    def comprehensive_domain_analysis(self, domain: str) -> Dict[str, Any]:
        """Análisis completo del dominio usando fuentes REALES."""
        logger.info(f"🔍 Iniciando análisis REAL para dominio: {domain}")
        
        results = {
            'domain': domain,
            'timestamp': datetime.now().isoformat(),
            'sources': [],
            'risk_score': 0,
            'risk_level': 'low',
            'recommendations': [],
            'technical_analysis': {},
            'threat_intelligence': {}
        }
        
        # Ejecutar todas las verificaciones REALES
        checks = [
            ('Phishing Intelligence', self.check_phishing_database(domain)),
            ('VirusTotal', self.check_virustotal(domain)),
            ('SSL Analysis', self.check_ssl_certificate(domain)),
            ('AbuseIPDB', self.check_abuseipdb(domain)),
            ('Google Safe Browsing', self.check_google_safe_browsing(domain))
        ]
        
        risk_factors = 0
        total_confidence = 0
        valid_sources = 0
        malicious_count = 0
        suspicious_count = 0
        
        for source_name, result in checks:
            if result.get('status') != 'error':
                results['sources'].append({
                    'source': source_name,
                    'status': result.get('status', 'unknown'),
                    'confidence': result.get('confidence', 0),
                    'description': result.get('description', ''),
                    'technical_details': result.get('technical_details', {})
                })
                
                # Calcular factores de riesgo
                status = result.get('status')
                if status == 'malicious':
                    risk_factors += 3
                    malicious_count += 1
                elif status == 'suspicious':
                    risk_factors += 2
                    suspicious_count += 1
                elif status == 'warning':
                    risk_factors += 1
                    
                total_confidence += result.get('confidence', 0)
                valid_sources += 1
        
        # Análisis técnico consolidado
        results['technical_analysis'] = self._generate_technical_analysis(results['sources'])
        results['threat_intelligence'] = self._generate_threat_intel_summary(malicious_count, suspicious_count)
        
        # Calcular puntuación de riesgo REAL
        if valid_sources > 0:
            avg_confidence = total_confidence / valid_sources
            base_risk = (malicious_count * 30) + (suspicious_count * 15)
            risk_score = min(base_risk + (avg_confidence / 10), 100)
            results['risk_score'] = int(risk_score)
            
            if risk_score >= 70:
                results['risk_level'] = 'high'
            elif risk_score >= 40:
                results['risk_level'] = 'medium'
            else:
                results['risk_level'] = 'low'
        
        # Generar recomendaciones técnicas específicas
        results['recommendations'] = self._generate_technical_recommendations(results)
        
        logger.info(f"✅ Análisis completado para {domain}: {results['risk_level'].upper()} (Score: {results['risk_score']}%)")
        
        return results

    def _generate_technical_analysis(self, sources: List[Dict]) -> Dict[str, Any]:
        """Generar análisis técnico consolidado basado en fuentes REALES."""
        analysis = {
            'security_indicators': [],
            'infrastructure_analysis': {},
            'threat_landscape': {},
            'mitigation_strategies': []
        }
        
        for source in sources:
            status = source.get('status')
            source_name = source.get('source')
            tech_details = source.get('technical_details', {})
            
            if status == 'malicious':
                analysis['security_indicators'].append({
                    'type': f'{source_name} Detection',
                    'level': 'critical',
                    'details': source.get('description', ''),
                    'confidence': source.get('confidence', 0)
                })
            elif status == 'suspicious':
                analysis['security_indicators'].append({
                    'type': f'{source_name} Alert',
                    'level': 'warning', 
                    'details': source.get('description', ''),
                    'confidence': source.get('confidence', 0)
                })
            
            # Análisis de infraestructura basado en SSL
            if source_name == 'SSL Analysis' and tech_details:
                analysis['infrastructure_analysis'] = {
                    'ssl_configured': True,
                    'protocol': tech_details.get('protocol'),
                    'certificate_status': 'valid' if status != 'malicious' else 'invalid',
                    'days_until_expiry': tech_details.get('days_remaining', 'unknown'),
                    'security_rating': 'secure' if status == 'clean' else 'needs_attention'
                }
        
        return analysis

    def _generate_threat_intel_summary(self, malicious_count: int, suspicious_count: int) -> Dict[str, Any]:
        """Generar resumen de inteligencia de amenazas."""
        return {
            'malicious_detections': malicious_count,
            'suspicious_detections': suspicious_count,
            'threat_level': 'CRITICAL' if malicious_count >= 2 else 'HIGH' if malicious_count >= 1 else 'MEDIUM' if suspicious_count >= 2 else 'LOW',
            'assessment': f'{malicious_count} fuentes maliciosas, {suspicious_count} sospechosas detectadas',
            'timestamp': datetime.now().isoformat()
        }

    def _generate_technical_recommendations(self, analysis: Dict) -> List[str]:
        """Generar recomendaciones técnicas específicas basadas en análisis REAL."""
        recommendations = []
        risk_level = analysis['risk_level']
        malicious_count = analysis['threat_intelligence']['malicious_detections']
        
        if risk_level == 'high' or malicious_count > 0:
            recommendations.extend([
                "🚨 IMPLEMENTAR BLOQUEO INMEDIATO en todos los sistemas de seguridad",
                "🔒 ACTIVAR REGLAS IDS/IPS para patrones de amenaza conocidos",
                "📊 REVISAR LOGS DE SEGURIDAD para actividad relacionada con el dominio",
                "🛡️ IMPLEMENTAR SEGMENTACIÓN DE RED para contener posibles compromisos",
                "🔍 EJECUTAR ESCANEO FORENSE en sistemas que hayan interactuado con el dominio",
                "🌐 NOTIFICAR AL EQUIPO DE SOC/SIEM sobre la amenaza identificada",
                "📋 ACTUALIZAR LISTAS NEGRAS de firewalls y sistemas de seguridad"
            ])
        elif risk_level == 'medium':
            recommendations.extend([
                "⚠️ MONITOREAR ACTIVIDAD del dominio estrechamente",
                "🎯 CONSIDERAR BLOQUEO preventivo en sistemas críticos",
                "📈 REVISAR POLÍTICAS de seguridad para dominios similares", 
                "🔒 IMPLEMENTAR CONTROLES de acceso adicionales",
                "📊 MANTENER REGISTRO de intentos de acceso al dominio"
            ])
        else:
            recommendations.extend([
                "✅ MANTENER EN OBSERVACIÓN el dominio",
                "📋 ACTUALIZAR LISTAS de inteligencia de amenazas regularmente",
                "🔍 CONTINUAR MONITOREO rutinario de actividad de red",
                "🔄 REVISAR PERIÓDICAMENTE el estado del dominio en fuentes de inteligencia"
            ])
            
        return recommendations
