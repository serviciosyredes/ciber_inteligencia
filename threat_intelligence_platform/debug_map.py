# debug_map.py
#!/usr/bin/env python3

import sys
import os
sys.path.append(os.path.dirname(__file__))

from intelligence.darkweb_intel import DarkWebIntelligence
from intelligence.threat_map import ThreatMapGenerator

def debug_threat_map():
    print("🔍 INICIANDO DEBUG DEL MAPA DE AMENAZAS")
    print("=" * 50)
    
    # Inicializar componentes
    darkweb_intel = DarkWebIntelligence()
    threat_map = ThreatMapGenerator(darkweb_intel)
    
    print("1. Obteniendo grupos criminales...")
    groups = darkweb_intel.get_criminal_groups_ranking()
    print(f"   Grupos obtenidos: {len(groups) if groups else 0}")
    
    if groups:
        print("   Primeros 3 grupos:")
        for i, group in enumerate(groups[:3]):
            print(f"   {i+1}. {group.get('name', 'N/A')} - {group.get('country', 'N/A')} - Score: {group.get('composite_score', 'N/A')}")
    
    print("\n2. Generando mapa...")
    map_data = threat_map.generate_threat_map()
    
    print(f"   Features en mapa: {len(map_data.get('map_data', {}).get('features', []))}")
    print(f"   Estadísticas: {map_data.get('statistics', {})}")
    
    print("\n3. Verificando geocoding...")
    test_countries = ['United States', 'Russia', 'China', 'Germany']
    for country in test_countries:
        coords = threat_map._get_dynamic_coordinates(country)
        print(f"   {country}: {coords}")

if __name__ == "__main__":
    debug_threat_map()
