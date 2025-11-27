import logging
from typing import List, Dict, Any
from datetime import datetime
from dataclasses import dataclass, asdict

logger = logging.getLogger(__name__)

@dataclass
class CriminalActivity:
    actor: str
    category: str
    description: str
    confidence: int
    risk_level: str
    timestamp: datetime
    source: str
    technical_details: Dict[str, Any]
    targets: List[str] = None
    iocs: List[str] = None
    ttps: List[str] = None
    infrastructure: Dict[str, Any] = None

    def to_dict(self):
        return asdict(self)

class CriminalIntelligenceCollector:
    """Colector de inteligencia sobre actividades criminales cibernéticas."""
    
    def __init__(self, darkweb_intel, threat_intel):
        self.darkweb_intel = darkweb_intel
        self.threat_intel = threat_intel
        
    def collect_criminal_activities(self) -> List[CriminalActivity]:
        """Recolectar actividades criminales de múltiples fuentes."""
        activities = []
        
        try:
            logger.info("🕵️ Recolectando inteligencia de amenazas...")
            
            # Obtener grupos de dark web
            criminal_groups = self.darkweb_intel.get_criminal_groups_ranking()
            
            # Convertir grupos en actividades
            for group in criminal_groups:
                activity = CriminalActivity(
                    actor=group['name'],
                    category='cybercriminal_organization',
                    description=f"Grupo cibercriminal activo: {group['name']} desde {group['country']}",
                    confidence=group.get('confidence', 70),
                    risk_level='high' if group.get('composite_score', 0) > 70 else 'medium',
                    timestamp=datetime.now(),
                    source=group.get('source', 'Dark Web Intelligence'),
                    technical_details={
                        'country_of_origin': group['country'],
                        'activity_level': group['activity_level'],
                        'composite_threat_score': group['composite_score'],
                        'infrastructure_details': group['infrastructure'],
                        'campaign_history': group['campaigns'],
                    },
                    targets=group['primary_targets'],
                    iocs=[f"{group['name']} infrastructure"],
                    ttps=['Multiple ATT&CK techniques'],
                    infrastructure=group
                )
                activities.append(activity)
                
            logger.info(f"✅ Recolectadas {len(activities)} actividades criminales")
            
        except Exception as e:
            logger.error(f"❌ Error recolectando actividades: {e}")
            
        return activities
