# main.py - VERIFICAR QUE ESTÉ CORRECTO
#!/usr/bin/env python3
# ENTERPRISE THREAT INTELLIGENCE PLATFORM - MVP v1

import logging
from flask import Flask
from flask_socketio import SocketIO

# Importar módulos modulares
from intelligence.darkweb_intel import DarkWebIntelligence
from intelligence.threat_map import ThreatMapGenerator
from intelligence.threat_intel import ThreatIntelligenceEngine
from intelligence.criminal_intel import CriminalIntelligenceCollector
from monitoring.preventive_monitor import PreventiveThreatMonitor
from monitoring.alert_manager import AlertManager
from dashboard.enterprise_dashboard import EnterpriseThreatDashboard
from app.routes import init_routes

# Configuración
app = Flask(__name__)
app.config['SECRET_KEY'] = 'enterprise_threat_intel_2024'
socketio = SocketIO(app, cors_allowed_origins="*", async_mode='threading')

# Configurar logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def initialize_components():
    """Inicializar todos los componentes del sistema."""
    darkweb_intel = DarkWebIntelligence()
    threat_map_generator = ThreatMapGenerator(darkweb_intel)
    threat_intel = ThreatIntelligenceEngine()
    collector = CriminalIntelligenceCollector(darkweb_intel, threat_intel)
    
    # Inicializar AlertManager
    alert_manager = AlertManager(socketio)
    
    threat_dashboard = EnterpriseThreatDashboard(collector, threat_map_generator, darkweb_intel, alert_manager)
    preventive_monitor = PreventiveThreatMonitor(collector, socketio, alert_manager)
    
    return threat_dashboard, preventive_monitor, alert_manager

def initialize_system():
    """Inicializar y mostrar información del sistema."""
    print("🚀 ENTERPRISE THREAT INTELLIGENCE - MVP v1")
    print("=" * 60)
    print("🔧 Características Activadas:")
    print("   • 🌐 Scraping 100% Dinámico Dark Web")
    print("   • 🗺️ Mapa Global con Geocoding en Tiempo Real") 
    print("   • 📊 Top 10 Grupos Detectados Dinámicamente")
    print("   • 📰 Noticias en Tiempo Real")
    print("   • 🚨 Sistema de Alertas Activas")
    print("=" * 60)
    print("📍 Fuentes de Inteligencia:")
    print("   • Tor Hidden Services (.onion)")
    print("   • Feeds de Seguridad Clearnet")
    print("   • Foros Especializados")
    print("   • APIs de Threat Intelligence")
    print("=" * 60)
    print("🌐 Dashboard: http://0.0.0.0:5000")
    print("=" * 60)
    print("⚠️  ADVERTENCIA: Sistema de inteligencia real")
    print("    Use únicamente para fines legítimos")
    print("=" * 60)

if __name__ == "__main__":
    initialize_system()
    
    # Inicializar componentes
    threat_dashboard, preventive_monitor, alert_manager = initialize_components()
    
    # Configurar rutas
    init_routes(app, socketio, threat_dashboard, preventive_monitor, alert_manager)
    
    try:
        # Iniciar monitoreo automáticamente
        preventive_monitor.start_preventive_monitoring()
        
        # Ejecutar aplicación
        socketio.run(app, 
                    host='0.0.0.0', 
                    port=5000, 
                    debug=False, 
                    allow_unsafe_werkzeug=True)
    except Exception as e:
        logger.error(f"Error starting threat intelligence server: {e}")
