# diagnose_routes.py
#!/usr/bin/env python3

import sys
import os
sys.path.append(os.path.dirname(__file__))

from flask import Flask

def diagnose_routes():
    print("🔍 DIAGNÓSTICO DE RUTAS FLASK")
    print("=" * 60)
    
    # Crear app de prueba
    app = Flask(__name__)
    
    # Importar e inicializar componentes reales
    try:
        from main import initialize_components, init_routes
        from flask_socketio import SocketIO
        
        socketio = SocketIO(app)
        threat_dashboard, preventive_monitor, alert_manager = initialize_components()
        
        # Inicializar rutas
        init_routes(app, socketio, threat_dashboard, preventive_monitor, alert_manager)
        
        print("✅ Componentes y rutas inicializados correctamente")
        
        # Listar todas las rutas registradas
        print("\n📋 RUTAS REGISTRADAS:")
        print("-" * 40)
        with app.app_context():
            for rule in app.url_map.iter_rules():
                methods = ','.join(sorted(rule.methods))
                print(f"  {rule.endpoint:30} {methods:20} {rule.rule}")
                
    except Exception as e:
        print(f"❌ Error durante diagnóstico: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    diagnose_routes()
