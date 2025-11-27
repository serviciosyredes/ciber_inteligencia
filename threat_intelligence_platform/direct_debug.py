# direct_debug.py
#!/usr/bin/env python3

import sys
import os
import json
sys.path.append(os.path.dirname(__file__))

def direct_debug():
    print("🔍 DEBUG DIRECTO - VERIFICANDO COMPONENTES BÁSICOS")
    print("=" * 60)
    
    try:
        # 1. DarkWeb Intelligence
        print("1. 🔎 TESTEANDO DARKWEB INTELLIGENCE")
        print("-" * 40)
        
        from intelligence.darkweb_intel import DarkWebIntelligence
        darkweb_intel = DarkWebIntelligence()
        groups = darkweb_intel.get_criminal_groups_ranking()
        
        print(f"   ✅ DarkWeb Intelligence funcionando")
        print(f"   📊 Grupos obtenidos: {len(groups)}")
        
        if groups:
            print("   Primeros 3 grupos:")
            for i, group in enumerate(groups[:3]):
                print(f"   {i+1}. {group.get('name', 'N/A')}")
                print(f"      País: {group.get('country', 'N/A')}")
                print(f"      Score: {group.get('composite_score', 'N/A')}")
        
    except Exception as e:
        print(f"   ❌ Error en DarkWeb: {e}")
    
    try:
        # 2. Threat Map
        print("\n2. 🗺️ TESTEANDO THREAT MAP")
        print("-" * 40)
        
        from intelligence.threat_map import ThreatMapGenerator
        threat_map = ThreatMapGenerator(darkweb_intel)
        map_data = threat_map.generate_threat_map()
        
        print(f"   ✅ Threat Map funcionando")
        print(f"   📍 Features en mapa: {len(map_data.get('map_data', {}).get('features', []))}")
        print(f"   📈 Estadísticas: {map_data.get('statistics', {})}")
        
        # Ver estructura de datos
        if 'map_data' in map_data and 'features' in map_data['map_data']:
            features = map_data['map_data']['features']
            if features:
                print("   Primer feature:")
                first_feature = features[0]
                print(f"      País: {first_feature.get('properties', {}).get('country', 'N/A')}")
                print(f"      Coordenadas: {first_feature.get('geometry', {}).get('coordinates', 'N/A')}")
        
    except Exception as e:
        print(f"   ❌ Error en Threat Map: {e}")
    
    try:
        # 3. APIs del Servidor
        print("\n3. 🌐 TESTEANDO APIS DEL SERVIDOR")
        print("-" * 40)
        
        # Importar la app Flask directamente
        from main import app
        with app.test_client() as client:
            # Test mapa
            response = client.get('/api/threats/map')
            print(f"   ✅ API Mapa - Status: {response.status_code}")
            if response.status_code == 200:
                data = response.get_json()
                print(f"      Features: {len(data.get('map_data', {}).get('features', []))}")
            else:
                print(f"      Error: {response.get_data(as_text=True)}")
            
            # Test alertas
            response = client.get('/api/alerts/active')
            print(f"   ✅ API Alertas - Status: {response.status_code}")
            if response.status_code == 200:
                data = response.get_json()
                print(f"      Alertas activas: {len(data)}")
            else:
                print(f"      Error: {response.get_data(as_text=True)}")
                
    except Exception as e:
        print(f"   ❌ Error en APIs: {e}")
    
    print("\n" + "=" * 60)
    print("🎯 RECOMENDACIONES INMEDIATAS:")

if __name__ == "__main__":
    direct_debug()
