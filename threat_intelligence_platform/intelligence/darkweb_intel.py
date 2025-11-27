# intelligence/darkweb_intel_cached.py
import logging
import time
from typing import List, Dict, Any
import requests
from bs4 import BeautifulSoup
import re
import random
from datetime import datetime
import threading
import feedparser

from cache_manager import cache_manager

logger = logging.getLogger(__name__)

class DarkWebIntelligence:
    """Sistema de inteligencia con CACHE CENTRALIZADO - SOLO DATOS REALES."""
    
    def __init__(self):
        self.tor_session = self._create_tor_session()
        self.clearnet_session = requests.Session()
        self.clearnet_session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
        })
        
        # Fuentes REALES de dark web (ejemplos educativos)
        self.darkweb_sources = [
            "http://zqktlwiuavvvqqt4ybvgvi7tyo4hjl5xgfuvpdf6otjiycgwqbym2qad.onion/wiki/",
            "http://dreadytofatroptsdj6io7l3xptbet6onoyno2yv7jicoxknyazubrad.onion/",
        ]
        
        # Fuentes de seguridad REALES
        self.security_feeds = [
            "https://feeds.feedburner.com/TheHackersNews",
            "https://www.bleepingcomputer.com/feed/",
            "https://threatpost.com/feed/",
            "https://www.securityweek.com/rss",
            "https://www.darkreading.com/rss_simple.asp",
        ]

    def _create_tor_session(self):
        """Crear sesión para Tor - CONEXIÓN REAL."""
        session = requests.Session()
        try:
            session.proxies = {
                'http': 'socks5h://127.0.0.1:9050',
                'https': 'socks5h://127.0.0.1:9050'
            }
            # Verificar conexión Tor REAL
            test_response = session.get('http://check.torproject.org/', timeout=10)
            if 'Congratulations' in test_response.text:
                logger.info("✅ Conexión Tor REAL establecida correctamente")
            else:
                logger.warning("⚠️ La conexión Tor podría no estar funcionando correctamente")
        except Exception as e:
            logger.warning(f"⚠️ Tor no disponible: {e}. Usando conexión directa.")
            session = requests.Session()
        
        session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })
        return session

    def get_criminal_groups_ranking(self) -> List[Dict[str, Any]]:
        """Obtener ranking de grupos criminales REALES - SIN DATOS DE EJEMPLO."""
        # Intentar obtener del cache primero
        cached_groups = cache_manager.get('criminal_groups')
        if cached_groups is not None:
            logger.info("🔄 Usando grupos criminales desde cache")
            return cached_groups
        
        logger.info("🌐 Iniciando scraping REAL de dark web...")
        start_time = time.time()
        
        try:
            # SCRAPING REAL sin fallbacks de ejemplo
            darkweb_groups = self._scrape_darkweb_forums_real()
            clearnet_groups = self._scrape_clearnet_sources_real() 
            feed_groups = self._analyze_security_feeds_real()
            
            # Combinar y procesar solo datos REALES
            all_groups = darkweb_groups + clearnet_groups + feed_groups
            
            # ✅ SI no hay datos REALES, devolver lista vacía
            if not all_groups:
                logger.warning("⚠️ No se obtuvieron datos REALES de grupos criminales")
                # No usar datos de ejemplo - retornar vacío
                return []
            
            unique_groups = self._deduplicate_groups(all_groups)
            ranked_groups = self._rank_criminal_groups(unique_groups)
            
            # Guardar en cache solo datos REALES
            cache_manager.set('criminal_groups', ranked_groups)
            
            elapsed = time.time() - start_time
            logger.info(f"✅ Obtenidos {len(ranked_groups)} grupos REALES en {elapsed:.2f}s")
            
            return ranked_groups
            
        except Exception as e:
            logger.error(f"❌ Error en scraping REAL: {e}")
            # No devolver datos de ejemplo - intentar cache viejo o vacío
            old_cache = cache_manager._cache.get('criminal_groups')
            return old_cache if old_cache else []

    def _scrape_darkweb_forums_real(self) -> List[Dict[str, Any]]:
        """Scraping REAL de foros de dark web - SIN DATOS DE EJEMPLO."""
        groups = []
        
        for site in self.darkweb_sources:
            try:
                logger.info(f"🔦 Accediendo a dark web REAL: {site[:50]}...")
                response = self.tor_session.get(site, timeout=30)
                
                if response.status_code == 200:
                    soup = BeautifulSoup(response.text, 'html.parser')
                    text_content = soup.get_text().lower()
                    
                    # Extraer inteligencia REAL del contenido
                    extracted_data = self._extract_real_intelligence(text_content, site)
                    groups.extend(extracted_data)
                    
                    logger.info(f"✅ Extraídos {len(extracted_data)} grupos REALES de {site}")
                    
            except Exception as e:
                logger.debug(f"❌ No se pudo acceder a {site}: {e}")
                continue
                
        return groups

    def _scrape_clearnet_sources_real(self) -> List[Dict[str, Any]]:
        """Scraping REAL de fuentes clearnet - SIN DATOS DE EJEMPLO."""
        groups = []
        
        clearnet_urls = [
            "https://www.reddit.com/r/cybersecurity/.rss",
            "https://krebsonsecurity.com/feed/",
            "https://www.schneier.com/feed/",
        ]
        
        for url in clearnet_urls:
            try:
                response = self.clearnet_session.get(url, timeout=15)
                if response.status_code == 200:
                    extracted = self._extract_real_intelligence(response.text.lower(), url)
                    groups.extend(extracted)
                    logger.debug(f"✅ Extraídos {len(extracted)} grupos de {url}")
            except Exception as e:
                logger.debug(f"Error clearnet {url}: {e}")
                
        return groups

    def _analyze_security_feeds_real(self) -> List[Dict[str, Any]]:
        """Análisis REAL de feeds de seguridad - SIN DATOS DE EJEMPLO."""
        groups = []
        
        for feed_url in self.security_feeds:
            try:
                response = self.clearnet_session.get(feed_url, timeout=15)
                if response.status_code == 200:
                    feed = feedparser.parse(response.content)
                    
                    for entry in feed.entries[:10]:
                        content = f"{entry.get('title', '')} {entry.get('summary', '')}".lower()
                        
                        # Buscar grupos REALES mencionados en noticias de seguridad
                        known_groups = self._extract_known_groups_from_content(content)
                        for group_name in known_groups:
                            group_data = self._create_group_from_mention(group_name, content, feed_url)
                            if group_data:
                                groups.append(group_data)
                                
            except Exception as e:
                logger.debug(f"Error feed {feed_url}: {e}")
                
        return groups

    def _extract_real_intelligence(self, content: str, source: str) -> List[Dict[str, Any]]:
        """Extraer inteligencia REAL del contenido - SIN DATOS DE EJEMPLO."""
        groups = []
        
        # Patrones para identificar grupos REALES
        criminal_patterns = [
            r'(\w+)\s+(ransomware|malware|group|gang|collective|apt)',
            r'(apt\d+|lockbit|blackcat|clop|royal|bianlian|conti|revil|hive|alphv)',
            r'(\w+)\s+(cyber|hacking|crime)\s*(group|gang)',
            r'attackers?\s+(?:from|in)\s+(\w+)',
            r'(\w+)\s+(?:hackers?|attackers?)\s+(?:group|collective)',
        ]
        
        all_mentions = set()
        for pattern in criminal_patterns:
            matches = re.finditer(pattern, content, re.IGNORECASE)
            for match in matches:
                group_name = match.group(1) if match.group(1) else match.group(2)
                if group_name and len(group_name) > 3:
                    all_mentions.add(group_name.lower())
        
        for mention in all_mentions:
            if self._is_valid_group_name(mention):
                group_data = self._analyze_real_group_mention(mention, content, source)
                if group_data:
                    groups.append(group_data)
        
        return groups

    def _extract_known_groups_from_content(self, content: str) -> List[str]:
        """Extraer menciones de grupos conocidos REALES."""
        known_groups = [
            'lockbit', 'blackcat', 'clop', 'royal', 'bianlian', 'conti', 
            'revil', 'hive', 'alphv', 'play', 'lazarus', 'apt29', 'apt28',
            'apt41', 'equation', 'fancybear', 'cozybear', 'sandworm'
        ]
        
        found_groups = []
        for group in known_groups:
            if group in content:
                found_groups.append(group)
                
        return found_groups

    def _create_group_from_mention(self, group_name: str, content: str, source: str) -> Dict[str, Any]:
        """Crear datos de grupo a partir de mención REAL."""
        try:
            country = self._extract_country_from_real_context(content, group_name)
            activity_level = self._calculate_real_activity_level(content, group_name)
            targets = self._extract_real_targets_from_context(content)
            
            group_data = {
                'name': group_name.title(),
                'country': country,
                'activity_level': activity_level,
                'primary_targets': targets,
                'recent_activity': [f"Mencionado en {source}"],
                'risk_score': self._calculate_real_risk_score(content, group_name, country),
                'infrastructure': self._infer_real_infrastructure(content),
                'campaigns': [f"Activo {datetime.now().strftime('%Y-%m')}"],
                'source': source,
                'confidence': self._calculate_real_confidence(content, group_name),
                'first_seen': datetime.now().isoformat()
            }
            
            return group_data
            
        except Exception as e:
            logger.debug(f"Error creando grupo {group_name}: {e}")
            return None

    def _analyze_real_group_mention(self, group_name: str, content: str, source: str):
        """Analizar mención REAL de grupo."""
        try:
            country = self._extract_country_from_real_context(content, group_name)
            activity_level = self._calculate_real_activity_level(content, group_name)
            targets = self._extract_real_targets_from_context(content)
            infrastructure = self._infer_real_infrastructure(content)
            
            risk_score = self._calculate_real_risk_score(content, group_name, country)
            
            group_data = {
                'name': group_name.title(),
                'country': country,
                'activity_level': activity_level,
                'primary_targets': targets,
                'recent_activity': [f"Mencionado en {source}"],
                'risk_score': risk_score,
                'composite_score': risk_score,
                'infrastructure': infrastructure,
                'campaigns': [f"Activo {datetime.now().strftime('%Y-%m')}"],
                'source': source,
                'confidence': self._calculate_real_confidence(content, group_name),
                'first_seen': datetime.now().isoformat()
            }
            
            return group_data
            
        except Exception as e:
            logger.debug(f"Error analizando mención REAL {group_name}: {e}")
            return None

    def _extract_country_from_real_context(self, content: str, group_name: str) -> str:
        """Extraer país de contexto REAL."""
        country_keywords = {
            'russia': ['russia', 'russian', 'moscow', 'kremlin'],
            'china': ['china', 'chinese', 'beijing'],
            'usa': ['usa', 'united states', 'american', 'washington'],
            'north korea': ['north korea', 'dprk', 'pyongyang'],
            'iran': ['iran', 'iranian', 'tehran'],
        }
        
        group_index = content.find(group_name)
        if group_index != -1:
            start = max(0, group_index - 250)
            end = min(len(content), group_index + 250)
            context = content[start:end]
            
            for country, keywords in country_keywords.items():
                if any(keyword in context for keyword in keywords):
                    return country.title()
        
        return 'Unknown'

    def _extract_real_targets_from_context(self, content: str) -> List[str]:
        """Extraer objetivos REALES del contexto."""
        targets = []
        target_keywords = {
            'government': ['government', 'state', 'official', 'ministry'],
            'finance': ['bank', 'financial', 'payment', 'money', 'crypto'],
            'healthcare': ['hospital', 'healthcare', 'medical', 'clinic'],
            'energy': ['energy', 'power', 'electric', 'oil', 'gas'],
            'education': ['university', 'college', 'school', 'education'],
            'technology': ['technology', 'software', 'it', 'tech'],
        }
        
        for target_type, keywords in target_keywords.items():
            if any(keyword in content for keyword in keywords):
                targets.append(target_type)
        
        return targets if targets else ['Multiple Sectors']

    def _infer_real_infrastructure(self, content: str) -> List[str]:
        """Inferir infraestructura REAL del contexto."""
        infrastructure = []
        
        if 'tor' in content or 'onion' in content:
            infrastructure.append('Tor Network')
        if 'server' in content or 'hosting' in content:
            infrastructure.append('Compromised Servers')
        if 'domain' in content or 'dns' in content:
            infrastructure.append('Domain Infrastructure')
        if 'cloud' in content or 'aws' in content or 'azure' in content:
            infrastructure.append('Cloud Infrastructure')
        if 'botnet' in content:
            infrastructure.append('Botnet Infrastructure')
            
        return infrastructure if infrastructure else ['Unknown Infrastructure']

    def _calculate_real_activity_level(self, content: str, group_name: str) -> str:
        """Calcular nivel de actividad REAL."""
        mentions = content.count(group_name)
        
        if mentions >= 10:
            return 'very high'
        elif mentions >= 5:
            return 'high'
        elif mentions >= 2:
            return 'medium'
        else:
            return 'low'

    def _calculate_real_risk_score(self, content: str, group_name: str, country: str) -> int:
        """Calcular puntuación de riesgo REAL."""
        base_score = 50
        mention_density = min(content.count(group_name) * 5, 30)
        
        country_risk = {
            'North Korea': 25, 'Russia': 20, 'Iran': 20, 'China': 15,
            'Unknown': 10
        }.get(country, 5)
        
        infra_keywords = ['ransomware', 'malware', 'botnet', 'exploit', 'phishing']
        infra_bonus = sum(10 for keyword in infra_keywords if keyword in content)
        
        total_score = base_score + mention_density + country_risk + min(infra_bonus, 20)
        
        return min(total_score, 100)

    def _calculate_real_confidence(self, content: str, group_name: str) -> int:
        """Calcular nivel de confianza REAL."""
        confidence = 50
        mentions = content.count(group_name)
        confidence += min(mentions * 5, 30)
        
        context_indicators = ['attack', 'breach', 'hack', 'compromise', 'leak', 'campaign']
        if any(indicator in content for indicator in context_indicators):
            confidence += 15
            
        return min(confidence, 100)

    def _is_valid_group_name(self, name: str) -> bool:
        """Validar nombre de grupo REAL."""
        common_words = {
            'the', 'and', 'for', 'with', 'this', 'that', 'have', 'from', 'they',
            'their', 'there', 'what', 'which', 'when', 'were', 'been', 'some',
            'better', 'discussing', 'institute', 'general', 'cloud', 'world'
        }
        
        return (len(name) > 3 and 
                name not in common_words and 
                not name.isdigit() and
                not name.isspace())

    def _deduplicate_groups(self, groups: List[Dict]) -> List[Dict]:
        """Deduplicar grupos REALES."""
        unique_groups = {}
        
        for group in groups:
            name = group['name'].lower()
            if name not in unique_groups or group['confidence'] > unique_groups[name]['confidence']:
                unique_groups[name] = group
        
        return list(unique_groups.values())

    def _rank_criminal_groups(self, groups: List[Dict]) -> List[Dict]:
        """Rankear grupos criminales REALES."""
        for group in groups:
            base_score = group.get('risk_score', 50)
            activity_bonus = {
                'very high': 25, 'high': 15, 'medium': 10, 'low': 5
            }.get(group.get('activity_level', 'low'), 0)
            
            confidence_bonus = group.get('confidence', 0) * 0.3
            infra_bonus = len(group.get('infrastructure', [])) * 3
            
            composite = min(base_score + activity_bonus + confidence_bonus + infra_bonus, 100)
            group['composite_score'] = composite
        
        return sorted(groups, key=lambda x: x['composite_score'], reverse=True)

    def get_group_news(self, group_name: str) -> List[Dict[str, Any]]:
        """Obtener noticias REALES sobre grupos."""
        news = []
        
        try:
            for feed_url in self.security_feeds:
                response = self.clearnet_session.get(feed_url, timeout=10)
                if response.status_code == 200:
                    feed = feedparser.parse(response.content)
                    
                    for entry in feed.entries[:10]:
                        content = f"{entry.get('title', '')} {entry.get('summary', '')}".lower()
                        if group_name.lower() in content:
                            news.append({
                                'title': entry.get('title', ''),
                                'summary': entry.get('summary', ''),
                                'link': entry.get('link', ''),
                                'published': entry.get('published', ''),
                                'source': feed_url
                            })
                            
        except Exception as e:
            logger.error(f"Error obteniendo noticias REALES de {group_name}: {e}")
            
        return news[:5]
