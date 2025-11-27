# intelligence/threat_map_cached.py
import logging
from typing import Dict, Any, List
import time
from collections import defaultdict

from cache_manager import cache_manager

logger = logging.getLogger(__name__)

class ThreatMapGenerator:
    """Generador de mapa que usa CACHE CENTRALIZADO."""
    
    def __init__(self, darkweb_intel):
        self.darkweb_intel = darkweb_intel
        
    def generate_threat_map(self) -> Dict[str, Any]:
        """Generar mapa usando CACHE."""
        # Intentar obtener del cache primero
        cached_map = cache_manager.get('threat_map')
        if cached_map is not None:
            logger.info("🔄 Usando mapa desde cache")
            return cached_map
        
        logger.info("🔄 Generando nuevo mapa...")
        start_time = time.time()
        
        try:
            # Obtener grupos criminales REALES
            criminal_groups = self.darkweb_intel.get_criminal_groups_ranking()
            
            # Si no hay grupos, devolver estructura vacía
            if not criminal_groups:
                logger.warning("⚠️ No se obtuvieron grupos criminales")
                return self._get_empty_map_data()
            
            # Agrupar por país
            country_data = defaultdict(list)
            for group in criminal_groups:
                country = group.get('country', 'Unknown')
                if country != 'Unknown':
                    country_data[country].append(group)
            
            # Generar features para el mapa
            features = []
            for country, groups in country_data.items():
                feature = self._create_country_feature(country, groups)
                if feature:
                    features.append(feature)
            
            map_data = {
                'map_data': {
                    'type': 'FeatureCollection',
                    'features': features
                },
                'top_groups': criminal_groups[:8],
                'statistics': self._calculate_dynamic_statistics(criminal_groups),
                'timestamp': time.time(),
                'total_features': len(features)
            }
            
            # Guardar en cache
            cache_manager.set('threat_map', map_data)
            
            elapsed = time.time() - start_time
            logger.info(f"✅ Mapa generado en {elapsed:.2f}s con {len(features)} features")
            
            return map_data
            
        except Exception as e:
            logger.error(f"❌ Error generando mapa: {e}")
            return self._get_empty_map_data()
    
    def _create_country_feature(self, country: str, groups: List) -> Dict:
        """Crear feature de país con coordenadas REALES."""
        # Coordenadas REALES de países [lat, lng] para Leaflet
        country_coords = {
            'United States': [39.8283, -98.5795],
            'China': [35.8617, 104.1954],
            'Russia': [61.5240, 105.3188],
            'Iran': [32.4279, 53.6880],
            'North Korea': [40.3399, 127.5101],
            'India': [20.5937, 78.9629],
            'Brazil': [-14.2350, -51.9253],
            'Germany': [51.1657, 10.4515],
            'United Kingdom': [55.3781, -3.4360],
            'France': [46.2276, 2.2137],
            'Israel': [31.0461, 34.8516],
            'Pakistan': [30.3753, 69.3451],
            'Vietnam': [14.0583, 108.2772],
            'Egypt': [26.8206, 30.8025],
        }
        
        coords = country_coords.get(country)
        if not coords:
            return None
            
        threat_score = min(len(groups) * 15, 100)
        risk_level = 'high' if threat_score >= 70 else 'medium' if threat_score >= 40 else 'low'
        
        return {
            'type': 'Feature',
            'geometry': {
                'type': 'Point',
                'coordinates': coords  # [lat, lng] para Leaflet
            },
            'properties': {
                'country': country,
                'threat_score': threat_score,
                'active_groups': len(groups),
                'highest_threat': max((g.get('composite_score', 50) for g in groups), default=50),
                'risk_level': risk_level,
                'groups': [{
                    'name': g.get('name', 'Unknown'),
                    'score': g.get('composite_score', 50),
                    'activity': g.get('activity_level', 'medium'),
                    'targets': g.get('primary_targets', ['Multiple'])[:2],
                    'infrastructure': g.get('infrastructure', ['Unknown'])[:2]
                } for g in groups[:3]]
            }
        }
    
    def _calculate_dynamic_statistics(self, groups: List[Dict]) -> Dict[str, Any]:
        """Calcular estadísticas REALES."""
        if not groups:
            return {
                'total_groups': 0,
                'high_risk_countries': 0,
                'global_threat_level': 'LOW',
                'detected_countries': [],
                'message': 'Sistema activo - Recolectando inteligencia...'
            }
        
        unique_countries = set()
        high_risk_groups = 0
        
        for group in groups:
            country = group.get('country', 'Unknown')
            if country != 'Unknown':
                unique_countries.add(country)
            if group.get('composite_score', 0) > 70:
                high_risk_groups += 1
        
        total_groups = len(groups)
        
        if high_risk_groups >= 10 or total_groups >= 50:
            threat_level = 'CRITICAL'
        elif high_risk_groups >= 5 or total_groups >= 25:
            threat_level = 'HIGH'
        elif high_risk_groups >= 2 or total_groups >= 10:
            threat_level = 'MEDIUM'
        else:
            threat_level = 'LOW'
        
        return {
            'total_groups': total_groups,
            'high_risk_countries': len(unique_countries),
            'global_threat_level': threat_level,
            'detected_countries': list(unique_countries)[:8],
            'message': f'Sistema activo - {total_groups} grupos monitoreados en {len(unique_countries)} países'
        }
    
    def _get_empty_map_data(self) -> Dict[str, Any]:
        """Estructura vacía cuando no hay datos."""
        return {
            'map_data': {
                'type': 'FeatureCollection',
                'features': []
            },
            'top_groups': [],
            'statistics': {
                'total_groups': 0,
                'high_risk_countries': 0,
                'global_threat_level': 'LOW',
                'detected_countries': [],
                'message': 'Sistema activo - Recolectando inteligencia...'
            },
            'timestamp': time.time(),
            'total_features': 0
        }
