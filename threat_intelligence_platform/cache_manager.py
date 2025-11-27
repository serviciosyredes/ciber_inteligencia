# cache_manager.py
import logging
import time
import threading
from typing import Any, Dict, List
from datetime import datetime, timedelta

logger = logging.getLogger(__name__)

class CacheManager:
    """Gestor de cache centralizado para toda la aplicación."""
    
    _instance = None
    _lock = threading.Lock()
    
    def __new__(cls):
        with cls._lock:
            if cls._instance is None:
                cls._instance = super().__new__(cls)
                cls._instance._initialize()
            return cls._instance
    
    def _initialize(self):
        self._cache = {}
        self._cache_timestamps = {}
        self._cache_locks = {}
        self.CACHE_DURATIONS = {
            'criminal_groups': 300,  # 5 minutos
            'threat_map': 300,       # 5 minutos
            'overview': 120,         # 2 minutos
            'domain_analysis': 600,  # 10 minutos
        }
    
    def get(self, key: str) -> Any:
        """Obtener valor del cache si está fresco."""
        with self._lock:
            if key not in self._cache:
                return None
            
            if key not in self._cache_timestamps:
                return None
            
            cache_duration = self.CACHE_DURATIONS.get(key, 300)
            current_time = time.time()
            
            if (current_time - self._cache_timestamps[key]) < cache_duration:
                logger.debug(f"🔄 Cache hit para: {key}")
                return self._cache[key]
            else:
                logger.debug(f"🔄 Cache expired para: {key}")
                return None
    
    def set(self, key: str, value: Any):
        """Establecer valor en el cache."""
        with self._lock:
            self._cache[key] = value
            self._cache_timestamps[key] = time.time()
            logger.debug(f"💾 Cache actualizado para: {key}")
    
    def clear(self, key: str = None):
        """Limpiar cache específico o todo."""
        with self._lock:
            if key:
                self._cache.pop(key, None)
                self._cache_timestamps.pop(key, None)
                logger.debug(f"🧹 Cache limpiado para: {key}")
            else:
                self._cache.clear()
                self._cache_timestamps.clear()
                logger.info("🧹 Todo el cache limpiado")

# Instancia global
cache_manager = CacheManager()
