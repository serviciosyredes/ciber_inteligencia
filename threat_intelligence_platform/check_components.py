# check_components.py
#!/usr/bin/env python3

import sys
import os
sys.path.append(os.path.dirname(__file__))

def check_preventive_monitor():
    try:
        from monitoring.preventive_monitor import PreventiveThreatMonitor
        print("✅ PreventiveThreatMonitor importado correctamente")
        
        # Verificar que tiene los métodos necesarios
        methods = ['start_preventive_monitoring', 'stop_preventive_monitoring']
        monitor = PreventiveThreatMonitor(None, None, None)
        
        for method in methods:
            if hasattr(monitor, method):
                print(f"✅ Método '{method}' encontrado")
            else:
                print(f"❌ Método '{method}' NO encontrado")
                
        return True
    except Exception as e:
        print(f"❌ Error importando PreventiveThreatMonitor: {e}")
        return False

if __name__ == "__main__":
    print("🔍 Verificando componentes del sistema...")
    check_preventive_monitor()
