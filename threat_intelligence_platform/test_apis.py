# test_apis.py
#!/usr/bin/env python3

import requests
import json

def test_apis():
    base_url = "http://0.0.0.0:5000"
    
    print("🌐 TESTEANDO APIS DEL SERVIDOR")
    print("=" * 50)
    
    apis = [
        "/api/threats/map",
        "/api/alerts/active", 
        "/api/threats/overview"
    ]
    
    for api in apis:
        try:
            response = requests.get(f"{base_url}{api}", timeout=10)
            print(f"🔗 {api}: {response.status_code}")
            
            if response.status_code == 200:
                data = response.json()
                if api == "/api/threats/map":
                    features = data.get('map_data', {}).get('features', [])
                    print(f"   ✅ Mapa: {len(features)} features")
                elif api == "/api/alerts/active":
                    print(f"   ✅ Alertas: {len(data)} alertas activas")
                elif api == "/api/threats/overview":
                    print(f"   ✅ Overview: {data.get('total_activities', 0)} actividades")
            else:
                print(f"   ❌ Error: {response.text[:100]}")
                
        except requests.exceptions.ConnectionError:
            print(f"🔗 {api}: ❌ No se pudo conectar al servidor")
        except Exception as e:
            print(f"🔗 {api}: ❌ Error: {e}")

if __name__ == "__main__":
    test_apis()
