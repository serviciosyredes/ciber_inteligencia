# advanced_debug.py
#!/usr/bin/env python3

import sys
import os
import json
sys.path.append(os.path.dirname(__file__))

from intelligence.darkweb_intel import DarkWebIntelligence
from intelligence.threat_map import ThreatMapGenerator
from monitoring.alert_manager import AlertManager
from flask_socketio import SocketIO
from flask import Flask

def advanced_debug():
    print("🔍 DEBUG AVANZADO - MAPA Y ALERTAS")
    print("=" * 60)
    
    # Configuración básica
    app = Flask(__name__)
    socketio = SocketIO(app)
    
    # 1. Debug de DarkWeb Intelligence
    print("1. 🔎 ANALIZANDO DARKWEB INTELLIGENCE")
    print("-" * 40)
    
    darkweb_intel = DarkWebIntelligence()
    groups = darkweb_intel.get_criminal_groups_ranking()
    
    print(f"   Total grupos obtenidos: {len(groups)}")
    print(f"   Primeros 5 grupos:")
    for i, group in enumerate(groups[:5]):
        print(f"   {i+1}. {group.get('name', 'N/A')} | País: {group.get('country', 'N/A')} | Score: {group.get('composite_score', 'N/A')}")
        print(f"      Actividad: {group.get('activity_level', 'N/A')} | Objetivos: {group.get('primary_targets', [])}")
        print(f"      Infraestructura: {group.get('infrastructure', [])}")
    
    # 2. Debug del Mapa
    print("\n2. 🗺️ ANALIZANDO GENERADOR DE MAPA")
    print("-" * 40)
    
    threat_map = ThreatMapGenerator(darkweb_intel)
    map_data = threat_map.generate_threat_map()
    
    print(f"   Features en mapa: {len(map_data.get('map_data', {}).get('features', []))}")
    print(f"   Top grupos para frontend: {len(map_data.get('top_groups', []))}")
    print(f"   Estadísticas: {json.dumps(map_data.get('statistics', {}), indent=6)}")
    
    # Mostrar detalles de features
    features = map_data.get('map_data', {}).get('features', [])
    print(f"   Detalles de features:")
    for i, feature in enumerate(features[:3]):  # Mostrar solo 3
        props = feature.get('properties', {})
        print(f"   Feature {i+1}: {props.get('country', 'N/A')}")
        print(f"      - Threat Score: {props.get('threat_score', 'N/A')}")
        print(f"      - Active Groups: {props.get('active_groups', 'N/A')}")
        print(f"      - Risk Level: {props.get('risk_level', 'N/A')}")
        print(f"      - Groups: {len(props.get('groups', []))}")
    
    # 3. Debug de AlertManager
    print("\n3. 🚨 ANALIZANDO ALERT MANAGER")
    print("-" * 40)
    
    alert_manager = AlertManager(socketio)
    active_alerts = alert_manager.get_active_alerts()
    print(f"   Alertas activas: {len(active_alerts)}")
    
    # Crear una alerta de prueba
    test_alert = {
        'alert_type': 'debug_test',
        'severity': 'high',
        'title': 'Alerta de Prueba del Sistema',
        'description': 'Esta es una alerta de prueba para verificar el sistema',
        'executive_summary': 'Sistema de alertas funcionando correctamente',
        'recommendation': 'Continuar con el monitoreo regular',
        'business_impact': 'Riesgo bajo - solo prueba',
        'timestamp': '2024-01-01T00:00:00'
    }
    
    alert_manager.create_alert(test_alert)
    active_alerts = alert_manager.get_active_alerts()
    print(f"   Alertas después de crear prueba: {len(active_alerts)}")
    
    # 4. Debug de Criminal Activities
    print("\n4. 🔍 ANALIZANDO ACTIVIDADES CRIMINALES")
    print("-" * 40)
    
    from intelligence.criminal_intel import CriminalIntelligenceCollector
    from intelligence.threat_intel import ThreatIntelligenceEngine
    
    threat_intel = ThreatIntelligenceEngine()
    collector = CriminalIntelligenceCollector(darkweb_intel, threat_intel)
    
    activities = collector.collect_criminal_activities()
    print(f"   Actividades criminales recolectadas: {len(activities)}")
    
    if activities:
        print(f"   Primeras 3 actividades:")
        for i, activity in enumerate(activities[:3]):
            print(f"   Actividad {i+1}:")
            print(f"      - Actor: {activity.actor}")
            print(f"      - Categoría: {activity.category}")
            print(f"      - Riesgo: {activity.risk_level}")
            print(f"      - Confianza: {activity.confidence}")
            print(f"      - País: {activity.technical_details.get('country_of_origin', 'N/A')}")
    
    print("\n" + "=" * 60)
    print("✅ DEBUG COMPLETADO")

if __name__ == "__main__":
    advanced_debug()
