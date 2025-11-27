# performance_debug.py
#!/usr/bin/env python3

import time
import logging
import sys
import os
sys.path.append(os.path.dirname(__file__))

# Configurar logging detallado
logging.basicConfig(level=logging.DEBUG, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')

def debug_performance():
    print("🔍 DEBUG DE PERFORMANCE - IDENTIFICANDO CUELOS DE BOTELLA")
    print("=" * 60)
    
    try:
        from intelligence.darkweb_intel import DarkWebIntelligence
        from intelligence.threat_map import ThreatMapGenerator
        from dashboard.enterprise_dashboard import EnterpriseThreatDashboard
        from intelligence.criminal_intel import CriminalIntelligenceCollector
        from intelligence.threat_intel import ThreatIntelligenceEngine
        
        print("1. ⚡ TESTEANDO DARKWEB INTEL (fuente principal)")
        start_time = time.time()
        darkweb_intel = DarkWebIntelligence()
        groups = darkweb_intel.get_criminal_groups_ranking()
        darkweb_time = time.time() - start_time
        print(f"   ✅ DarkWeb completado en {darkweb_time:.2f}s")
        print(f"   📊 Grupos obtenidos: {len(groups)}")
        
        print("\n2. 🗺️ TESTEANDO THREAT MAP GENERATOR")
        start_time = time.time()
        threat_map = ThreatMapGenerator(darkweb_intel)
        map_data = threat_map.generate_threat_map()
        map_time = time.time() - start_time
        print(f"   ✅ Threat Map completado en {map_time:.2f}s")
        print(f"   📍 Features generadas: {len(map_data.get('map_data', {}).get('features', []))}")
        
        print("\n3. 📊 TESTEANDO DASHBOARD OVERVIEW")
        threat_intel = ThreatIntelligenceEngine()
        collector = CriminalIntelligenceCollector(darkweb_intel, threat_intel)
        dashboard = EnterpriseThreatDashboard(collector, threat_map, darkweb_intel)
        
        start_time = time.time()
        overview = dashboard.get_threat_overview()
        overview_time = time.time() - start_time
        print(f"   ✅ Overview completado en {overview_time:.2f}s")
        print(f"   📈 Actividades: {overview.get('total_activities', 0)}")
        
        print("\n📊 RESUMEN DE PERFORMANCE:")
        print(f"   • DarkWeb Intelligence: {darkweb_time:.2f}s")
        print(f"   • Threat Map: {map_time:.2f}s") 
        print(f"   • Overview: {overview_time:.2f}s")
        print(f"   • TOTAL: {darkweb_time + map_time + overview_time:.2f}s")
        
        # Umbrales de performance
        if darkweb_time > 10:
            print("   ⚠️  DarkWeb demasiado lento - considerar optimización")
        if map_time > 5:
            print("   ⚠️  Threat Map demasiado lento - reducir complejidad")
        if overview_time > 5:
            print("   ⚠️  Overview demasiado lento - optimizar consultas")
            
    except Exception as e:
        print(f"❌ Error en debug de performance: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    debug_performance()
