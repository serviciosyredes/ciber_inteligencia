# test_cache_performance.py
#!/usr/bin/env python3

import time
import requests
import sys
import os
sys.path.append(os.path.dirname(__file__))

def test_cache_performance():
    # Importar cache_manager para limpiar cache
    try:
        from cache_manager import cache_manager
        CAN_CLEAR_CACHE = True
    except ImportError:
        CAN_CLEAR_CACHE = False
        print("⚠️  No se pudo importar cache_manager")
    
    base_url = "http://0.0.0.0:5000"
    
    print("⚡ TEST DE PERFORMANCE CON CACHE")
    print("=" * 50)
    print("🔧 Primera llamada (sin cache) puede tomar ~12s")
    print("🔧 Llamadas siguientes (con cache) deben tomar < 2s")
    print()
    
    # 🔥 LIMPIAR CACHE ANTES DE INICIAR
    if CAN_CLEAR_CACHE:
        print("🧹 Limpiando cache...")
        cache_manager.clear()
        print("✅ Cache limpiado completamente")
    else:
        print("⚠️  No se pudo limpiar el cache (continuando con cache existente)")
    
    # Esperar a que el servidor esté listo
    print("⏳ Esperando que el servidor esté listo...")
    time.sleep(3)
    
    endpoints = [
        "/api/threats/map",
        "/api/threats/overview", 
        "/api/alerts/active"
    ]
    
    # Primera ejecución (sin cache)
    print("\n1. 🚀 PRIMERA EJECUCIÓN (sin cache)")
    print("-" * 40)
    
    first_times = {}
    for endpoint in endpoints:
        try:
            print(f"   📡 Solicitando {endpoint}...")
            start_time = time.time()
            response = requests.get(f"{base_url}{endpoint}", timeout=60)  # Timeout mayor para primera llamada
            elapsed = time.time() - start_time
            
            first_times[endpoint] = elapsed
            status = "✅" if response.status_code == 200 else "❌"
            
            # Mostrar detalles de la respuesta
            if response.status_code == 200:
                data = response.json()
                if 'map_data' in data:
                    features = len(data['map_data'].get('features', []))
                    print(f"   {status} {endpoint}: {elapsed:.2f}s - {features} features")
                elif isinstance(data, list):
                    print(f"   {status} {endpoint}: {elapsed:.2f}s - {len(data)} alertas")
                else:
                    print(f"   {status} {endpoint}: {elapsed:.2f}s - Datos recibidos")
            else:
                print(f"   {status} {endpoint}: {elapsed:.2f}s - Status: {response.status_code} - Error: {response.text[:100]}")
            
        except requests.exceptions.Timeout:
            print(f"   ⏰ {endpoint}: TIMEOUT - Tardó más de 60 segundos")
            first_times[endpoint] = 60
        except Exception as e:
            print(f"   ❌ {endpoint}: Error - {e}")
            first_times[endpoint] = 0
    
    # Pequeña pausa entre ejecuciones
    print("\n⏳ Esperando 2 segundos entre ejecuciones...")
    time.sleep(2)
    
    # Segunda ejecución (con cache)
    print("\n2. 🔄 SEGUNDA EJECUCIÓN (con cache)")
    print("-" * 40)
    
    second_times = {}
    for endpoint in endpoints:
        try:
            print(f"   📡 Solicitando {endpoint}...")
            start_time = time.time()
            response = requests.get(f"{base_url}{endpoint}", timeout=10)  # Timeout menor para cache
            elapsed = time.time() - start_time
            
            second_times[endpoint] = elapsed
            status = "✅" if response.status_code == 200 else "❌"
            
            if response.status_code == 200:
                print(f"   {status} {endpoint}: {elapsed:.2f}s - Desde cache")
            else:
                print(f"   {status} {endpoint}: {elapsed:.2f}s - Status: {response.status_code}")
            
        except Exception as e:
            print(f"   ❌ {endpoint}: Error - {e}")
    
    # Análisis de mejora
    print("\n3. 📈 ANÁLISIS DE MEJORA")
    print("-" * 40)
    
    all_improvements = []
    for endpoint in endpoints:
        if endpoint in first_times and endpoint in second_times:
            if first_times[endpoint] > 0:  # Evitar división por cero
                improvement = (first_times[endpoint] - second_times[endpoint]) / first_times[endpoint] * 100
            else:
                improvement = 0
            all_improvements.append(improvement)
            
            print(f"   {endpoint}:")
            print(f"      Primera: {first_times[endpoint]:.2f}s")
            print(f"      Segunda: {second_times[endpoint]:.2f}s")
            print(f"      Mejora:  {improvement:.1f}% más rápido")
    
    # Resumen final
    print("\n" + "=" * 50)
    print("🎯 RESULTADO FINAL")
    print("=" * 50)
    
    if all_improvements:
        avg_improvement = sum(all_improvements) / len(all_improvements)
        if avg_improvement > 50:
            print("✅ ✅ ✅ TEST EXITOSO - Cache funcionando correctamente")
        elif avg_improvement > 20:
            print("✅ TEST PARCIALMENTE EXITOSO - Cache funcionando pero puede mejorar")
        else:
            print("❌ TEST FALLIDO - Cache no está funcionando correctamente")
        
        print(f"   Mejora promedio: {avg_improvement:.1f}%")
    
    print("\n📊 RESULTADO ESPERADO:")
    print("   - Primera llamada: ~12s (scraping real)")
    print("   - Llamadas siguientes: < 2s (desde cache)")
    print("   - El mapa debería cargar instantáneamente en el navegador")
    
    # Verificación adicional de endpoints
    print("\n🔍 VERIFICACIÓN DE ENDPOINTS:")
    for endpoint in endpoints:
        try:
            response = requests.get(f"{base_url}{endpoint}", timeout=5)
            if response.status_code == 200:
                print(f"   ✅ {endpoint}: FUNCIONANDO")
            else:
                print(f"   ❌ {endpoint}: ERROR {response.status_code}")
        except:
            print(f"   ❌ {endpoint}: NO RESPONDE")

if __name__ == "__main__":
    test_cache_performance()
