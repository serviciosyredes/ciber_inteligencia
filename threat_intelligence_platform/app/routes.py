# routes.py - CORREGIDO
from flask import jsonify, request, render_template_string
import os
import logging

logger = logging.getLogger(__name__)

def init_routes(app, socketio, threat_dashboard, preventive_monitor, alert_manager):
    """Inicializar todas las rutas de la aplicación."""

    @app.route("/")
    def index():
        """Dashboard principal."""
        try:
            template_path = os.path.join(os.path.dirname(__file__), 'templates', 'index.html')
            with open(template_path, 'r', encoding='utf-8') as f:
                return render_template_string(f.read())
        except Exception as e:
            return f"Error loading template: {e}"

    @app.route('/api/threats/overview', methods=['GET'])
    def api_threats_overview():
        """API para vista general de amenazas."""
        try:
            overview = threat_dashboard.get_threat_overview()
            return jsonify(overview)
        except Exception as e:
            logger.error(f"Error en threats/overview: {e}")
            return jsonify({'error': 'Error interno del servidor'}), 500

    @app.route('/api/alerts/active', methods=['GET'])
    def api_active_alerts():
        """API para alertas activas."""
        try:
            alerts = threat_dashboard.get_active_alerts()
            return jsonify(alerts)
        except Exception as e:
            logger.error(f"Error en alerts/active: {e}")
            return jsonify({'error': 'Error obteniendo alertas'}), 500

    @app.route('/api/domain/analyze', methods=['POST'])
    def api_domain_analyze():
        """API para análisis completo de dominio."""
        data = request.json
        domain = data.get('domain', '').strip()

        if not domain:
            return jsonify({'error': 'Dominio requerido'}), 400

        try:
            analysis = threat_dashboard.analyze_domain(domain)
            return jsonify(analysis)
        except Exception as e:
            logger.error(f"Error en domain/analyze: {e}")
            return jsonify({'error': 'Error analizando dominio'}), 500

    @app.route('/api/monitoring/start', methods=['POST'])
    def api_start_monitoring():
        """Iniciar monitoreo preventivo."""
        try:
            preventive_monitor.start_preventive_monitoring()
            return jsonify({'status': 'success', 'message': 'Monitoreo preventivo iniciado'})
        except Exception as e:
            logger.error(f"Error iniciando monitoreo: {e}")
            return jsonify({'status': 'error', 'message': 'Error iniciando monitoreo'}), 500

    @app.route('/api/monitoring/stop', methods=['POST'])
    def api_stop_monitoring():
        """Detener monitoreo preventivo."""
        try:
            preventive_monitor.stop_preventive_monitoring()
            return jsonify({'status': 'success', 'message': 'Monitoreo preventivo detenido'})
        except Exception as e:
            logger.error(f"Error deteniendo monitoreo: {e}")
            return jsonify({'status': 'error', 'message': 'Error deteniendo monitoreo'}), 500

    @app.route('/api/threats/map', methods=['GET'])
    def api_threat_map():
        """API para datos del mapa de amenazas."""
        try:
            map_data = threat_dashboard.get_threat_map_data()
            return jsonify(map_data)
        except Exception as e:
            logger.error(f"Error en threats/map: {e}")
            return jsonify({'error': 'Error generando mapa de amenazas'}), 500

    @app.route('/api/threats/group-news', methods=['GET'])
    def api_group_news():
        """API para noticias de grupos cibercriminales."""
        group_name = request.args.get('group', '')
        if not group_name:
            return jsonify({'error': 'Nombre de grupo requerido'}), 400

        try:
            news = threat_dashboard.get_group_news(group_name)
            return jsonify(news)
        except Exception as e:
            logger.error(f"Error en group-news: {e}")
            return jsonify({'error': 'Error obteniendo noticias del grupo'}), 500
