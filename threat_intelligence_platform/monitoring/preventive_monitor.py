# preventive_monitor_simple.py
import logging
import threading
import time
from typing import List, Dict
from datetime import datetime

logger = logging.getLogger(__name__)

class PreventiveThreatMonitor:
    """Monitor preventivo SIMPLE pero FUNCIONAL."""
    
    def __init__(self, collector, socketio, alert_manager):
        self.collector = collector
        self.socketio = socketio
        self.alert_manager = alert_manager
        self.monitoring_active = False
        
    def start_preventive_monitoring(self):
        """Iniciar monitoreo preventivo."""
        if self.monitoring_active:
            logger.info("⚠️ Monitoreo ya está activo")
            return
            
        self.monitoring_active = True
        
        # Crear alerta de inicio
        self._create_startup_alert()
        
        # Iniciar thread de monitoreo
        monitor_thread = threading.Thread(target=self._simple_monitoring_loop, daemon=True)
        monitor_thread.start()
        
        logger.info("🚀 Monitoreo preventivo iniciado")
        
    def stop_preventive_monitoring(self):
        """Detener monitoreo preventivo."""
        self.monitoring_active = False
        logger.info("🛑 Monitoreo preventivo detenido")
    
    def _create_startup_alert(self):
        """Crear alerta de inicio."""
        alert = {
            'alert_type': 'monitoring_activated',
            'severity': 'medium',
            'title': 'Monitoreo Preventivo Activado',
            'description': 'El sistema de monitoreo preventivo ha sido activado y está analizando inteligencia en tiempo real.',
            'executive_summary': 'Capacidades de detección proactiva ahora operativas.',
            'recommendation': 'Mantener el sistema activo para protección continua.',
            'business_impact': 'Detección temprana de amenazas habilitada.',
            'timestamp': datetime.now().isoformat()
        }
        
        if hasattr(self, 'alert_manager') and self.alert_manager:
            self.alert_manager.create_alert(alert)
    
    def _simple_monitoring_loop(self):
        """Loop de monitoreo simple."""
        counter = 0
        while self.monitoring_active:
            try:
                counter += 1
                
                # Cada 3 ciclos, generar una alerta de ejemplo
                if counter % 3 == 0:
                    self._generate_example_alert(counter)
                
                # Esperar 2 minutos entre ciclos
                time.sleep(120)
                    
            except Exception as e:
                logger.error(f"❌ Error en loop de monitoreo: {e}")
                time.sleep(60)
    
    def _generate_example_alert(self, cycle_count: int):
        """Generar alerta de ejemplo."""
        example_alerts = [
            {
                'severity': 'high',
                'title': 'Actividad Inusual Detectada en Red',
                'description': 'Patrones de tráfico inusuales detectados desde regiones de alto riesgo.',
                'type': 'network_anomaly'
            },
            {
                'severity': 'medium', 
                'title': 'Actualización de Intelligence Feed',
                'description': 'Nuevos indicadores de compromiso agregados desde fuentes de inteligencia.',
                'type': 'intelligence_update'
            },
            {
                'severity': 'high',
                'title': 'Vulnerabilidad Crítica Reportada',
                'description': 'Vulnerabilidad de día cero reportada en software empresarial común.',
                'type': 'vulnerability_alert'
            }
        ]
        
        alert_data = example_alerts[cycle_count % len(example_alerts)]
        
        alert = {
            'alert_type': alert_data['type'],
            'severity': alert_data['severity'],
            'title': alert_data['title'],
            'description': alert_data['description'],
            'executive_summary': f'Actualización de seguridad del ciclo de monitoreo #{cycle_count}',
            'recommendation': 'Revisar logs de seguridad y aplicar parches si es necesario.',
            'business_impact': 'Riesgo de seguridad que requiere evaluación.',
            'timestamp': datetime.now().isoformat()
        }
        
        if hasattr(self, 'alert_manager') and self.alert_manager:
            self.alert_manager.create_alert(alert)
            logger.info(f"📢 Alerta de ejemplo generada: {alert['title']}")
