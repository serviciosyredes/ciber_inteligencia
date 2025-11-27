# test_map_debug.py
import requests
import json

def test_map_data():
    base_url = "http://0.0.0.0:5000"
    
    print("🗺️ DEBUG DEL MAPA DE AMENAZAS")
    print("=" * 50)
    
    try:
        response = requests.get(f"{base_url}/api/threats/map", timeout=30)
        print(f"Status: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Datos recibidos: {len(str(data))} bytes")
            
            # Analizar estructura del mapa
            if 'map_data' in data:
                features = data['map_data'].get('features', [])
                print(f"📌 Features en el mapa: {len(features)}")
                
                for i, feature in enumerate(features[:3]):  # Mostrar primeros 3
                    print(f"  Feature {i+1}:")
                    print(f"    País: {feature['properties']['country']}")
                    print(f"    Coordenadas: {feature['geometry']['coordinates']}")
                    print(f"    Score: {feature['properties']['threat_score']}")
                    print(f"    Grupos: {len(feature['properties']['groups'])}")
            
            if 'top_groups' in data:
                print(f"👥 Top grupos: {len(data['top_groups'])}")
                for group in data['top_groups'][:3]:
                    print(f"  - {group['name']} ({group['country']}) - Score: {group['composite_score']}")
            
            if 'statistics' in data:
                print(f"📊 Estadísticas: {data['statistics']}")
                
            # Guardar datos para inspección
            with open('map_data_debug.json', 'w') as f:
                json.dump(data, f, indent=2)
            print("💾 Datos guardados en map_data_debug.json")
            
        else:
            print(f"❌ Error: {response.text}")
            
    except Exception as e:
        print(f"💥 Exception: {e}")

if __name__ == "__main__":
    test_map_data()
