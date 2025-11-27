# dashboard/enterprise_dashboard_cached.py
import logging
from typing import Dict, Any, List
from datetime import datetime
from collections import Counter
import time

from cache_manager import cache_manager

logger = logging.getLogger(__name__)

class EnterpriseThreatDashboard:
    """Dashboard que usa CACHE CENTRALIZADO."""
    
    def __init__(self, collector, threat_map_generator, darkweb_intel, alert_manager=None):
        self.collector = collector
        self.threat_map_generator = threat_map_generator
        self.darkweb_intel = darkweb_intel
        self.alert_manager = alert_manager
        
    def get_threat_overview(self) -> Dict[str, Any]:
        """Obtener vista general con CACHE."""
        cached_overview = cache_manager.get('overview')
        if cached_overview is not None:
            logger.debug("🔄 Usando overview desde cache")
            return cached_overview
            
        logger.info("🔄 Generando nuevo overview...")
        start_time = time.time()
        
        try:
            # Usar actividades del cache si están disponibles
            activities = self.collector.collect_criminal_activities()
            activities = activities[:50]  # Limitar para performance
            
            overview = {
                'timestamp': datetime.now().isoformat(),
                'total_activities': len(activities),
                'critical_activities': len([a for a in activities if a.risk_level == 'critical']),
                'top_actors': [],
                'recent_activities': [act.to_dict() for act in activities[:5]],
                'risk_assessment': self._assess_overall_risk(activities)
            }
            
            if activities:
                actor_count = Counter([act.actor for act in activities])
                overview['top_actors'] = [{'actor': actor, 'count': count} 
                                       for actor, count in actor_count.most_common(3)]
            
            # Guardar en cache
            cache_manager.set('overview', overview)
            
            elapsed = time.time() - start_time
            logger.info(f"✅ Overview generado en {elapsed:.2f}s")
            
            return overview
            
        except Exception as e:
            logger.error(f"❌ Error obteniendo overview: {e}")
            return self._get_fallback_overview()
    
    def get_threat_map_data(self) -> Dict[str, Any]:
        """Obtener datos del mapa desde cache."""
        return self.threat_map_generator.generate_threat_map()

    # ✅ MÉTODO NUEVO - CORRECCIÓN CRÍTICA
    def get_active_alerts(self):
        """Obtener alertas activas desde el alert_manager."""
        if self.alert_manager:
            return self.alert_manager.get_active_alerts()
        return []

    # ✅ MÉTODO NUEVO - Para análisis de dominio
    def analyze_domain(self, domain: str) -> Dict[str, Any]:
        """Analizar un dominio usando threat intelligence."""
        # Puedes implementar esto o delegar a otro componente
        return {"domain": domain, "status": "analysis_not_implemented"}

    # ✅ MÉTODO NUEVO - Para noticias de grupos
    def get_group_news(self, group_name: str) -> List[Dict[str, Any]]:
        """Obtener noticias de un grupo específico."""
        return self.darkweb_intel.get_group_news(group_name)
    
    def _assess_overall_risk(self, activities: List) -> Dict[str, Any]:
        if not activities:
            return {'score': 10, 'level': 'LOW'}
            
        critical_count = len([a for a in activities if a.risk_level == 'critical'])
        risk_score = min(critical_count * 20, 100)
        
        if risk_score >= 70:
            level = "HIGH"
        elif risk_score >= 40:
            level = "MEDIUM"
        else:
            level = "LOW"
            
        return {
            'score': risk_score,
            'level': level,
            'critical_threats': critical_count
        }
    
    def _get_fallback_overview(self) -> Dict[str, Any]:
        return {
            'timestamp': datetime.now().isoformat(),
            'total_activities': 0,
            'critical_activities': 0,
            'top_actors': [],
            'recent_activities': [],
            'risk_assessment': {'score': 10, 'level': 'LOW', 'critical_threats': 0}
        }
